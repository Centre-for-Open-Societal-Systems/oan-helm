"""Promote a develop chart to staging: the same images under a staging version, nothing rebuilt.

Run it by a registry Jenkins pipeline in a full checkout of the staging branch, before the deploy:

  python3 promote_chart.py --chart openg2p-cropsown-registry --release cropsown-registry --namespace crop \
      --overlay environments/staging/values/cropsown.yaml --output built-chart

The chart is the one in repository/develop/ whose source commit has exactly the source tree of this checkout. If develop
never built that tree the promotion fails: staging only ever runs what New Dev ran first. Every ECR image of the chart
gets the staging version as a tag on the same digest, and the chart is packaged again with that version.

The staging version is <version>-staging.<BUILD_NUMBER> with version from init.yaml at the root of the checkout
(oan_version.py), e.g. 1.0.0-staging.12. A repository without init.yaml keeps the older <line>.<next>-rc.<n> of
derive-version.sh until it adopts the naming standard (docs/release/naming-standard.md). There is no moving tag.

A develop chart that pins its images (<tag>@sha256:<digest>, as the registries' package_chart.py writes) keeps the pin:
the staging chart names <version>@<digest>. A chart that names its images by tag only (app_chart.py) stays that way:
the staging chart names <version> only, as public charts do, and its images outside ECR are left as they are. The
ECR repositories have immutable tags, so a tag cannot later name another image; the staging tag is read back after it
is added and must name the digest the develop tag (or the block's digest key) named.
Dependencies stay as they were vendored. publish_chart.py then adds the archive to repository/staging/.

A release candidate is promoted the same way one step later (app_chart.py on main, --channel staging): the staging chart
of this source tree, with the version the caller gives, <version>-rc.<BUILD_NUMBER>.

Needs the aws CLI with credentials for ECR. DRY_RUN=1 tags nothing. Standard library only: it runs on the stock
Python 3.7 of the Jenkins agents. Exit codes: 0 promoted, 1 failure.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.request

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from oan_version import semver_key  # noqa: E402
from package_chart import annotate, chart_version  # noqa: E402

CHART_SOURCE = "https://github.com/Centre-for-Open-Societal-Systems/oan-helm.git"
CHANNEL = "https://raw.githubusercontent.com/Centre-for-Open-Societal-Systems/oan-helm/%s/repository/develop/"
ECR = re.compile(r"^(?P<host>\d{12}\.dkr\.ecr\.(?P<region>[a-z0-9-]+)\.amazonaws\.com)/(?P<name>.+)$")
PINNED_TAG = re.compile(r"""^(?P<lead>\s*tag:\s*)["']?(?P<tag>[^"'@\s]+)@(?P<digest>sha256:[0-9a-f]{64})["']?\s*$""")
TAG = re.compile(r"""^(?P<lead>\s*tag:\s*)["']?(?P<tag>[^"'@\s]+)["']?\s*$""")
DIGEST = re.compile(r"""^(?P<lead>\s*digest:\s*)["']?(?P<digest>sha256:[0-9a-f]{64})?["']?\s*$""")
COMMIT = re.compile(r"[0-9a-fA-F]{40}")
REPOSITORY = re.compile(r"""^\s*repository:\s*["']?(?P<repository>[^"'\s]+)["']?\s*$""")


def index_entries(text, chart):
    """The entries of `chart` in a Helm index, newest first, as {version, commit, digest}."""
    entries, entry, inside = [], None, False
    for line in text.splitlines():
        if re.match(r"  [^\s-].*:$", line):
            inside = line.strip() == chart + ":"
            continue
        if not inside:
            continue
        if line.startswith("  - "):
            entry = {}
            entries.append(entry)
        # Exact indents: each dependency of an entry has a version of its own, one level deeper.
        found = re.match(r"(?:      (oan\.org/source-commit)|    (version|digest)): ['\"]?([^'\"\s]+)", line)
        if found and entry is not None:
            entry["commit" if found.group(1) else found.group(2)] = found.group(3)
    entries = [item for item in entries if {"version", "commit", "digest"} <= set(item)]
    return sorted(entries, key=lambda item: semver_key(item["version"]), reverse=True)


def newest_main():
    """The newest commit of oan-helm's main."""
    return run(["git", "ls-remote", CHART_SOURCE, "refs/heads/main"]).split()[0]


def channel(name="develop"):
    """repository/<name>/ at the newest commit of main. A branch URL is served from a cache for minutes after a publish."""
    return (CHANNEL % newest_main()).replace("/repository/develop/", "/repository/%s/" % name)


def built_from_tree(entries, tree, tree_of, name="develop"):
    """The newest entry whose commit has source tree `tree`, or an error: staging runs nothing develop did not build, and
    a release candidate is nothing staging did not run."""
    for entry in entries:
        if tree_of(entry["commit"]) == tree:
            return entry
    raise ValueError("no %s chart was built from this source tree: run the %s build first, nothing is rebuilt here" % (name, name))


def _tree_on_branch(tree, root=".", name="develop"):
    """True if `tree` appears in recent commits of origin/<name> (fetching it if absent)."""
    for fetch in (False, True):
        if fetch:
            fetched = subprocess.run(
                ["git", "fetch", "--quiet", "--no-tags", "origin", "+refs/heads/%s:refs/remotes/origin/%s" % (name, name)],
                cwd=str(root), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            if fetched.returncode:
                return False
        listed = subprocess.run(
            ["git", "log", "-n", "20", "--format=%T", "origin/" + name],
            cwd=str(root), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, universal_newlines=True,
        )
        if listed.returncode == 0:
            return tree in listed.stdout.splitlines()
    return False


def wait_for_tree(chart, tree, tree_of, root=".", wait_seconds=None, poll_seconds=None, name="develop"):
    """Return (channel_url, entry) for `tree` in repository/<name>/, polling index.yaml if `tree` is on origin/<name>."""
    def lookup():
        source = channel(name)
        index = urllib.request.urlopen(source + "index.yaml", timeout=60).read().decode("utf-8")
        entries = index_entries(index, chart)
        if name == "staging":  # repository/staging/ also holds the release candidates made from its charts
            entries = [entry for entry in entries if "-staging." in entry["version"]]
        return source, built_from_tree(entries, tree, tree_of, name)

    try:
        return lookup()
    except ValueError as initial_error:
        if not _tree_on_branch(tree, root=root, name=name):
            raise initial_error

    wait = int(os.environ.get("WAIT_DEVELOP_SECONDS", "900")) if wait_seconds is None else wait_seconds
    poll = int(os.environ.get("POLL_DEVELOP_SECONDS", "30")) if poll_seconds is None else poll_seconds
    deadline = time.monotonic() + wait
    while time.monotonic() < deadline:
        print("waiting %ds for %s chart of tree %s to be published..." % (poll, name, tree[:12]), flush=True)
        time.sleep(poll)
        try:
            return lookup()
        except ValueError:
            pass
    raise ValueError("timed out after %ds waiting for %s chart of tree %s" % (wait, name, tree[:12]))


def source_tree(commit):
    """The source tree of `commit`, or None when it cannot be had. The checkout of a staging build holds the staging
    branch and may be shallow, so a develop commit is fetched from origin when it is missing. One that cannot be
    fetched, such as a commit that only lived on a pull request branch, is skipped: it cannot be the tree being promoted.
    The value comes from a published index, so only a full 40-character hash is passed to git."""
    if not COMMIT.fullmatch(commit):
        print("skipping source commit %r: not a 40-character commit hash" % commit)
        return None
    for fetch in (False, True):
        if fetch:
            fetched = subprocess.run(["git", "fetch", "--quiet", "--no-tags", "--depth", "1", "origin", "--", commit],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if fetched.returncode:
                break
        found = subprocess.run(["git", "rev-parse", "--verify", "--quiet", commit + "^{tree}"],
                               stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, universal_newlines=True)
        if found.returncode == 0:
            return found.stdout.strip()
    print("skipping source commit %s: not in this checkout and not fetchable from origin" % commit)
    return None


def pinned_images(values):
    """The (repository, tag, digest) of every image in the values that is pinned to a digest."""
    images, repository = [], None
    for line in values.splitlines():
        found = REPOSITORY.match(line)
        if found:
            repository = found.group("repository")
            continue
        found = PINNED_TAG.match(line)
        if found:
            if repository is None:
                raise ValueError("a pinned tag has no repository: %s" % line.strip())
            images.append((repository, found.group("tag"), found.group("digest")))
    return images


def with_version_tag(values, version):
    """The values with each pinned tag renamed to `version`. The digests stay, so the images cannot change."""
    lines = []
    for line in values.split("\n"):
        found = PINNED_TAG.match(line)
        lines.append("%s%s" % (found.group("lead"), json.dumps("%s@%s" % (version, found.group("digest")))) if found else line)
    return "\n".join(lines)


def image_blocks(lines):
    """The ECR image blocks of the values lines: for each mapping with an ECR repository key, {"repository", "tag",
    "digest"}, where tag and digest are (line index, match) or None. Keys are grouped by the mapping they sit in."""
    blocks, parents = {}, []
    for index, line in enumerate(lines):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip())
        while parents and parents[-1][0] >= indent:
            parents.pop()
        block = blocks.setdefault(parents[-1][1] if parents else None, {"repository": None, "tag": None, "digest": None})
        parents.append((indent, index))
        found = REPOSITORY.match(line)
        if found:
            block["repository"] = found.group("repository")
        for key, pattern in (("tag", TAG), ("digest", DIGEST)):
            found = pattern.match(line)
            if found:
                block[key] = (index, found)
    return [block for block in blocks.values()
            if block["repository"] and ECR.match(block["repository"]) and block["tag"] is not None]


def tagged_images(values):
    """The (repository, tag, digest or None) of every ECR image named by tag only. The digest is the block's digest
    key, which some charts carry next to the tag."""
    return [(block["repository"], block["tag"][1].group("tag"), block["digest"] and block["digest"][1].group("digest"))
            for block in image_blocks(values.split("\n"))]


def with_plain_version_tag(values, version):
    """The values with each ECR image tag renamed to `version` and its digest key emptied, so the chart names the image
    by tag only. Images outside ECR stay as they are."""
    lines = values.split("\n")
    for block in image_blocks(lines):
        index, found = block["tag"]
        lines[index] = "%s%s" % (found.group("lead"), json.dumps(version))
        if block["digest"] is not None:
            index, found = block["digest"]
            lines[index] = "%s%s" % (found.group("lead"), json.dumps(""))
    return "\n".join(lines)


def run(command, cwd=None):
    return subprocess.run([str(part) for part in command], cwd=cwd and str(cwd), check=True,
                          stdout=subprocess.PIPE, universal_newlines=True).stdout


def add_tag(repository, digest, tag):
    """Add `tag` to the image at `digest` in ECR. An image that already has the tag is left alone."""
    found = ECR.match(repository)
    if found is None:
        return False
    base = ["aws", "ecr", "--region", found.group("region")]
    name = ["--repository-name", found.group("name")]
    manifest = run(base + ["batch-get-image"] + name + ["--image-ids", "imageDigest=" + digest, "--query",
                                                        "images[0].imageManifest", "--output", "text"]).rstrip("\n")
    if not manifest or manifest == "None":
        raise ValueError("%s has no image %s" % (repository, digest))
    result = subprocess.run(base + ["put-image"] + name + ["--image-tag", tag, "--image-manifest", manifest],
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
    if result.returncode and "ImageAlreadyExistsException" not in result.stderr:
        raise ValueError("%s: could not add tag %s: %s" % (repository, tag, result.stderr.strip()[:300]))
    return True


def get_image(base, name, image_id):
    """The batch-get-image entry of `image_id` (imageDigest=... or imageTag=...), or None when there is no such image."""
    images = json.loads(run(base + ["batch-get-image"] + name + ["--image-ids", image_id, "--output", "json"]))["images"]
    return images[0] if images else None


def add_tag_by_tag(repository, source, tag):
    """Add `tag` to the ECR image at `source` (a tag, or a sha256 digest) and return its digest. The tag is read back
    afterwards and must name that digest."""
    found = ECR.match(repository)
    base = ["aws", "ecr", "--region", found.group("region")]
    name = ["--repository-name", found.group("name")]
    image = get_image(base, name, ("imageDigest=" if source.startswith("sha256:") else "imageTag=") + source)
    if image is None:
        raise ValueError("%s has no image %s" % (repository, source))
    digest = image["imageId"]["imageDigest"]
    command = base + ["put-image"] + name + ["--image-tag", tag, "--image-manifest", image["imageManifest"]]
    if image.get("imageManifestMediaType"):
        command += ["--image-manifest-media-type", image["imageManifestMediaType"]]
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
    if result.returncode and "ImageAlreadyExistsException" not in result.stderr:
        raise ValueError("%s: could not add tag %s: %s" % (repository, tag, result.stderr.strip()[:300]))
    tagged = get_image(base, name, "imageTag=" + tag)
    if tagged is None or tagged["imageId"]["imageDigest"] != digest:
        raise ValueError("%s:%s does not name %s" % (repository, tag, digest))
    return digest


def download(url, target, digest):
    data = urllib.request.urlopen(url, timeout=120).read()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("%s does not match the digest in the index" % url)
    target.write_bytes(data)


def staging_version(root="."):
    """The version this promotion publishes: from init.yaml when the repository has one."""
    return chart_version("staging", root)


def _staging_version_from_develop(develop_version, build=None):
    base, _, _ = develop_version.partition("-develop.")
    build_number = os.environ["BUILD_NUMBER"] if build is None else build
    if not re.fullmatch(r"[1-9]\d*", str(build_number)):
        raise ValueError("build number %r is not a positive integer" % build_number)
    return "%s-staging.%s" % (base, build_number)


def promote(args):
    tree = run(["git", "rev-parse", "HEAD^{tree}"]).strip()
    name = getattr(args, "channel", None) or "develop"
    if name != "develop" and not getattr(args, "version", None):
        raise ValueError("promoting from %s needs the version to publish" % name)
    source, entry = wait_for_tree(args.chart, tree, source_tree, name=name)
    version = getattr(args, "version", None) or (
        _staging_version_from_develop(entry["version"])
        if "-develop." in entry["version"]
        else staging_version()
    )
    work = Path(tempfile.mkdtemp(prefix="promote-"))
    output = Path(args.output)
    try:
        archive = work / "source.tgz"
        download("%s%s-%s.tgz" % (source, args.chart, entry["version"]), archive, entry["digest"])
        with tarfile.open(str(archive)) as bundle:
            bundle.extractall(str(work))
        chart = work / args.chart
        values = (chart / "values.yaml").read_text(encoding="utf-8")
        images = pinned_images(values)
        if images:
            for repository, _, digest in images:
                print("%s@%s -> %s" % (repository, digest, version))
                if os.environ.get("DRY_RUN") != "1":
                    add_tag(repository, digest, version)
            (chart / "values.yaml").write_text(with_version_tag(values, version), encoding="utf-8")
        else:
            images = tagged_images(values)
            if not images:
                raise ValueError("%s %s has no ECR image" % (args.chart, entry["version"]))
            for repository, tag, digest in images:
                if os.environ.get("DRY_RUN") == "1":
                    print("%s:%s -> %s" % (repository, tag, version))
                else:
                    print("%s:%s -> %s (%s)" % (repository, tag, version, add_tag_by_tag(repository, digest or tag, version)))
            (chart / "values.yaml").write_text(with_plain_version_tag(values, version), encoding="utf-8")
        metadata = chart / "Chart.yaml"
        text = metadata.read_text(encoding="utf-8")
        for key in ("promoted-from", "release-name", "release-namespace", "values-overlay"):
            text = re.sub(r"(?m)^\s*oan\.org/%s:.*\n" % key, "", text)
        metadata.write_text(annotate(text, {
            "oan.org/promoted-from": entry["version"],
            "oan.org/release-name": args.release,
            "oan.org/release-namespace": args.namespace,
            "oan.org/values-overlay": args.overlay,
        }), encoding="utf-8")
        shutil.rmtree(str(output), ignore_errors=True)
        output.mkdir(parents=True)
        run(["helm", "package", chart, "--version", version, "--destination", output])
    finally:
        shutil.rmtree(str(work), ignore_errors=True)
    return output / ("%s-%s.tgz" % (args.chart, version))


def parser():
    result = argparse.ArgumentParser(description="Promote a develop chart to staging without rebuilding it.")
    for name in ("chart", "release", "namespace", "overlay", "output"):
        result.add_argument("--" + name, required=True)
    return result


def main(argv=None):
    try:
        print(promote(parser().parse_args(argv)))
        return 0
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print("FAIL: %s: %s" % (error.__class__.__name__, error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

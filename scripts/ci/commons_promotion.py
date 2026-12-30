"""Promote the Commons services chart: New Dev -> staging -> prod, the same archive each time.

openg2p-commons-services has one build line, 1.0.0-dev.<n>, released to repository/ on a merge to main. Every
environment pins one version in environments/<environment>/commons-services.chart and a Jenkins job delivers it:

  New Dev   ci/jenkins/dev-commons.Jenkinsfile      pin moved by the release workflow (pin_dev_chart.py)
  staging   ci/jenkins/staging-commons.Jenkinsfile  pin moved by a pull request that a person merges
  prod      ci/jenkins/prod-commons.Jenkinsfile     pin moved by a pull request that a person merges, then admin approval

Two commands, run by those jobs after a successful delivery:

  python3 commons_promotion.py propose-pin staging 1.0.0-dev.90
      Opens a pull request that moves environments/staging/commons-services.chart to that version (run by New Dev's job
      after New Dev delivered it). The pull request is never merged by a machine.

  python3 commons_promotion.py cut-rc 1.0.0-dev.89 <output dir>
      Writes openg2p-commons-services-1.0.0-rc.89.tgz: the archive repository/openg2p-commons-services-1.0.0-dev.89.tgz
      (checked against repository/SHA256SUMS) with only Chart.yaml's version changed and annotations recording where it
      came from. Nothing is rebuilt: the templates, values and bundled subcharts are those staging ran. publish_chart.py
      --release-candidate then adds it to repository/main/, and propose-pin ati 1.0.0-rc.89 opens the prod pin request.
      The rc number is the dev number, so a rerun writes the same bytes and 1.0.0-rc.N always names 1.0.0-dev.N.

propose-pin needs GH_TOKEN (the publisher token, Jenkins credential oan-helm-fork-token) and makes its commit through the
GitHub git data API on a branch pin/<environment>-commons-services-<version>, from the head of main; older open proposals
for the same environment are closed as superseded. DRY_RUN=1 prints what it would do and writes nothing.

Exit codes: 0 done, 1 unexpected failure, 2 bad input, 3 no token, 4 nothing to do (already pinned, not newer than the
pin, or already proposed). Standard library only; runs on the stock Python 3.7 of the Jenkins agents.
"""
import argparse
import gzip
import hashlib
import io
import os
from pathlib import Path
import re
import sys
import tarfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from oan_version import semver_key  # noqa: E402

CHART = "openg2p-commons-services"
DEV = re.compile(r"(?P<line>\d+\.\d+\.\d+)-dev\.(?P<n>\d+)")
RC = re.compile(r"\d+\.\d+\.\d+-rc\.\d+")
# Which versions each environment may pin: prod runs only release candidates.
ACCEPTS = {"staging": DEV, "ati": RC}
ENVIRONMENT_NAME = {"staging": "staging", "ati": "prod (ATI)"}
ROOT = HERE.parent.parent


def pin_path(environment):
    return "environments/%s/commons-services.chart" % environment


def rc_version(dev_version):
    match = DEV.fullmatch(dev_version)
    if not match:
        raise ValueError("%s is not a Commons services build version N.N.N-dev.N" % dev_version)
    return "%s-rc.%s" % (match.group("line"), match.group("n"))


def checked_sha256(root, name):
    """The sha256 that repository/SHA256SUMS records for repository/<name>, after checking the file against it."""
    sums = (Path(root) / "repository" / "SHA256SUMS").read_text().splitlines()
    want = [line.split()[0] for line in sums if line.split()[1:] == [name]]
    if len(want) != 1:
        raise ValueError("repository/%s is not listed once in repository/SHA256SUMS" % name)
    have = hashlib.sha256((Path(root) / "repository" / name).read_bytes()).hexdigest()
    if have != want[0]:
        raise ValueError("repository/%s does not match repository/SHA256SUMS" % name)
    return have


def promoted_chart_yaml(text, version, notes):
    """Chart.yaml with `version` and the given annotations set; every other line as it was."""
    lines = text.split("\n")
    versions = [i for i, line in enumerate(lines) if re.match(r"version:\s", line)]
    if len(versions) != 1:
        raise ValueError("Chart.yaml must have exactly one top-level version")
    lines[versions[0]] = "version: %s" % version
    if "annotations:" not in lines:
        raise ValueError("Chart.yaml has no annotations block")
    at = lines.index("annotations:") + 1
    end = at
    while end < len(lines) and lines[end].startswith("  "):
        end += 1
    block = [line for line in lines[at:end] if line.strip().split(":", 1)[0] not in notes]
    block += ["  %s: '%s'" % (key, value) for key, value in sorted(notes.items())]
    return "\n".join(lines[:at] + block + lines[end:])


def cut_rc(dev_version, output, root=ROOT, source_commit=None):
    """Write the release candidate archive of dev_version into output; return its path."""
    version = rc_version(dev_version)
    name = "%s-%s.tgz" % (CHART, dev_version)
    digest = checked_sha256(root, name)
    notes = {"oan.org/promoted-from": dev_version, "oan.org/promoted-from-sha256": digest,
             "oan.org/source-repository": "Centre-for-Open-Societal-Systems/oan-helm"}
    if source_commit:
        notes["oan.org/source-commit"] = source_commit
    chart_yaml = "%s/Chart.yaml" % CHART
    buffer = io.BytesIO()
    found = False
    with tarfile.open(str(Path(root) / "repository" / name), "r:gz") as source, \
            tarfile.open(fileobj=buffer, mode="w", format=tarfile.PAX_FORMAT) as target:
        for member in source.getmembers():
            data = source.extractfile(member).read() if member.isfile() else None
            if member.name == chart_yaml:
                found = True
                data = promoted_chart_yaml(data.decode("utf-8"), version, notes).encode("utf-8")
                member.size = len(data)
            target.addfile(member, io.BytesIO(data) if data is not None else None)
    if not found:
        raise ValueError("%s has no %s" % (name, chart_yaml))
    Path(output).mkdir(parents=True, exist_ok=True)
    path = Path(output) / ("%s-%s.tgz" % (CHART, version))
    # mtime 0: the same input always gives the same bytes, so a rerun is recognised as already published.
    with open(str(path), "wb") as out, gzip.GzipFile(filename="", mode="wb", fileobj=out, mtime=0) as packed:
        packed.write(buffer.getvalue())
    return path


def decide(environment, version, current):
    """None when version should be proposed for environment, else the reason it is not."""
    if not ACCEPTS[environment].fullmatch(version):
        return "%s does not pin %s (it takes %s)" % (environment, version, ACCEPTS[environment].pattern)
    if current == version:
        return "%s already pins %s" % (environment, version)
    if current and ACCEPTS[environment].fullmatch(current) and semver_key(version) <= semver_key(current):
        return "%s pins %s, newer than %s" % (environment, current, version)
    return None


def propose_pin(api, environment, version):
    from vendor_subchart import PUBLISHER, exists, read_file  # noqa: E402  (urllib only; imported when needed)
    path = pin_path(environment)
    current = read_file(api, path).strip()
    reason = decide(environment, version, current)
    if reason:
        print(reason, file=sys.stderr)
        return 4
    prefix = "pin/%s-commons-services-" % environment
    branch = prefix + version
    if exists(api, "git/ref/heads/" + branch):
        print("%s %s is already proposed on %s" % (environment, version, branch), file=sys.stderr)
        return 4
    if os.environ.get("DRY_RUN") == "1":
        print("would propose %s: %s -> %s on %s" % (path, current, version, branch))
        return 0
    head = api("GET", "git/ref/heads/main")["object"]["sha"]
    tree = api("GET", "git/commits/" + head)["tree"]["sha"]
    blob = api("POST", "git/blobs", {"content": version + "\n", "encoding": "utf-8"})["sha"]
    tree = api("POST", "git/trees", {"base_tree": tree, "tree": [
        {"path": path, "mode": "100644", "type": "blob", "sha": blob}]})["sha"]
    title = "chore(%s): deliver Commons services %s" % (environment, version)
    commit = api("POST", "git/commits", {"message": title, "tree": tree, "parents": [head],
                                         "author": PUBLISHER, "committer": PUBLISHER})["sha"]
    api("POST", "git/refs", {"ref": "refs/heads/" + branch, "sha": commit})
    source = ("New Dev delivered it" if environment == "staging" else
              "the release candidate of %s, which staging delivered" % re.sub(r"-rc\.", "-dev.", version))
    then = ("Merging it delivers it to staging (ci/jenkins/staging-commons.Jenkinsfile)." if environment == "staging" else
            "Merging it starts ci/jenkins/prod-commons.Jenkinsfile: a server dry run with the list of changes, then it "
            "waits for an admin's approval and the backup reference before anything changes on ATI.")
    pull = api("POST", "pulls", {"title": title, "head": branch, "base": "main", "body": (
        "Moves `%s` from `%s` to `%s` (%s). %s\n\nOpened by scripts/ci/commons_promotion.py; review and merge by hand."
        % (path, current, version, source, then))})
    print("proposed %s %s: %s" % (ENVIRONMENT_NAME[environment], version, pull.get("html_url")))
    for other in api("GET", "pulls?state=open&per_page=100"):
        ref = other["head"]["ref"]
        if ref == branch or not ref.startswith(prefix):
            continue
        api("POST", "issues/%d/comments" % other["number"], {"body": "Superseded by #%s." % pull.get("number")})
        api("PATCH", "pulls/%d" % other["number"], {"state": "closed"})
        api("DELETE", "git/refs/heads/" + ref)
        print("closed #%d (%s) as superseded" % (other["number"], ref))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Promote the Commons services chart (see the module docstring).")
    sub = parser.add_subparsers(dest="command")
    pin = sub.add_parser("propose-pin")
    pin.add_argument("environment", choices=sorted(ACCEPTS))
    pin.add_argument("version")
    cut = sub.add_parser("cut-rc")
    cut.add_argument("dev_version")
    cut.add_argument("output")
    cut.add_argument("--source-commit", default=None)
    args = parser.parse_args(argv)
    try:
        if args.command == "cut-rc":
            path = cut_rc(args.dev_version, args.output, source_commit=args.source_commit)
            print(path)
            return 0
        if args.command == "propose-pin":
            token = os.environ.get("GH_TOKEN", "")
            if not token:
                print("GH_TOKEN is not set", file=sys.stderr)
                return 3
            from vendor_subchart import REPOSITORY, github_api  # noqa: E402
            return propose_pin(github_api(REPOSITORY, token), args.environment, args.version)
        parser.print_usage(sys.stderr)
        return 2
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())

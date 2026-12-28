"""Open the pull request that points UAT (ATI's oan-cluster) at the release candidate charts of this build.

app_chart.py calls release() for the action `release-uat` of an application repository's ci/package_chart.py, on main,
after both charts are published. UAT runs the versions pinned in environments/ati/<chart>.chart ("<version> <sha256>").
release() reads each <chart>-<version>.tgz from repository/staging/ at the newest commit of main, checks that it was built
from the source tree of this checkout, and opens one pull request that moves the pins. It deploys nothing: merging the
pull request approves the version, an operator then installs it.

Needs GH_TOKEN, which may push a branch and open a pull request here. DRY_RUN=1 prints the change and needs no token.
Standard library only: it runs on the stock Python 3.7 of the Jenkins agents.
"""

import hashlib
import io
import json
import re
import tarfile
import urllib.error
import urllib.parse
import urllib.request

REPOSITORY = "Centre-for-Open-Societal-Systems/oan-helm"
API = "https://api.github.com/repos/%s/" % REPOSITORY
RAW = "https://raw.githubusercontent.com/%s/%%s/%%s" % REPOSITORY
AUTHOR = {"name": "oan-uat-release", "email": "ci@openagrinet.invalid"}
RELEASE_CANDIDATE = re.compile(r"\d+\.\d+\.\d+-rc\.\d+")
SOURCE_COMMIT = re.compile(r"(?m)^\s+oan\.org/source-commit:\s*[\"']?([0-9a-f]{40})[\"']?\s*$")


def pin_path(chart):
    return "environments/ati/%s.chart" % chart


def read(commit, path):
    """The bytes of `path` in this repository at `commit`, or None when there is no such file."""
    try:
        with urllib.request.urlopen(RAW % (commit, path), timeout=120) as response:
            return response.read()
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise


def api(token, method, path, body=None):
    """One GitHub API call on this repository. The token is only ever in the Authorization header."""
    request = urllib.request.Request(
        API + path,
        method=method,
        data=None if body is None else json.dumps(body).encode("utf-8"),
        headers={"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.loads(response.read().decode("utf-8"))


def source_commit(archive, chart):
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as bundle:
        found = SOURCE_COMMIT.search(bundle.extractfile("%s/Chart.yaml" % chart).read().decode("utf-8"))
    return found.group(1) if found else None


def new_pin(commit, chart, version, tree, tree_of):
    """The pin line of the published chart, refused unless it was built from source tree `tree`. Trees are compared, not
    commits: a promoted chart names the develop commit its image was built from."""
    path = "repository/staging/%s-%s.tgz" % (chart, version)
    archive = read(commit, path)
    if archive is None:
        raise ValueError("%s is not in oan-helm: publish the chart first" % path)
    source = source_commit(archive, chart)
    if source is None or tree_of(source) != tree:
        raise ValueError("%s %s was built from another source tree (commit %s)" % (chart, version, source))
    return "%s %s" % (version, hashlib.sha256(archive).hexdigest())


def open_pull_request(token, main, branch, title, body, pins):
    """Commit the pins ({path: line}) on `branch` from commit `main` and open the pull request. Returns its URL."""
    head = urllib.parse.quote("%s:%s" % (REPOSITORY.split("/")[0], branch), safe="")
    already = api(token, "GET", "pulls?state=open&base=main&head=" + head)
    if already:
        return already[0]["html_url"]
    tree = api(token, "POST", "git/trees", {
        "base_tree": api(token, "GET", "git/commits/" + main)["tree"]["sha"],
        "tree": [{"path": path, "mode": "100644", "type": "blob", "content": line + "\n"}
                 for path, line in sorted(pins.items())],
    })
    commit = api(token, "POST", "git/commits", {
        "message": title, "tree": tree["sha"], "parents": [main], "author": AUTHOR, "committer": AUTHOR,
    })
    try:
        api(token, "POST", "git/refs", {"ref": "refs/heads/" + branch, "sha": commit["sha"]})
    except urllib.error.HTTPError as error:
        # An earlier run made the branch and stopped before the pull request. A published version never changes, so that
        # branch holds these same pins.
        if error.code != 422:
            raise
        api(token, "GET", "git/ref/heads/" + branch)
    return api(token, "POST", "pulls", {"title": title, "head": branch, "base": "main", "body": body})["html_url"]


def release(charts, version, source, install, env, main, tree, tree_of):
    """Move the UAT pins of `charts` to `version`.

    source: "<repository> main <commit>", for the pull request; install: what to run once it is merged; main: newest
    commit of this repository's main; tree: source tree of this checkout; tree_of: commit -> its source tree.
    """
    if not RELEASE_CANDIDATE.fullmatch(version):
        raise ValueError("%s is not a release candidate version N.N.N-rc.N" % version)
    dry_run, token = env.get("DRY_RUN") == "1", env.get("GH_TOKEN")
    if not dry_run and not token:
        print("FAIL: no GitHub credential: the UAT pull request was not opened.")
        return 3
    pins, moves = {}, []
    for chart in charts:
        new = new_pin(main, chart, version, tree, tree_of)
        old = (read(main, pin_path(chart)) or b"").decode("utf-8").strip()
        print("%s: UAT now: %s\n%s: UAT new: %s" % (chart, old or "nothing", chart, new))
        moves.append("- %s: %s -> %s" % (chart, old.split(" ")[0] or "nothing", version))
        if old != new:
            pins[pin_path(chart)] = new
    if not pins:
        print("oan-helm already points UAT at %s." % version)
        return 0
    if dry_run:
        print("DRY_RUN: no pull request opened.")
        return 0
    body = "Points UAT (ATI oan-cluster) at release candidate %s.\n\n%s\n- Source: %s\n\nMerging approves the release. %s" % (
        version, "\n".join(moves), source, install)
    print(open_pull_request(token, main, "uat/%s-%s" % (charts[0], version),
                            "release(uat): %s %s" % (charts[0], version), body, pins))
    return 0

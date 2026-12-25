#!/usr/bin/env python3
"""What the smoke check of an ATI release looks at, read from its manifest (helm get manifest <release> on stdin).

    helm get manifest commons-services -n commons | python3 scripts/ci/ati_smoke.py workloads <default namespace>
        one "<kind> <namespace> <name>" per Deployment, StatefulSet and DaemonSet: each must finish rolling out
    helm get manifest commons-services -n commons | python3 scripts/ci/ati_smoke.py hosts
        one host per line, from every VirtualService (spec.hosts) and Gateway (spec.servers[].hosts), "*" and
        namespace/ prefixes dropped: each must answer HTTPS without a server error

Standard library only (the deploy agent has no YAML parser): manifests from helm are plain block YAML, read here by
document and indentation.
"""
import re
import sys

WORKLOADS = ("Deployment", "StatefulSet", "DaemonSet")


def documents(text):
    return [d for d in re.split(r"(?m)^---\s*$", text) if d.strip()]


def field(doc, name, indent=0):
    match = re.search(r"(?m)^%s%s:\s*['\"]?([^'\"\s#]+)" % (" " * indent, re.escape(name)), doc)
    return match.group(1) if match else None


def kind_of(doc):
    return field(doc, "kind")


def metadata(doc, name):
    """metadata.<name> of a document (two-space indent under metadata:)."""
    block = re.search(r"(?ms)^metadata:\s*\n((?:[ \t]+.*\n?|\s*\n)*)", doc)
    return field(block.group(1), name, 2) if block else None


def workloads(text, namespace):
    found = []
    for doc in documents(text):
        kind = kind_of(doc)
        if kind in WORKLOADS:
            found.append("%s %s %s" % (kind, metadata(doc, "namespace") or namespace, metadata(doc, "name")))
    return found


def hosts(text):
    found = []
    for doc in documents(text):
        if kind_of(doc) not in ("VirtualService", "Gateway"):
            continue
        lines = doc.splitlines()
        for i, line in enumerate(lines):
            if not re.match(r"^\s*(- )?hosts:\s*$", line):
                continue
            depth = len(line) - len(line.lstrip())
            for item in lines[i + 1 :]:
                stripped = item.strip()
                if not stripped:
                    continue
                if not stripped.startswith("- ") or len(item) - len(item.lstrip()) < depth:
                    break
                host = stripped[2:].strip().strip("'\"").split("/")[-1]
                if host and "*" not in host and "." in host and host not in found:
                    found.append(host)
    return found


def main(argv):
    text = sys.stdin.read()
    if len(argv) == 3 and argv[1] == "workloads":
        print("\n".join(workloads(text, argv[2])))
    elif len(argv) == 2 and argv[1] == "hosts":
        print("\n".join(hosts(text)))
    else:
        print("usage: ati_smoke.py workloads <namespace> | hosts", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

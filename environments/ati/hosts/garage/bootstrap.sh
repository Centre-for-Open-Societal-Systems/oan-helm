#!/bin/sh
# Form the ATI Garage cluster and create OpenG2P's buckets and keys (GARAGE.md steps 4-5). Run as root on garage-1:
#   sh bootstrap.sh <node_id>@10.1.165.199:3901 <node_id>@10.1.165.200:3901 <node_id>@10.1.165.201:3901 <node_id>@10.1.165.202:3901
# (in garage-1..4 order; each VM prints its own with `garage -c /etc/garage.toml node id -q`). Idempotent.
# Buckets, keys and grants mirror openg2p-commons-base 2.3.4 templates/garage/init-job.yaml. Key secrets are never
# printed or written here: read them later with `garage key info <name> --show-secret` straight into the k8s Secret.
set -eu
G="garage -c /etc/garage.toml"
CAPACITY=1.4T            # per node; lv_data is 1.41 TiB (1.55 TB)
BUCKETS="odk-central default documents templates import-files export-files openg2p-geo novu consent-evidence"
RO_BUCKETS="default documents templates export-files"

# step 4a: connect the nodes
for spec in "$@"; do $G node connect "$spec" >/dev/null; done
sleep 3

# step 4b: layout, once: each VM its own zone z1..z4, equal capacity, replication_factor 3 (from garage.toml)
version=$($G layout show 2>/dev/null | awk -F': *' 'tolower($0) ~ /current cluster layout version/ {print $2; exit}')
if [ "${version:-0}" = "0" ]; then
  i=1
  for spec in "$@"; do
    # node id first: -t/--tag takes several values and would swallow an id placed after it
    $G layout assign "${spec%%@*}" -z "z$i" -c "$CAPACITY" -t "garage-$i" >/dev/null
    i=$((i+1))
  done
  $G layout apply --version 1
else
  echo "layout already at version $version; not changed"
fi

[ "${LAYOUT_ONLY:-}" = 1 ] && { $G status; exit 0; }   # LAYOUT_ONLY=1: stop after step 4

# step 5: keys (OpenG2P's ensure_key: `key create` makes duplicates on an existing name, so look it up first)
key_id() { $G key list 2>/dev/null | awk -v n="$1" '$3 == n {print $1; exit}'; }
ensure_key() { id=$(key_id "$1"); if [ -z "$id" ]; then $G key create "$1" >/dev/null; id=$(key_id "$1"); fi; echo "$id"; }
RW=$(ensure_key garage-key)
RO=$(ensure_key garage-readonly-key)
[ -n "$RW" ] && [ -n "$RO" ] || { echo "could not create keys"; exit 1; }

for b in $BUCKETS; do $G bucket info "$b" >/dev/null 2>&1 || $G bucket create "$b" >/dev/null; done
for b in $BUCKETS;    do $G bucket allow --read --write --owner "$b" --key "$RW" >/dev/null; done
for b in $RO_BUCKETS; do $G bucket allow --read --owner "$b" --key "$RO" >/dev/null; done

echo "== status";  $G status
echo "== buckets"; $G bucket list
echo "== keys (IDs and names only)"; $G key list

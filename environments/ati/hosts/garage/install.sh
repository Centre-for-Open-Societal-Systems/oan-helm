#!/bin/sh
# Install Garage v2.2.0 on one ATI Garage VM (GARAGE.md step 3). Run as root from a copy of this folder:
#   sh install.sh <this VM's IP>
# Idempotent. Needs disks.sh first. Starts Garage only when the secrets (secrets.sh) are present.
set -eu
cd "$(dirname "$0")"
IP=$1
VERSION=v2.2.0
# = the binary inside dxflrs/amd64_garage:v2.2.0 (what OpenG2P commons-base 2.3.4 runs); Garage publishes no checksum file
SHA256=ec761bb996e8453e86fe68ccc1cf222c73bb1ef05ae0b540bd4827e7d1931aab
URL=https://garagehq.deuxfleurs.fr/_releases/$VERSION/x86_64-unknown-linux-musl/garage
GARAGE_IPS="10.1.165.199 10.1.165.200 10.1.165.201 10.1.165.202"
WORKERS="10.1.165.117 10.1.165.118 10.1.165.121 10.1.165.123 10.1.165.124"   # 2026-12-07 rebuild (were .105, .108-.111)

mountpoint -q /var/lib/garage/meta && mountpoint -q /var/lib/garage/data || { echo "Garage volumes not mounted: run disks.sh first"; exit 1; }

# binary, pinned by checksum
if [ "$(sha256sum /usr/local/bin/garage 2>/dev/null | cut -d' ' -f1)" != "$SHA256" ]; then
  t=$(mktemp); curl -fsSL -o "$t" "$URL"
  echo "$SHA256  $t" | sha256sum -c --quiet - || { rm -f "$t"; echo "checksum mismatch, stop"; exit 1; }
  install -o root -g root -m 755 "$t" /usr/local/bin/garage; rm -f "$t"
fi
echo "binary: $(/usr/local/bin/garage --version 2>/dev/null | head -1)"

# user, directories, config
id garage >/dev/null 2>&1 || useradd --system --no-create-home --home-dir /var/lib/garage --shell /usr/sbin/nologin garage
chown garage:garage /var/lib/garage/meta /var/lib/garage/data
chmod 750 /var/lib/garage/meta /var/lib/garage/data
install -d -o root -g garage -m 750 /etc/garage
sed "s/__RPC_PUBLIC_ADDR__/$IP/" garage.toml.tmpl > /etc/garage.toml.new
chown root:garage /etc/garage.toml.new; chmod 640 /etc/garage.toml.new; mv /etc/garage.toml.new /etc/garage.toml
install -o root -g root -m 644 garage.service /etc/systemd/system/garage.service
systemctl daemon-reload

# firewall: SSH; RPC only between the Garage VMs; S3 + admin/health only from the Kubernetes workers (HAProxy there)
ufw allow 22/tcp comment 'SSH' >/dev/null
for g in $GARAGE_IPS; do [ "$g" = "$IP" ] || ufw allow from "$g" to any port 3901 proto tcp comment 'Garage RPC from Garage node' >/dev/null; done
for w in $WORKERS; do
  ufw allow from "$w" to any port 3900 proto tcp comment 'Garage S3 from oan-cluster worker' >/dev/null
  ufw allow from "$w" to any port 3903 proto tcp comment 'Garage health/metrics from oan-cluster worker' >/dev/null
done
ufw --force enable >/dev/null

if [ -s /etc/garage/rpc_secret ] && [ -s /etc/garage/admin_token ] && [ -s /etc/garage/metrics_token ]; then
  systemctl enable --now garage 2>&1 | grep -v '^Created symlink' || true
  systemctl restart garage
  echo "garage: $(systemctl is-active garage)"
else
  systemctl enable garage 2>&1 | grep -v '^Created symlink' || true
  echo "garage: installed, NOT started (secrets missing: run secrets.sh)"
fi

#!/bin/sh
# Garage VM data disks (ATI, GARAGE.md step 2). Run as root on each Garage VM: sh disks.sh
# vdb-vdf (5 x 300 GB, must be blank) -> LVM vg_garage (linear) -> lv_meta 60 GiB + lv_data (rest), both XFS, mounted at
# /var/lib/garage/meta and /var/lib/garage/data (fstab by UUID, noatime). Refuses to touch a disk that has any signature.
# Later growth: pvcreate <disk>; vgextend vg_garage <disk>; lvextend -l +100%FREE vg_garage/lv_data; xfs_growfs /var/lib/garage/data
set -eu
DISKS="/dev/vdb /dev/vdc /dev/vdd /dev/vde /dev/vdf"
if vgs vg_garage >/dev/null 2>&1; then echo "vg_garage exists already; nothing to do"; else
  for d in $DISKS; do
    [ -b "$d" ] || { echo "$d missing, stop"; exit 1; }
    [ -z "$(wipefs -n "$d" | tail -n +2)" ] || { echo "$d is not blank, stop"; exit 1; }
  done
  pvcreate -q $DISKS
  vgcreate -q vg_garage $DISKS
  lvcreate -q -n lv_meta -L 60G vg_garage
  lvcreate -q -n lv_data -l 100%FREE vg_garage
  mkfs.xfs -q -L garage-meta /dev/vg_garage/lv_meta
  mkfs.xfs -q -L garage-data /dev/vg_garage/lv_data
fi
mkdir -p /var/lib/garage/meta /var/lib/garage/data
test -f /etc/fstab.bak-garage || cp -a /etc/fstab /etc/fstab.bak-garage
for part in meta data; do
  uuid=$(blkid -s UUID -o value /dev/vg_garage/lv_$part)
  grep -q "$uuid" /etc/fstab || echo "UUID=$uuid /var/lib/garage/$part xfs defaults,noatime 0 0   # LVM vg_garage/lv_$part, Garage $part" >> /etc/fstab
done
systemctl daemon-reload
mountpoint -q /var/lib/garage/meta || mount /var/lib/garage/meta
mountpoint -q /var/lib/garage/data || mount /var/lib/garage/data
findmnt -no TARGET,SOURCE,FSTYPE,SIZE /var/lib/garage/meta /var/lib/garage/data
findmnt --verify --tab-file /etc/fstab 2>&1 | tail -1

# Storage: Multipath

Cluster-wide device-mapper multipath management for shared LVM on iSCSI and Fibre Channel SAN LUNs (new in Proxmox VE 9.3 docs). Proxmox VE sets up the maps on all nodes and shows their state under Datacenter -> SAN. NVMe namespaces use kernel-native multipath instead, see [storage-nvmeof.md](./storage-nvmeof.md).

## Signature / Usage

```bash
# iSCSI: storage with managed multipath, then shared LVM on top
pvesm add iscsi <iscsi-storage> --portal <portal> --target <iqn> \
    --content none --managed-multipath 1
pvesm list <iscsi-storage> --content images
pvesm add lvm <storage> --vgname <vg> --base <volume-id> --shared 1

# Fibre Channel: find the WWID, add a multipath entry, create the VG and storage
pvesm scan san-luns --output-format json
pvesh create /cluster/multipath/wwid --wwid <wwid> --paths-expected <paths>
pvesh create /nodes/localhost/disks/lvm --name <vg> \
    --device /dev/disk/by-id/dm-uuid-mpath-<wwid>
pvesm add lvm <storage> --vgname <vg> --shared 1

# Read path states (scripts)
pvesh get /cluster/san/status
```

## Options / Props

### Multipath entry (`/etc/pve/multipath.cfg`, API `/cluster/multipath/wwid`)

| Option | Description |
|--------|-------------|
| `alias` | Name of the map |
| `nodes` | Nodes that should have the map (all nodes if unset) |
| `no-path-retry` | I/O behavior while all paths are down: `queue`, `fail`, or a number of path checks. Unset: array defaults apply (some queue) |
| `paths-expected` | Number of paths each node should have; fewer usable paths show orange, for example `1/2` |

Example entry:

```
wwid: 36001405a1b2c3d4e5f60718293a4b5c6
     alias db-lun
     no-path-retry 12
     nodes node1,node2
     paths-expected 4
```

### Related cluster files

| File | Purpose |
|------|---------|
| `/etc/pve/multipath.cfg` | LUN entries (cluster-wide) |
| `/etc/pve/multipath-overrides.conf` | Verbatim `multipath.conf` sections (`devices`, `defaults`, ...) for hardware-specific settings; edit via Datacenter -> SAN -> Multipath Overrides |

### States

| State | Meaning |
|-------|---------|
| `n/m` (green/orange) | Usable paths out of the paths the LUN has, or of Expected Paths if more |
| Failed | No path usable; I/O queues or fails per retry policy |
| Missing | The node should have a map for the LUN but has none |
| Unknown | The node has no current report |

## Notes

- Prerequisites: all nodes run pve-manager 9.2.34 or later (older nodes do not apply the configuration and drop the `Multipath` option of iSCSI storages when saving the storage config); `multipath-tools` installed on all nodes (only a recommended package).
- Register the VG as shared LVM with `pvesm add lvm ... --shared 1`; the `--add_storage 1` option of `/nodes/<node>/disks/lvm` registers a local (non-shared) LVM storage and must not be used for SAN LUNs.
- Guided setups: Datacenter -> Storage -> Add -> Shared LVM on iSCSI / Fibre Channel, or Datacenter -> SAN -> Add Shared LVM. The setup refuses a LUN on which it finds data; to reuse one, stop its users on all hosts, remove storage references, and use Wipe under Node -> SAN as `root@pam` (not a secure erase).
- Growing a LUN: grow it on the array, rescan FC paths (`echo 1 > /sys/block/<path>/device/rescan`; iSCSI rescans itself), wait for `multipath -ll <wwid>` to show the new size on every node (otherwise `multipathd resize map <map>`), then `pvresize /dev/disk/by-id/dm-uuid-mpath-<wwid>` on one node. Never shrink a LUN in use.
- Removing a LUN: a map that queues I/O without paths can hang guests and LVM commands. Stop users, `pvesm remove <storage>`, `vgchange -an <vg>` on every node, set `no-path-retry fail` (`pvesh set /cluster/multipath/wwid/<wwid> --no-path-retry fail`), wait until `queue_if_no_path` is gone, unmap on the array, `multipath -f <map>` and delete the paths on every node, then delete the entry and run `multipath -w <wwid>`. Proxmox VE never flushes a map or removes a WWID by itself. Removing an iSCSI storage does not log out sessions; use `iscsiadm`.
- Proxmox VE sets `auto_resize grow_only` for all maps of a node (also third-party plugin maps); to resize by hand, set `defaults { auto_resize never }` in the overrides. Do not edit generated `/etc/multipath/conf.d/pve-*.conf` files. To move from a hand-made `/etc/multipath.conf`, move array settings to the overrides and per-LUN settings and FC WWIDs to entries.
- Notifications (`multipath` events: paths lost, LUN failed, paths restored, alert cleared) are sent when states persist across two consecutive checks. A node reports up to about 700 LUNs.
- `pvestatd` applies the cluster-wide configuration and reports the multipath state of the node.
- Distinct from the iSCSI initiator/target setup itself (`iscsiadm`) and from Ceph RBD; for LVM options see [storage.md](./storage.md).
- Source: https://pve.proxmox.com/pve-docs/chapter-pvesm.html#storage_multipath (pve-docs 9.3.1, git.proxmox.com pve-docs commit fd588bc, retrieved 2026-12-10)

## Related

- [storage.md](./storage.md)
- [storage-nvmeof.md](./storage-nvmeof.md)
- [notifications.md](./notifications.md)
- [web-gui.md](./web-gui.md)

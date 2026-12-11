# Storage

Proxmox VE storage configuration lives in `/etc/pve/storage.cfg` and is distributed automatically to all cluster nodes. Backends are divided into file-level (flexible content types) and block-level (raw images only).

## Signature / Usage

```bash
# Add a storage backend via CLI
pvesm add <type> <storage-id> [options]

# Example: add a local directory storage
pvesm add dir local-data --path /mnt/data --content images,backup

# List configured storages
pvesm status
```

## Options / Props

### Storage backend comparison

| Backend | Type | Shared | Snapshots | Typical use |
|---------|------|--------|-----------|-------------|
| `dir` | File | No | qcow2 only | Local directory |
| `nfs` | File | Yes | qcow2 only | Network file share |
| `cifs` | File | Yes | qcow2 only | Windows/SMB share |
| `zfspool` | File+Block | No | Native | Local ZFS pool |
| `lvm` | Block | Possible (iSCSI) | Volume chains | iSCSI / local block |
| `lvmthin` | Block | No | Native | Thin-provisioned local |
| `rbd` | Block | Yes | Native | Ceph distributed storage |
| `iscsi` | Block | Yes | No | iSCSI target |
| `nvmeof` | Block | Yes | No | NVMe over Fabrics (TCP) namespaces, see [storage-nvmeof.md](./storage-nvmeof.md) |
| `cephfs` | File | Yes | No | Ceph filesystem |

### Common storage.cfg properties

| Property | Description |
|----------|-------------|
| `path` | Filesystem path (dir backend) |
| `content` | Allowed content types: `images`, `rootdir`, `backup`, `iso`, `vztmpl`, `snippets`; guest volume types `vm-vol`, `vm-state`, `ct-vol` (see Notes) |
| `nodes` | Restrict storage to specific cluster nodes |
| `format` | Default disk image format: `raw`, `qcow2`, `vmdk` |
| `shared` | Mark storage as shared (skips data copy on migration) |

## Notes

- Thin provisioning allows volumes larger than available space; monitor utilization carefully to prevent data corruption
- Shared storage (NFS, Ceph RBD, etc.) enables live VM migration without copying disk data
- Snapshot support depends on backend: native on ZFS/LVM-thin/RBD; qcow2-based on file backends
- Never reuse storage configuration (especially locking storage) across multiple independent clusters
- Guest volume types: `images` allows all VM volumes (`vm-vol` = disks incl. EFI disk, TPM state and cloud-init drive; `vm-state` = saved states from RAM snapshots and hibernation); `rootdir` allows all container volumes (`ct-vol`). Use the specific types to restrict a storage, for example `pvesm set <STORAGE_ID> --content vm-vol,rootdir` or `pvesm add dir vmstate --path /mnt/vmstate --content vm-state`. Adding a volume type requires all nodes online and on `pve-manager` 9.2.29 or newer; a VM cannot start while one of its disks is on a storage that does not allow VM disks.
- Web UI: Datacenter -> Storage -> Add opens a wizard, including guided setups for shared LVM on iSCSI, Fibre Channel and NVMe over Fabrics (see [storage-multipath.md](./storage-multipath.md), [storage-nvmeof.md](./storage-nvmeof.md)).
- LVM: `on-volume-remove` with `discard=1` issues discard (TRIM) before an LV is removed ("Discard Removed Volumes", fails if a backing device does not support it); the volume chain (snapshot as volume chain) option is no longer a technology preview and cannot be disabled while the storage holds a qcow2 volume. After extending a shared VG on one node, other nodes may need `pvscan --cache`, which resets autoactivation records; keep autoactivation disabled (`lvchange --setautoactivation n <vg>/<lv>`) for all LVs of a shared VG.
- iSCSI: LVM on top of iSCSI requires `content none` (clear "Use LUNs directly"); `managed-multipath` enables cluster-managed multipath. CephFS has no snapshots in the storage-type table (it cannot hold VM disks or container volumes). PBS: restoring encrypted backups at another site needs the encryption key on that cluster, and removing a storage also deletes its key file, so keep a copy elsewhere.
- Source: https://pve.proxmox.com/pve-docs/chapter-pvesm.html (pve-docs 9.3.1, git.proxmox.com pve-docs commit fd588bc, retrieved 2026-12-10)

## Related

- [vm-qemu.md](./vm-qemu.md)
- [container-lxc.md](./container-lxc.md)
- [ceph.md](./ceph.md)
- [backup-restore.md](./backup-restore.md)

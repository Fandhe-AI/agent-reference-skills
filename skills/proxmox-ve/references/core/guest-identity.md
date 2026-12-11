# Guest Identity

Since Proxmox VE 9.3, each VM and container gets a guest identity: a random `uid` and a registration time `rtime`, stored in the read-only `meta` property of the guest configuration. Unlike a VMID, the `uid` lets backup software and tools recognize the same logical guest across restores and migrations, even under a different VMID.

## Signature / Usage

```bash
# Show the identity
qm config <vmid>        # meta: creation-qemu=...,ctime=...,rtime=...,uid=...
pct config <vmid>
pvesh get /cluster/resources --type vm --output-format json-pretty

# Restore a backup of another guest over an existing guest
qmrestore <archive> <vmid> --force 1 --allow-identity-mismatch 1
pct restore <vmid> <archive> --force 1 --allow-identity-mismatch 1

# Migrate to another cluster although the target already has this uid
qm remote-migrate <vmid> <target-vmid> <target-endpoint> --target-bridge <bridge> --target-storage <storage> --allow-new-uid 1
```

## Options / Props

| Item | Description |
|------|-------------|
| `uid` | 20 lowercase letters and digits (100 random bits) |
| `rtime` | Time the guest was registered in this cluster, milliseconds since the UNIX epoch; new whenever the guest gets its `uid` in this cluster |
| `ctime` | Creation time, seconds since the epoch; kept by clones, restores and migrations |
| `creation-qemu` | VMs only: QEMU version at creation, used to keep parts of the virtual hardware stable |
| `allow-identity-mismatch` | Restore: overwrite a guest whose `uid` differs from the backup's; the guest keeps its own identity |
| `allow-new-uid` | Remote migration: proceed when another guest in the target cluster has the `uid`; the migrated guest gets a new `uid` |

### Lifecycle

| Operation | `uid` |
|-----------|-------|
| Create, clone | new |
| Restore to a free VMID | the backup's `uid` if present and unused in the cluster; otherwise new (always new with `unique`) |
| Restore over an existing guest with a `uid` | kept (mismatch is refused without `allow-identity-mismatch`) |
| Migration to another cluster | source `uid` (new with `allow-new-uid` if taken) |
| Snapshot rollback, in-cluster migration, HA recovery, backup, replication, template conversion | kept |

## Notes

- The `uid` correlates a guest with its backups and copies but does not prove origin; Proxmox VE keeps it unique within a cluster only for operations through its API. Combine it with the cluster ID (`/etc/pve/cluster-id`, see [cluster.md](./cluster.md)) to tell apart guests with the same `uid` in different clusters.
- Read access requires `VM.Audit`: web interface (info icon in the Summary title bar), guest config, `status/current`, and `/cluster/resources`; backups contain `meta` too (`pvesm extractconfig <volume>`).
- Backups without a `uid` (made before 9.3) are not refused. A container restore from standard input over a container with a `uid` always needs `allow-identity-mismatch`.
- Failed restores: a retry over the leftover guest is accepted while `qm pending` / `pct pending` lists a `meta` entry with the backup's `uid`; starting the guest or changing its options removes that entry. Clean-up: `qm unlock` / `pct unlock`, then `qm destroy` / `pct destroy` for a leftover placeholder (check `pvesm list <storage> --vmid <vmid>` before `--destroy-unreferenced-disks 1`).
- Mixed versions: nodes older than 9.3 ignore and drop `meta`; migrating or cloning a guest to such a node is refused (also HA moves, which can leave a guest stopped). Upgrade packages on all nodes before rebooting any, or move guests away first. Backups made on 9.3 should only be restored on 9.3 or later nodes. Remote migration to a target older than 9.3 fails with `Remote tunnel endpoint too old, upgrade required`.
- The vzdump notes template variable `{{uid}}` is refused by nodes older than 9.3 (they back up none of their guests for that job).
- With the datacenter `next-id` options `unique` and `enforce`, a failed restore or refused migration already consumed the first VMID; use another one.
- Source: https://pve.proxmox.com/pve-docs/chapter-vzdump.html#guest_identity (pve-docs 9.3.1, git.proxmox.com pve-docs commit fd588bc, retrieved 2026-12-10)

## Related

- [backup-restore.md](./backup-restore.md)
- [cluster.md](./cluster.md)
- [vm-qemu.md](./vm-qemu.md)
- [container-lxc.md](./container-lxc.md)

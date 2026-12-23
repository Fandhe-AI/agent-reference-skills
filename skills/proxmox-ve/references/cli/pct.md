# pct

Proxmox Container Toolkit. Manages LXC containers on a Proxmox VE node, abstracting complex LXC configuration into a unified CLI.

## Signature / Usage

```bash
pct <COMMAND> [OPTIONS]
pct help [<COMMAND>]
```

### Subcommands

| Subcommand | Description |
|------------|-------------|
| `create <vmid> <ostemplate>` | Create a new container from a template |
| `clone <vmid> <newid>` | Clone an existing container |
| `destroy <vmid>` | Remove a container permanently |
| `start <vmid>` | Start a container |
| `stop <vmid>` | Force stop a container |
| `shutdown <vmid>` | Gracefully shut down a container |
| `reboot <vmid>` | Reboot a container |
| `suspend <vmid>` | Suspend a container |
| `resume <vmid>` | Resume a suspended container |
| `status <vmid>` | Show container state |
| `config <vmid>` | Show container configuration |
| `set <vmid>` | Modify container settings |
| `pending <vmid>` | Show current and pending config values |
| `list` | List all containers on this node |
| `console <vmid>` | Open interactive terminal |
| `enter <vmid>` | Start a shell inside the container |
| `exec <vmid> -- <command>` | Run a command inside the container |
| `push <vmid> <file> <destination>` | Copy file into container |
| `pull <vmid> <path> <destination>` | Copy file out of container |
| `snapshot <vmid> <snapname>` | Create a snapshot |
| `delsnapshot <vmid> <snapname>` | Delete a snapshot |
| `listsnapshot <vmid>` | List snapshots |
| `rollback <vmid> <snapname>` | Restore to a snapshot |
| `migrate <vmid> <target>` | Migrate container to another node |
| `resize <vmid> <disk> <size>` | Resize a mount point |
| `move-volume <vmid> <volume>` | Move volume to different storage |
| `mount <vmid>` | Mount container filesystem |
| `unmount <vmid>` | Unmount container filesystem |
| `df <vmid>` | Show disk usage |
| `fsck <vmid>` | Run filesystem check |
| `fstrim <vmid>` | Run fstrim inside container |
| `template <vmid>` | Convert container to a template |
| `cpusets` | Show CPU assignments |
| `restore <vmid> <ostemplate>` | Create or restore a container |
| `remote-migrate <vmid> [<target-vmid>] <target-endpoint> --target-bridge <string> --target-storage <string>` | Migrate container to a remote cluster. Creates a new migration task. EXPERIMENTAL feature! |
| `rescan` | Rescan all storages and update disk sizes and unused disk images |
| `unlock <vmid>` | Unlock the VM |

## Options / Props

Key options for `pct create`:

| Name | Type | Description |
|------|------|-------------|
| `<ostemplate>` | string | OS template or backup file, positional argument (e.g. `local:vztmpl/ubuntu-22.04-standard_22.04-1_amd64.tar.zst`) |
| `--hostname` | string | Container hostname |
| `--storage` | string | Default storage for root volume |
| `--rootfs` | string | Root filesystem volume and size (e.g. `local-lvm:8`) |
| `--memory` | integer | RAM in MB (default: 512) |
| `--swap` | integer | Swap in MB (default: 512) |
| `--cores` | integer | Number of CPU cores |
| `--cpulimit` | number | CPU usage limit (0 = unlimited) |
| `--net[n]` | string | Network interface config (name, bridge, IP, GW) |
| `--nameserver` | string | DNS nameserver |
| `--searchdomain` | string | DNS search domain |
| `--mp[n]` | string | Additional mount points (up to 256) |
| `--unprivileged` | boolean | Run as unprivileged container (recommended) |
| `--password` | string | Root password |
| `--ssh-public-keys` | filepath | File with public SSH keys for root (one key per line, OpenSSH format) |
| `--ostype` | enum | OS type (e.g. `ubuntu`, `debian`, `alpine`) |
| `--onboot` | boolean | Start on host boot |
| `--start` | boolean | Start after creation |
| `--pool` | string | Resource pool assignment |
| `--force` | boolean | Overwrite existing container |

## Notes

- `--unprivileged` is recommended for new containers; it maps container root to an unprivileged host user.
- `pct enter` requires the container to be running; use `pct mount` + chroot for offline access.
- Snapshots require storage that supports them (e.g. ZFS, Ceph, or qcow2-backed storage).
- `pct restore <vmid> <ostemplate>` creates or restores a container; use it to restore a vzdump backup archive.
- `pct restore` accepts `--allow-identity-mismatch`; `pct remote-migrate` accepts `--allow-new-uid` and `--skip-config-check`; `--unique` also means "do not adopt the guest uid of the backup". A restore from standard input over an existing container with a guest identity always needs `--allow-identity-mismatch`. Up to 32 network interfaces (`net0` to `net31`) per container. See [guest-identity.md](../core/guest-identity.md).
- Source: https://pve.proxmox.com/pve-docs/pct.1.html (pve-docs 9.3.1, git.proxmox.com pve-docs commit fd588bc, retrieved 2026-12-23)

## Related

- [qm.md](./qm.md)
- [pveam.md](./pveam.md)
- [vzdump.md](./vzdump.md)
- [pvesm.md](./pvesm.md)

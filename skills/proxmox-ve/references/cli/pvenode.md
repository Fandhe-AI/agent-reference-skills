# pvenode

Proxmox VE Node Management Tool. Controls node-specific settings, certificates, guest bulk operations, and task history.

## Signature / Usage

```bash
pvenode <COMMAND> [OPTIONS]
pvenode help [<COMMAND>]
```

## Subcommands

| Subcommand | Description |
|------------|-------------|
| `config get` | Retrieve node configuration settings |
| `config set` | Modify node configuration options |
| `cert info` | Display current certificate information |
| `cert set <certificates> [<key>]` | Upload or update custom certificate chain and key |
| `cert delete` | Remove custom certificate |
| `apt history` | List past APT transactions and their package changes, newest first (`--limit`, `--package`, `--since`, `--until`) |
| `acme account register [<name>] {<contact>}` | Register an ACME account |
| `acme account deactivate` | Deactivate an ACME account |
| `acme account update` | Update ACME account contact info |
| `acme account list` | List configured ACME accounts |
| `acme cert order` | Order/renew certificate from ACME CA |
| `acme cert revoke` | Revoke ACME certificate |
| `acme plugin add <type> <id>` | Add ACME DNS/standalone plugin |
| `acme plugin set <id>` | Update plugin configuration |
| `acme plugin remove <id>` | Remove a plugin |
| `acme plugin list` | List configured plugins |
| `startall` | Start all VMs and containers (onboot=1 by default) |
| `stopall` | Stop all VMs and containers |
| `migrateall <target>` | Migrate all guests to another node |
| `task list` | Show finished task history |
| `task log <upid>` | Show task execution log |
| `task status <upid>` | Check task completion status |
| `wakeonlan <node>` | Send Wake-on-LAN packet to a node |

## Options / Props

Key options for `pvenode startall` / `pvenode stopall`:

| Name | Type | Description |
|------|------|-------------|
| `--vms` | list | Limit to specific VM/CT IDs |
| `--force` | boolean | `startall` only: start guests even if `onboot` is not set |
| `--timeout` | integer | `stopall` only: timeout in seconds for each guest shutdown task (default: 180) |

Key options for `pvenode migrateall`:

| Name | Type | Description |
|------|------|-------------|
| `<target>` | string | Target node name |
| `--max-workers` | integer | Maximum number of parallel migration jobs (falls back to `max_workers` in `datacenter.cfg`; one of both must be set) |
| `--vms` | list | Limit to specific VM/CT IDs |
| `--with-local-disks` | boolean | Migrate VMs with local disks |

Key options for `pvenode task list`:

| Name | Type | Description |
|------|------|-------------|
| `--errors` | boolean | Show only failed tasks |
| `--source` | enum | Filter by source: `all`, `active`, `archive` |
| `--limit` | integer | Maximum number of tasks to return |

General output option:

| Name | Type | Description |
|------|------|-------------|
| `--output-format` | enum | Output format: `json`, `json-pretty`, `yaml`, `text` |

## Notes

- `pvenode startall --force` starts all VMs regardless of `onboot` setting; use with care.
- ACME certificate management integrates with Let's Encrypt and other ACME-compatible CAs.
- `pvenode stopall` sends a shutdown signal and waits; use `--timeout` to set a maximum wait time.
- `pvenode migrateall --maxworkers` is the deprecated spelling of `--max-workers`.
- Task UPIDs can be obtained from `pvenode task list` or API responses.
- `pvenode acme cert order --force` now forces renewal even if the certificate is not yet due for renewal (previously described as "expiry more than 30 days away"). The `--api` DNS plugin list grew (for example `arubabusiness`, `baidu`, `bh`, `bhosted`, `calrissia`, `cdmon`); see `pvenode acme plugin add --help`.
- Source: https://pve.proxmox.com/pve-docs/pvenode.1.html (pve-docs 9.3.1, git.proxmox.com pve-docs commit fd588bc, retrieved 2026-12-23)

## Related

- [pvecm.md](./pvecm.md)
- [pveum.md](./pveum.md)
- [ha-manager.md](./ha-manager.md)

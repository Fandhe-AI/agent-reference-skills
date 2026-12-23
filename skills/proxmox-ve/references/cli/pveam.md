# pveam

Proxmox VE Appliance Manager. Downloads and manages LXC container OS templates from the Proxmox template repository.

## Signature / Usage

```bash
pveam <COMMAND> [OPTIONS]
pveam help [<COMMAND>]
```

## Subcommands

| Subcommand | Description |
|------------|-------------|
| `update` | Refresh the container template database from the repository |
| `available` | List available templates from the online repository |
| `download <storage> <template>` | Download a template to a storage location |
| `list <storage>` | List templates stored on a given storage |
| `remove <template_path>` | Remove a template |

## Options / Props

Key options for `pveam available`:

| Name | Type | Description |
|------|------|-------------|
| `--section` | enum | Filter by category: `system`, `mail`, `turnkeylinux` |

Key options for `pveam download`:

| Name | Type | Description |
|------|------|-------------|
| `<storage>` | string | Target storage ID (must support `vztmpl` content type) |
| `<template>` | string | Template filename (as shown in `pveam available`) |

## Notes

- The template list is updated daily by the `pve-daily-update` timer; run `pveam update` to refresh it manually.
- The storage must be configured with content type `vztmpl` to accept templates.
- Downloaded templates are passed to `pct create <vmid> <ostemplate>` as the positional `<ostemplate>` argument.
- Use the template name as shown by `pveam available`, e.g. `alpine-3.12-default_20200823_amd64.tar.xz`, `archlinux-base_20210420-1_amd64.tar.gz` or `debian-10.0-standard_10.0-1_amd64.tar.gz`.
- Source: https://pve.proxmox.com/pve-docs/pveam.1.html, https://pve.proxmox.com/pve-docs/pct.1.html (pve-docs 9.3.1, git.proxmox.com pve-docs commit fd588bc, retrieved 2026-12-23)

## Related

- [pct.md](./pct.md)
- [pvesm.md](./pvesm.md)

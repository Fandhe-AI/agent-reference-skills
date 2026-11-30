---
source: https://docs.cloud.google.com/migration-center/docs/manage-collector-cli
---

# Manage the discovery client CLI (mcdc)

Manage the `mcdc` CLI after download: automatic version check, configuration properties, usage statistics and deleting collected data from the local database.

## Signature / Usage

### Version check and proxy

By default the CLI checks for a new version once every 24 hours (requires an internet connection). Configure a proxy, replacing `PROXY` with the IP address of the HTTP or HTTPS proxy, for example `127.0.0.1:7777` or `socks5://127.0.0.1:1234`. The source calls `PROXY` an HTTP or HTTPS proxy but also gives a `socks5://` example; whether SOCKS5 proxies are supported for the version check is not confirmed.

```bash
./mcdc config set proxy PROXY
```

Deactivate the automatic version check:

```bash
./mcdc config set disable_version_checking true
```

### Manage configuration properties

```bash
./mcdc config list
```

Print the value of a property (replace `PROPERTY_NAME`):

```bash
./mcdc config get PROPERTY_NAME
```

Reset a property to its default value:

```bash
./mcdc config unset proxy
```

### Usage statistics

Disable sending usage statistics:

```bash
./mcdc config set disable_usage_reporting true
```

Enable sending usage statistics:

```bash
./mcdc config set disable_usage_reporting false
```

### Delete collected data from the host machine

After exporting to Migration Center or finishing an offline assessment, delete the data from the local database. Replace `DATABASE_NAME` with the path to the database where the collected data is stored; typically it is in the directory where you installed the `mcdc` CLI. `-db` (one dash) is how the source writes the flag on every page that shows this command; it is not confirmed against the CLI's own help.

```bash
./mcdc discover purge-db -db DATABASE_NAME
```

## Options / Props

| Property | Value | Effect |
|---|---|---|
| `proxy` | Proxy address, for example `127.0.0.1:7777` or `socks5://127.0.0.1:1234` | Proxy used for the version check |
| `disable_version_checking` | `true` | Turns off the check every 24 hours |
| `disable_usage_reporting` | `true` or `false` | Controls pseudoanonymized usage statistics sent to Google |

## Notes

- Source: https://docs.cloud.google.com/migration-center/docs/manage-collector-cli (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The twin shows each command for Linux (`./mcdc`) and Windows (`mcdc.exe`); the Windows forms are omitted here.
- Usage statistics are handled in accordance with the Google Cloud Privacy Notice (https://cloud.google.com/terms/cloud-privacy-notice).
- `discover purge-db` deletes collected data in the local database: export or assess first, and try it on a test database before relying on it.
- Distance: the installed Windows application is described in [discovery-client-management-and-security.md](./discovery-client-management-and-security.md).

## Related

- [mcdc-cli-overview-requirements-download.md](./mcdc-cli-overview-requirements-download.md)
- [mcdc-guest-discovery.md](./mcdc-guest-discovery.md)

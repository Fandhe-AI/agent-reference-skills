---
source: https://developers.cloudflare.com/hyperdrive/reference/cli-commands/
---

# Hyperdrive CLI commands

Commands for creating, updating, listing, getting, and deleting Hyperdrive configurations with the Cloudflare CLI (`cf hyperdrive ...`) and Wrangler (`wrangler hyperdrive ...`). General Wrangler usage and configuration belong to the cloudflare-wrangler skill.

## Signature / Usage

### Cloudflare CLI (`cf`)

`cf hyperdrive create` and `cf hyperdrive replace` accept individual origin flags (`--origin-scheme`, `--origin-host`, `--origin-port`, `--origin-database`, `--origin-user`, `--origin-password`) instead of a single connection string flag. `cf hyperdrive create` does not accept caching flags: use `cf hyperdrive edit` after creation to update caching settings, mTLS certificates, name, or `--origin-connection-limit` without resending origin credentials. `cf hyperdrive` commands operate on remote Cloudflare resources only (`--local` is not supported); for local development configure `dev.connectionString` or `CLOUDFLARE_HYPERDRIVE_LOCAL_CONNECTION_STRING_<BINDING_NAME>` (see `local-development.md`).

```sh
cf hyperdrive create [options]
cf hyperdrive delete <hyperdrive-id>
cf hyperdrive edit <hyperdrive-id> [options]
cf hyperdrive get <hyperdrive-id>
cf hyperdrive list [options]
cf hyperdrive mtls bind [options]
cf hyperdrive replace <hyperdrive-id> [options]
cf hyperdrive restart <hyperdrive-id>
```

### Wrangler

```sh
npx wrangler hyperdrive create <NAME>
npx wrangler hyperdrive update <ID>
npx wrangler hyperdrive get <ID>
npx wrangler hyperdrive list
npx wrangler hyperdrive delete <ID>
npx wrangler hyperdrive planetscale signature
```

## Options / Props

### `cf` commands and flags

All `cf` commands also accept `--dry-run` (validate and show what would happen without executing); commands that take a request body accept `--body` (raw JSON). Full per-flag descriptions: https://developers.cloudflare.com/hyperdrive/reference/cli-commands/

| Command | Flags |
|---------|-------|
| `cf hyperdrive create` | `--mtls-ca-certificate-id`, `--mtls-certificate-id`, `--mtls-sslmode`, `--name` (required), `--origin-connection-limit`, `--integration-custom-database-name`, `--integration-database-branch-name`, `--integration-database-name`, `--integration-organization-name`, `--integration-provider`, `--integration-scheme`, `--origin-database`, `--origin-password`, `--origin-scheme`, `--origin-user`, `--origin-host`, `--origin-port`, `--origin-access-client-id`, `--origin-access-client-secret`, `--origin-service-id` |
| `cf hyperdrive delete <hyperdrive-id>` | `--force` |
| `cf hyperdrive edit <hyperdrive-id>` | `--caching-disabled`, `--caching-max-age`, `--caching-stale-while-revalidate`, `--mtls-ca-certificate-id`, `--mtls-certificate-id`, `--mtls-sslmode`, `--name`, `--origin-connection-limit` |
| `cf hyperdrive get <hyperdrive-id>` | none |
| `cf hyperdrive integration planetscale signature` | none |
| `cf hyperdrive list` | `--page`, `--per-page` |
| `cf hyperdrive mtls bind` | `--enabled` (required), `--mtls-certificate-id` (required) |
| `cf hyperdrive replace <hyperdrive-id>` | `--caching-disabled`, `--caching-max-age`, `--caching-stale-while-revalidate`, `--mtls-ca-certificate-id`, `--mtls-certificate-id`, `--mtls-sslmode`, `--name` (required), `--origin-database` (required), `--origin-password` (required), `--origin-scheme` (required), `--origin-user` (required), `--origin-host`, `--origin-port`, `--origin-access-client-id`, `--origin-access-client-secret`, `--origin-service-id`, `--origin-connection-limit` |
| `cf hyperdrive restart <hyperdrive-id>` | none |

### Wrangler commands

`hyperdrive create <NAME>` (`<NAME>` string, required) and `hyperdrive update <ID>` (`<ID>` string, required) flags:

| Name | Type | Description |
|------|------|-------------|
| `--name` | string | (`update` only) Give your config a new name |
| `--connection-string` | string | The connection string for the database you want Hyperdrive to connect to - ex: protocol://user:password@host:port/database |
| `--service-id` | string | The Workers VPC Service ID of the origin database |
| `--origin-host` (alias `--host`) | string | The host of the origin database |
| `--origin-port` (alias `--port`) | number | The port number of the origin database |
| `--origin-scheme` (alias `--scheme`) | string | The scheme used to connect to the origin database (`create` default: postgresql) |
| `--database` | string | The name of the database within the origin database |
| `--origin-user` (alias `--user`) | string | The username used to connect to the origin database |
| `--origin-password` (alias `--password`) | string | The password used to connect to the origin database |
| `--access-client-id` | string | The Client ID of the Access token to use when connecting to the origin database |
| `--access-client-secret` | string | The Client Secret of the Access token to use when connecting to the origin database |
| `--caching-disabled` | boolean | Disables the caching of SQL responses |
| `--max-age` | number | Specifies max duration for which items should persist in the cache, cannot be set when caching is disabled |
| `--swr` | number | Indicates the number of seconds cache may serve the response after it becomes stale, cannot be set when caching is disabled |
| `--ca-certificate-id` (alias `--ca-certificate-uuid`) | string | Sets custom CA certificate when connecting to origin database. Must be valid UUID of already uploaded CA certificate. |
| `--mtls-certificate-id` (alias `--mtls-certificate-uuid`) | string | Sets custom mTLS client certificates when connecting to origin database. Must be valid UUID of already uploaded public/private key certificates. |
| `--sslmode` | string | Sets sslmode for connecting to database. For PostgreSQL: 'require, verify-ca, verify-full'. For MySQL: 'REQUIRED, VERIFY_CA, VERIFY_IDENTITY'. |
| `--origin-connection-limit` | number | The (soft) maximum number of connections that Hyperdrive may establish to the origin database |
| `--binding` | string | (`create` only) The binding name of this resource in your Worker |
| `--update-config` | boolean | (`create` only) Automatically update your config file with the newly added resource |

`hyperdrive delete <ID>`, `hyperdrive get <ID>`: `<ID>` string, required, the ID of the Hyperdrive config. `hyperdrive list` takes no arguments.

Global flags: `--version` (alias `-v`), `--cwd`, `--config` (alias `-c`), `--env` (alias `-e`), `--env-file`, `--install-skills` (default false), `--profile`.

## Notes

- Source: https://developers.cloudflare.com/hyperdrive/reference/cli-commands/ (cloudflare-docs production `71961e3c3c7862e3c5f3cad99e20e1c41f1a3466`, retrieved 2026-12-24). The page was renamed from `wrangler-commands` to `cli-commands` and now documents `cf` alongside Wrangler.
- Corrected from the official docs: the official global-flags block writes the aliases as `--v`, `--c` and `--e`; the real Wrangler short aliases are single-dash `-v`, `-c` and `-e`.
- `cf hyperdrive mtls bind` enables an uploaded CA or client certificate for Hyperdrive (required before a configuration can use it). Wrangler has no equivalent command; see [TLS/SSL certificates](./tls-ssl-certificates.md).
- `hyperdrive planetscale signature` is experimental: generates a signed authorization for creating a Cloudflare-billed PlanetScale database (see [planetscale](./planetscale.md)).
- Wrangler installation and global flags in general: see the cloudflare-wrangler skill.

## Related

- [Getting started](./get-started.md)
- [Rotating database credentials](./rotate-credentials.md)
- [TLS/SSL certificates](./tls-ssl-certificates.md)
- [Tune connection pooling](./tune-connection-pool.md)

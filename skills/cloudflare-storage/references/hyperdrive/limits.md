---
source: https://developers.cloudflare.com/hyperdrive/platform/limits/
---

# Limits

Configuration, connection, and query limits for Hyperdrive on Free and Paid plans.

## Signature / Usage

```sh
npx wrangler hyperdrive update <HYPERDRIVE_ID> --origin-connection-limit=<MAX_CONNECTIONS>
```

## Options / Props

Configuration limits:

| Limit | Free | Paid |
| --- | --- | --- |
| Maximum configured databases | 10 per account | 100 per account |
| Maximum username length | 63 characters (bytes) | 63 characters (bytes) |
| Maximum database name length | 63 characters (bytes) | 63 characters (bytes) |

Connection limits:

| Limit | Free | Paid |
| --- | --- | --- |
| Initial connection timeout | 15 seconds | 15 seconds |
| Idle connection timeout | 10 minutes | 10 minutes |
| Maximum origin database connections (per configuration) | ~20 connections | up to 1,500 connections |

Query limits:

| Limit | Free | Paid |
| --- | --- | --- |
| Maximum query (statement) duration | 60 seconds | 60 seconds |
| Maximum cached query response size | 50 MB | 50 MB |

## Notes

- Source: https://developers.cloudflare.com/hyperdrive/platform/limits/ (cloudflare-docs production `71961e3c3c7862e3c5f3cad99e20e1c41f1a3466`, retrieved 2026-12-24).
- Username and database name length limits are enforced by PostgreSQL; some providers enforce smaller limits.
- Hyperdrive is distributed: a client may be unable to reach an existing pool, in which case a new pool with its own allocation is created, so connection counts may occasionally exceed the listed limits.
- No limit on concurrent client connections from Workers; origin connections are limited because hosted databases have limits.
- Queries exceeding the maximum duration are terminated. Responses larger than 50 MB are not cached but still returned.
- Pool exhaustion errors: `Failed to acquire a connection from the pool.` (connections held too long; Postgres.js with `prepare: false` can also cause this) and `Server connection attempt failed: connection_refused` (firewall or provider connection limit). See [troubleshooting](./troubleshooting.md).
- Request a limit increase: open [Limits in the Cloudflare dashboard](https://dash.cloudflare.com/?to=/:account/limits-usage) (**Manage account** > **Settings** > **Limits**), select **Request increase**, then choose the product and limit. If the product is listed but the limit is missing, select **Other** and describe the limit. If Cloudflare can increase the limit, they will contact you with next steps.
- You can also ask questions in the Hyperdrive channel on Cloudflare's Discord community.

## Related

- [Tune connection pooling](./tune-connection-pool.md)
- [Pricing](./pricing.md)
- [Troubleshoot and debug](./troubleshooting.md)

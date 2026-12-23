---
source: https://developers.cloudflare.com/cf/wrangler/
---

# cf for Wrangler users

If you build with [Wrangler](https://developers.cloudflare.com/workers/wrangler/), most of what you know carries over to `cf`.

## Signature / Usage

### What stays the same

Workers, bindings, compatibility dates, versions, and deployments work the same way. When you migrate, `cf migrate` keeps your Worker name, bindings, resource IDs, routes, and triggers. Local secrets in `.dev.vars` keep working under `cf dev`.

### Command difference example

Wrangler accepts a D1 database name, while `cf` expects the database ID:

```sh
wrangler d1 execute my-database --remote --command "SELECT 1"
cf d1 query <DATABASE_ID> --sql "SELECT 1"
```

### Migrate

Preview the changes, then run the migration:

```sh
cf migrate --dry-run
cf migrate
```

`cf migrate` reads the Wrangler configuration file and writes `cloudflare.config.ts` beside it. It converts bindings, routes, triggers, and environments, adds `cf` to the project as a development dependency, and runs project setup when it detects a framework. For plain Worker projects without a detected framework, it keeps Wrangler's bundler unless the project already uses the Cloudflare Vite plugin, so you do not need to adopt Vite to migrate.

## Options / Props

### What changes

| Area | Wrangler | `cf` |
| --- | --- | --- |
| Coverage | Workers and a subset of Cloudflare products | The public Cloudflare API, with more than 2,900 commands |
| Sign-in | `wrangler login` | `cf auth login`, with its own credentials |
| Project configuration | `wrangler.jsonc` or `wrangler.toml` | `cloudflare.config.ts`, written in TypeScript |
| Environments | `env` blocks selected with `--env` | Modes selected with `--mode` |
| Build | Wrangler's bundler | Wrangler's bundler or the Cloudflare Vite plugin |
| Deployable artifact | Internal to Wrangler | Build Output in `.cloudflare/output/v1/` |
| Output | Tables for many commands, with `--json` on some | JSON for most API commands |
| Resource identifiers | Names for many resources | The IDs that the Cloudflare API expects |
| Local and remote data | Some commands default to local data | Remote. `--local` works only for supported KV, D1, and R2 commands |

## Notes

- Source: https://developers.cloudflare.com/cf/wrangler/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- You do not need to migrate a project to start using `cf`. Resource and account commands, such as `cf d1 list` or `cf r2 buckets list`, work in any directory, including an unmigrated Wrangler project. They do not read the Wrangler configuration file, so they do not use its `account_id`. Set `CLOUDFLARE_ACCOUNT_ID` or choose an account when `cf` asks.
- Until you migrate, keep using Wrangler for development and deployment (`wrangler dev`, `wrangler deploy`), and use `cf` for account and resource tasks, including products that Wrangler does not cover.
- `cf` does not reuse your Wrangler login. In automation, both tools read `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`.
- Unmigrated projects: `cf dev`, `cf build`, and `cf deploy` read `cloudflare.config.ts` and do not read `wrangler.jsonc` or `wrangler.toml` directly. Without `cloudflare.config.ts`, these commands and `cf init .` check for a Wrangler configuration file first. In a terminal with one such file, `cf` asks whether to run `cf migrate`. If you decline, or in CI and other non-interactive runs, `cf` stops without changing any files. If multiple Wrangler configuration files exist, it stops and asks you to choose one with `cf migrate --wrangler-config <file>`.
- Migrate when you want to write configuration in TypeScript with inferred binding types, use one CLI for project, account, and resource tasks, or build once and deploy the same Build Output later.
- Durable Object migrations, Workflows, Containers, and package scripts need manual work after migration. See [migrate.md](./migrate.md).
- Wrangler does not read `cloudflare.config.ts`. If you still run Wrangler commands in a migrated project, keep the Wrangler configuration file until you no longer need them.
- For Wrangler's own commands, such as `wrangler d1`, see the cloudflare-wrangler skill.

## Related

- [migrate.md](./migrate.md)
- [reference-commands.md](./reference-commands.md)
- [get-started.md](../getting-started/get-started.md)

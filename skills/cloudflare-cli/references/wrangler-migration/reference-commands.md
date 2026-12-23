---
source: https://developers.cloudflare.com/cf/wrangler/reference/
---

# Wrangler to cf reference: commands

`cf migrate` converts a Wrangler project to `cf` for you; see [migrate.md](./migrate.md). Use this page to find the `cf` equivalent of a Wrangler command.

## Signature / Usage

### Commands

Most Wrangler commands have a `cf` equivalent, although the command name and arguments can differ. To find the `cf` command for a task, describe the task to `cf cli search`, then inspect the match with `cf schema`:

```sh
cf cli search "create a D1 database"
cf schema d1 create
```

You can also add `--help` to a command group, such as `cf d1 --help`, to list its commands and options, or ask a coding agent for the `cf` equivalent ([agents.md](../getting-started/agents.md)).

### Secrets

The `wrangler secret` commands are under `cf workers secrets`. To add or change a single secret, use `update` where you used `put` in Wrangler, and pass the Worker name with `--worker`:

```sh
cf workers secrets update <SECRET_NAME> --worker <WORKER_NAME>
```

In a terminal, `cf` asks you to choose the secret type and then to enter the value, which it masks as you type. In CI or a script, pass `--type secret_text` and pipe the value through standard input:

```sh
echo "$SECRET_VALUE" | cf workers secrets update <SECRET_NAME> --worker <WORKER_NAME> --type secret_text
```

The group also has `list`, `get`, `delete`, and `bulk-edit` commands. Run `cf workers secrets --help` to see their options. To upload secrets with a new Worker version instead, pass `--secrets-file <PATH>` to `cf deploy` or `cf workers versions create`.

### Convert environments to modes

Wrangler environments inherit some top-level fields. `cloudflare.config.ts` does not merge environments. It returns one complete configuration for each mode instead. `cf migrate` writes a `switch (ctx.mode)` statement with one `case` for each environment (see [migrate.md](./migrate.md), Environments). Replace `--env <NAME>` with `--mode <NAME>` on project commands, such as `cf dev`, `cf build`, `cf deploy`, `cf workers versions create`, and `cf workers triggers deploy`.

## Options / Props

### Command equivalents

| Wrangler | `cf` |
| --- | --- |
| Worker versions and deployments | `cf workers versions`, `cf workers deployments` |
| `wrangler secret put` | `cf workers secrets update` |
| `wrangler tail <WORKER_NAME>` | `cf observability tail --worker <WORKER_NAME>` |

### Default mode without `--mode`

| Command | Vite bundler | Wrangler bundler |
| --- | --- | --- |
| `cf dev` | `development` | `undefined` |
| `cf build` and `cf deploy` | `production` | `undefined` |
| API commands, such as `cf d1 list` | `undefined` | `undefined` |

## Notes

- Source: https://developers.cloudflare.com/cf/wrangler/reference/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- `cf observability tail` streams events from [Workers Logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/), so turn on Workers Logs for the Worker first.
- Resource commands in `cf` take the identifiers that the Cloudflare API expects, such as a D1 database ID rather than its name. They act on remote resources. `--local` works only for a few resources that local development provides, such as KV keys, D1 through `cf d1 raw`, `cf d1 migrations list`, and `cf d1 migrations apply`, and R2 objects. Commands without a local equivalent, such as `cf d1 query`, return an error. Refer to [Local resource data](https://developers.cloudflare.com/cf/projects/#local-resource-data).
- API commands evaluate `cloudflare.config.ts` only to read `accountId` and `complianceRegion`. If `accountId` depends on the mode, a Vite build and an API command can resolve different accounts. Keep `accountId` independent of the mode, or pass the same `--mode` to every command. Refer to [Modes](https://developers.cloudflare.com/cf/projects/#modes).
- For the Wrangler side of these commands, such as `wrangler d1` and `wrangler secret`, see the cloudflare-wrangler skill.

## Related

- [reference-config.md](./reference-config.md)
- [migrate.md](./migrate.md)
- [wrangler.md](./wrangler.md)

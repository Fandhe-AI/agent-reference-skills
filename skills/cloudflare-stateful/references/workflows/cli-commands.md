---
source: https://developers.cloudflare.com/workflows/reference/cli-commands/
---

# CLI commands (Wrangler and cf)

Summary of `wrangler workflows` subcommands and of the Cloudflare CLI (`cf`) `cf workflows` commands for managing Workflows and their instances; full Wrangler flag documentation lives in the cloudflare-wrangler skill. The official page was renamed from `wrangler-commands` to `cli-commands` and now has a `cf` tab and a Wrangler tab (the old URL redirects).

## Signature / Usage

```sh
npx wrangler workflows list
npx wrangler workflows describe <NAME>
npx wrangler workflows delete <NAME>
npx wrangler workflows trigger <NAME> [PARAMS]
npx wrangler workflows instances list <NAME>
npx wrangler workflows instances describe <NAME> [ID]
npx wrangler workflows instances send-event <NAME> <ID>
npx wrangler workflows instances terminate <NAME> <ID>
npx wrangler workflows instances restart <NAME> <ID>
npx wrangler workflows instances pause <NAME> <ID>
npx wrangler workflows instances resume <NAME> <ID>
npx wrangler workflows instances delete <NAME> [ID]
```

`cf workflows` commands (Cloudflare CLI, deployed Workflows via the Cloudflare API; `--local` is not supported):

```sh
cf workflows list [options]
cf workflows get <workflow-name>
cf workflows delete <workflow-name>
cf workflows instances create <workflow-name> [options]
cf workflows instances list --workflow-name <WORKFLOW_NAME>
cf workflows instances get <instance-id> --workflow-name <WORKFLOW_NAME>
cf workflows instances events send <event-type> --workflow-name <WORKFLOW_NAME> --instance-id <INSTANCE_ID>
cf workflows instances pause <instance-id> --workflow-name <WORKFLOW_NAME> --status pause
cf workflows instances resume <instance-id> --workflow-name <WORKFLOW_NAME> --status resume
cf workflows instances terminate <instance-id> --workflow-name <WORKFLOW_NAME> --status terminate
cf workflows instances restart <instance-id> --workflow-name <WORKFLOW_NAME> --status restart
cf workflows instances delete <instance-id> --workflow-name <WORKFLOW_NAME>
```

## Options / Props

### cf workflows

Commands in the official `cf` tab: `workflows list` (`--per-page`, `--page`, `--search`), `get`, `delete`, `instances create` (`--instance-id`, `--instance-retention-error`, `--instance-retention-success`, `--params`, `--body`), `instances list` (`--workflow-name` required, `--page`, `--per-page`, `--cursor`, `--start`, `--end`), `instances get`, `instances delete`, `instances batch create`, `instances batch delete` (`--instances` required), `instances events send` (`--workflow-name`, `--instance-id` required), `instances pause` / `resume` / `restart` / `terminate` (`--workflow-name` required; `--rollback`, `--from-count`, `--from-name`), `instances step get` (`--name` required, `--attempt`, `--text`), `concurrency create` / `get` / `list` / `edit` / `delete` (account-scoped concurrency keys; create takes `--name`, `--limit`, `--grouped`), `settings get` / `edit` (`--default-retention-success-retention`, `--default-retention-error-retention`) and `versions get` / `graph` / `list`. Every command also accepts `--dry-run`; delete-style commands accept `--force`; most accept `--body` (raw JSON request body).

### wrangler workflows

Flags shared by every subcommand:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| --local | boolean | — | Interact with a local dev session |
| --port | number | 8787 | Port of the local dev session |
| --json | boolean | false | Output the raw API response as JSON |

Subcommand-specific flags and arguments:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `list` --page | number | 1 | Show a specific page of the listing |
| `list` --per-page | number | — | Maximum workflows per page |
| `describe` / `delete` `<NAME>` | string (required) | — | Workflow name; `delete` also deletes the Workflow's instances |
| `trigger` `<NAME>` | string (required) | — | Workflow name |
| `trigger` `[PARAMS]` | string | — | Params for the instance, encoded as a JSON string |
| `trigger` --id | string | random UUIDv4 | Custom instance ID |
| `instances list` --reverse | boolean | false | Reverse order of the instances table |
| `instances list` --status | string | — | Filter by status: queued, running, paused, errored, terminated, complete |
| `instances list` --date-start | string | — | Only instances created at or after this ISO 8601 date |
| `instances list` --date-end | string | — | Only instances created at or before this ISO 8601 date (a date without time covers the whole UTC day) |
| `instances list` --page / --per-page | number | 1 / — | Pagination |
| `instances describe` `[ID]` | string | latest | Instance ID, or `latest` |
| `instances describe` --step-output | boolean | true | Include step output (set false to avoid clutter) |
| `instances describe` --truncate-output-limit | number | 5000 | Truncate step output after this many characters |
| `instances send-event` `<ID>` | string (required) | — | Instance ID, or `latest` |
| `instances send-event` --type | string (required) | — | Workflow event type |
| `instances send-event` --payload | string | `{}` | JSON string payload (for example `'{"key": "value"}'`) |
| `instances terminate` --rollback | boolean | false | Run registered rollback handlers before terminating |
| `instances restart` --from-step-name | string | — | Step name to restart from |
| `instances restart` --from-step-count | number | 1 | 1-based occurrence of the step name/type |
| `instances restart` --from-step-type | string | do | Step type, used when a name is shared across types |
| `instances delete` `[ID]` | string | — | Instance IDs (`latest` deletes the most recent) |
| `instances delete` --filename | string | — | JSON file containing an array of instance IDs |

## Notes

- `<ID>` accepts `latest` for the most recent instance on describe, send-event, terminate, restart, pause, resume, and delete.
- `cf` instance commands take an explicit instance ID (from `cf workflows instances list --workflow-name <WORKFLOW_NAME>`). For `pause`, `resume`, `terminate` and `restart`, pass `--status` with the value matching the subcommand (for example `--status pause`); the `--status` value, not the subcommand, selects the action. `terminate` and `delete` ask for confirmation; add `--force` in non-interactive shells. Argument spellings come from the official `cf` tab (`cf` is in beta and was not installed to confirm with `--help`).
- Wrangler global flags (`--config`, `--env`, `--cwd`, `--env-file`, `--profile`, version, and so on) are covered in the cloudflare-wrangler skill, as are the command pages for the rest of Wrangler.
- `terminate` is irreversible and `delete` removes state; run them only against the intended Workflow.
- `--local` requires Wrangler 4.79.0 or greater and a running `wrangler dev` session; see [local-development.md](./local-development.md).
- Source: https://developers.cloudflare.com/workflows/reference/cli-commands/index.md (cloudflare-docs production 9849621, fetched 2026-12-10)

## Related

- [local-development.md](./local-development.md)
- [trigger-workflows.md](./trigger-workflows.md)
- [workflow-instance.md](./workflow-instance.md)

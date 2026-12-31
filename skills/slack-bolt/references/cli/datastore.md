---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_bulk-delete
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_bulk-get
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_bulk-put
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_count
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_delete
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_get
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_put
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_query
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_datastore_update
---

# slack datastore

Read and write items in an app datastore from the terminal.

## Signature / Usage

```text
slack datastore <subcommand> <expression> [flags]
slack datastore bulk-delete <expression> [flags]
slack datastore bulk-get <expression> [flags]
slack datastore bulk-put <expression> [flags]
slack datastore count [expression] [flags]
slack datastore delete <expression> [flags]
slack datastore get <expression> [flags]
slack datastore put <expression> [flags]
slack datastore query <expression> [flags]
slack datastore update <expression> [flags]
```

```shell
$ slack datastore put --datastore tasks '{"item": {"id": "42", "description": "Create a PR", "status": "Done"}}'
$ slack datastore get '{"datastore": "tasks", "id": "42"}'
$ slack datastore bulk-delete --datastore tasks '{"ids": ["12", "42"]}'
$ slack datastore query --datastore tasks '{"limit": 8}' --output json
$ slack datastore query --datastore tasks '{"expression": "#status = :status", "expression_attributes": {"#status": "status"}, "expression_values": {":status": "In Progress"}}'
```

## Options / Props

| Command | Flag | Default | Purpose |
| --- | --- | --- | --- |
| all subcommands | `--datastore` string | — | Datastore name (can be inside the expression instead) |
| all subcommands | `--show` | — | Only build the JSON expression |
| all subcommands | `--unstable` | — | Experimental features |
| `get`, `bulk-get`, `query` | `--output` string | `text` | `text` or `json` |
| `bulk-put` | `--from-file` string | — | Load items from a JSON Lines file |
| `query` | `--to-file` string | — | Save items as JSON Lines |

| Subcommand | Effect |
| --- | --- |
| `put` | Create or replace one item |
| `update` | Create or update one item |
| `get` / `delete` | One item by ID |
| `bulk-put` / `bulk-get` / `bulk-delete` | Several items |
| `query` | Find items; accepts `limit` and `cursor` |
| `count` | Count all items or those matching an expression |

## Notes

- Supported for apps deployed to Slack managed infrastructure; other apps can try with `--force`.
- `delete` and `bulk-delete` remove items, and `put` / `bulk-put` replace existing ones; check the datastore name and the target app before running them.

## Related

- [platform](./platform.md)

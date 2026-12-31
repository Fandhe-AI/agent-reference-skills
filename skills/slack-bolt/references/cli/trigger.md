---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_trigger
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_trigger_access
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_trigger_create
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_trigger_delete
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_trigger_info
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_trigger_list
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_trigger_update
---

# slack trigger

Create, list, update, delete workflow triggers and control who can run them.

## Signature / Usage

```text
slack trigger [flags]
slack trigger access --trigger-id <id> [flags]
slack trigger create [flags]
slack trigger delete --trigger-id <id> [flags]
slack trigger info --trigger-id <id> [flags]
slack trigger list [flags]
slack trigger update --trigger-id <id> [flags]
```

```shell
$ slack trigger create --trigger-def "triggers/shortcut_trigger.ts"
$ slack trigger create --workflow "#/workflows/my_workflow"
$ slack trigger access --trigger-id Ft01234ABCD --revoke \
    --users USLACKBOT,U012345678
$ slack trigger list --team T0123456 --app local
```

## Options / Props

| Command | Flag | Default | Purpose |
| --- | --- | --- | --- |
| `create`, `update` | `--title` string | `My Trigger` | Trigger title |
| `create`, `update` | `--description` string | — | Description |
| `create`, `update` | `--workflow` string | — | `"#/workflows/<workflow_callback_id>"` |
| `create`, `update` | `--trigger-def` string | — | Trigger definition file; overrides other property flags |
| `create`, `update` | `--interactivity` | — | With `--workflow`, add a `slack#/types/interactivity` parameter |
| `create`, `update` | `--interactivity-name` string | `interactivity` | Name of that parameter |
| `create` | `--manifest-source` string | — | `local` or `remote` |
| `create` | `--org-workspace-grant` string | — | Org workspace ID or `all` |
| `update`, `delete`, `info` | `--trigger-id` string | — | Trigger ID |
| `list` | `-L, --limit` int | `4` | Maximum triggers shown |
| `list` | `-T, --type` string | `all` | `all`, `shortcut`, `event`, `scheduled`, `webhook`, `external` |
| `access` | `-T, --trigger-id` string | — | Trigger ID |
| `access` | `-A, --app-collaborators` | — | Only app collaborators |
| `access` | `-E, --everyone` | — | Everyone in the workspace |
| `access` | `-G, --grant` / `-R, --revoke` | — | Add or remove `--users` or `--channels` |
| `access` | `-U, --users` string | — | Comma-separated user IDs |
| `access` | `-C, --channels` string | — | Comma-separated channel IDs |
| `access` | `-W, --workspaces` string | — | Comma-separated workspace IDs |
| `access` | `-O, --organizations` string | — | Comma-separated organization IDs |
| `access` | `--include-app-collaborators` | — | Add collaborators to the named entities |
| `access` | `-I, --info` | — | Show who has access |

## Notes

- `update` replaces the whole definition; partial updates are not supported.
- The reference calls the `--trigger-def` file JSON, but its own example passes a `.ts` file.

## Related

- [function](./function.md)
- [Hooks: get-trigger](./hooks.md)

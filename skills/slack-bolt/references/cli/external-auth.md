---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_external-auth
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_external-auth_add
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_external-auth_add-secret
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_external-auth_remove
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_external-auth_select-auth
---

# slack external-auth

Configure external OAuth2 providers of a workflow app.

## Signature / Usage

```text
slack external-auth <subcommand> [flags]
slack external-auth add [flags]
slack external-auth add-secret [flags]
slack external-auth remove [flags]
slack external-auth select-auth [flags]
```

Adapted (not in the official docs): the workflow reference in the `select-auth` line is quoted.

```shell
$ slack external-auth add -p github
$ slack external-auth remove --all -p github
$ slack external-auth select-auth --workflow "#/workflows/workflow_callback" --provider google_provider --external-account user@salesforce.com
```

## Options / Props

| Command | Flag | Purpose |
| --- | --- | --- |
| `add`, `add-secret`, `remove`, `select-auth` | `-p, --provider` string | Provider key |
| `add-secret` | `-x, --secret` string | OAuth client secret used when starting the flow |
| `remove` | `-A, --all` | Remove tokens of all providers, or all of the given one |
| `select-auth` | `-E, --external-account` string | External account identifier |
| `select-auth` | `-W, --workflow` string | Workflow that gets the developer authentication |

## Notes

- Corrected from the official docs: the `select-auth` reference leaves `#/workflows/...` unquoted; a POSIX shell treats a word starting with `#` as a comment, so the value is quoted here.
- Not from the official page: `add-secret -x` puts the client secret on the command line; pass it from an environment variable rather than typing the literal value.
- Supported for apps on Slack managed infrastructure; others can try with `--force`.
- `remove` only drops tokens from your app. Invalidate them at the provider (developer console or API).
- `add` starts the OAuth2 flow; `select-auth` picks which saved developer authentication a workflow uses for external API calls.

## Related

- [function](./function.md)

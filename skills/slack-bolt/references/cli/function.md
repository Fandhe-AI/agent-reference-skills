---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_function
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_function_access
---

# slack function

Inspect custom functions and control who can use them in Workflow Builder.

## Signature / Usage

```text
slack function <subcommand> [flags]
slack function access [flags]
```

```shell
$ slack function access --name callback_id --everyone
$ slack function access --name callback_id --revoke \
    --users USLACKBOT,U012345678,U0RHJTSPQ3
```

## Options / Props

| Flag | Purpose |
| --- | --- |
| `-N, --name` string | Function `callback_id` |
| `-A, --app-collaborators` | Only app collaborators |
| `-E, --everyone` | Everyone in installed workspaces |
| `-U, --users` string | Comma-separated user IDs |
| `-G, --grant` / `-R, --revoke` | Add or remove access for `--users` |
| `-F, --file` string | Permissions from a file |
| `-I, --info` | Show current access |

## Notes

- New functions are accessible to app collaborators (reader and owner) by default.
- The restriction applies to Workflow Builder only; a trigger can still invoke a workflow containing the function.
- The `function` page examples use `function distribute`, which has no reference page; the [CLI source](https://github.com/slackapi/slack-cli/blob/main/cmd/function/access.go) registers `distribute` as an alias of `function access`.

## Related

- [trigger access](./trigger.md)

---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_collaborator
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_collaborator_add
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_collaborator_list
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_collaborator_remove
---

# slack collaborator

Add, list and remove app collaborators.

## Signature / Usage

```text
slack collaborator <subcommand> [flags]
slack collaborator add [email|user_id] [flags]
slack collaborator list [flags]
slack collaborator remove [email|user_id] [flags]
```

```shell
$ slack collaborator add bot@slack.com  # Add a collaborator from email
$ slack collaborator list                # List all of the collaborators
$ slack collaborator remove USLACKBOT
```

## Options / Props

| Command | Flag | Default | Purpose |
| --- | --- | --- | --- |
| `add` | `-P, --permission-type` string | `owner` | `owner` or `reader` |

## Notes

- A collaborator is given by Slack email address or user ID; omit it to be prompted.

## Related

- [app](./app.md)

---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_delete
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_install
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_link
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_list
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_request
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_settings
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_uninstall
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_app_unlink
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_delete
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_install
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_uninstall
  - https://docs.slack.dev/tools/slack-cli/guides/removing-an-app
---

# slack app

Install, link, inspect, uninstall and delete apps of a project.

## Signature / Usage

```text
slack app [flags]
slack app delete [flags]
slack app install [flags]
slack app link [flags]
slack app list [flags]
slack app request [flags]
slack app settings [flags]
slack app uninstall [flags]
slack app unlink [flags]
slack delete [flags]
slack install [flags]
slack uninstall [flags]
```

```shell
$ slack app install --team T0123456 --environment deployed
$ slack app link --team T0123456789 --app A0123456789 --environment deployed
$ slack app request --workspace-ids T0123456789,T9876543210
$ slack app settings --app A0123456789
$ slack app unlink --app A0123456789
$ slack app delete --team T0123456 --app local
```

## Options / Props

| Command | Flag | Purpose |
| --- | --- | --- |
| `app install` / `install` | `-E, --environment` string | `local` or `deployed` |
| `app install` / `install` | `--manifest-source` string | Source that wins manifest differences: `local` or `remote` |
| `app install` / `install` | `--org-workspace-grant` string | Grant one org workspace ID, or `all` |
| `app link` | `-E, --environment` string | Save the existing app as `local` or `deployed` |
| `app list` | `--all-org-workspace-grants` | Show every workspace grant of an org install |
| `app request` | `--workspace-ids` strings | Also check these org workspaces, at most 50 |

| Command | Effect |
| --- | --- |
| `uninstall` | Removes the app from a team; app and data are kept and it can be reinstalled |
| `delete` | Uninstalls, then permanently deletes the app and all of its data |
| `app link` | Saves an existing app ID and team ID into `apps.json` or `apps.dev.json` under `.slack` |
| `app unlink` | Removes the saved app ID from project files; the app stays in Slack |
| `app settings` | Opens app settings in the browser |
| `app request` | Shows the status of your latest install approval request |

## Notes

- Only one app can be linked per combination of team ID and environment. Use `deployed` for production and `local` for development.
- `app settings` does not support apps deployed to Run on Slack infrastructure.
- `app request` searches the authenticated account's team. A workspace account in an organization also searches the organization; an organization account searches only the organization. `--app` works outside a project.
- The CLI warns that uninstalling deletes all triggers, workflows and functions and keeps datastore records; deleting also removes datastores and cannot be undone.
- Workflow apps require a paid plan.
- Name the app and team directly. `delete` cannot be undone:

Adapted (not in the official docs): the team flag is written as `--team` instead of `-t`.

```bash
slack uninstall -a A123ABC456 --team T123ABC456
slack delete -a A123ABC456 --team T123ABC456
```

- Corrected from the official docs: the removing-an-app guide passes `-t` for the team, while the `slack uninstall` and `slack delete` references list `-w, --team`.

## Related

- [manifest](./manifest.md)
- [Enterprise Grid](./enterprise-grid.md)

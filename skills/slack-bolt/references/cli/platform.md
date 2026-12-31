---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_run
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_deploy
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_activity
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_platform
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_platform_run
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_platform_deploy
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_platform_activity
  - https://docs.slack.dev/tools/slack-cli/guides/developing-locally
---

# Run, deploy and activity logs

Local development server, deployment to the Slack Platform and platform logs.

## Signature / Usage

```text
slack run [app-file-path] [flags]
slack deploy [flags]
slack activity [flags]
slack platform <subcommand> [flags]
slack platform run [app-file-path] [flags]
slack platform deploy [flags]
slack platform activity [flags]
```

```shell
$ slack platform run ./src/app.py
$ slack platform run --cleanup
$ slack platform deploy --team T0123456  # Deploy to a specific team
$ slack platform activity -t  # Continuously poll for new activity logs
```

Custom watch paths go in `.slack/hooks.json`:

```json
{
  "config": {
    "watch": {
      "manifest": {
        "paths": ["manifest.json"]
      },
      "app": {
        "paths": ["src/"]
      }
    }
  }
}
```

## Options / Props

| Command | Flag | Default | Purpose |
| --- | --- | --- | --- |
| `run` | `--activity-level` string | `info` | Level of activity shown |
| `run` | `--cleanup` | — | Uninstall the local app on exit |
| `run` | `--no-activity` | — | Hide platform log activity |
| `run`, `deploy` | `--hide-triggers` | — | No trigger list or creation prompts |
| `run`, `deploy` | `--manifest-source` string | — | `local` or `remote` wins differences |
| `run`, `deploy` | `--org-workspace-grant` string | — | Org workspace ID or `all` |
| `activity` | `--component` string | — | Filter by component type |
| `activity` | `--component-id` string | — | Filter by function or workflow ID |
| `activity` | `--event` string | — | Filter by event type |
| `activity` | `--source` string | — | `slack` or `developer` |
| `activity` | `--trace-id` string | — | Filter by trace ID |
| `activity` | `--level` string | `info` | Minimum level: `trace`, `debug`, `info`, `warn`, `error`, `fatal` |
| `activity` | `--limit` int | `100` | Number of logs fetched |
| `activity` | `--min-date-created`, `--max-date-created` int | — | Unix time bounds in microseconds |
| `activity` | `-t, --tail` | — | Keep polling |
| `activity` | `-i, --interval` int | `3` | Poll interval, seconds |
| `activity` | `--idle` int | `5` | Minutes without results before exit |

## Notes

- The `platform run`, `platform deploy` and `platform activity` forms take the same flags.
- `run` watches files and restarts the server; a change to `manifest.json` reinstalls the app. A restart clears application state.
- Default watch covers all `.py` files (Bolt for Python) or all `.js` files (Bolt for JavaScript) from the root.
- When `manifest.source` is `remote` in `.slack/config.json`, edit the manifest in App Settings.
- `deploy` overwrites the app already deployed to the chosen team; confirm the team and coordinate with other collaborators first.

## Related

- [Hooks and watch configuration](./hooks.md)
- [manifest](./manifest.md)
- [env](./env.md)

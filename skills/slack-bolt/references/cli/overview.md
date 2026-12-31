---
source:
  - https://docs.slack.dev/tools/slack-cli
  - https://docs.slack.dev/tools/slack-cli/guides/running-slack-cli-commands
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack
  - https://docs.slack.dev/tools/slack-cli/reference/experiments
---

# Slack CLI overview and global flags

The `slack` command creates, runs and deploys Bolt (JavaScript, Python) and Deno Slack SDK apps.

## Signature / Usage

```text
slack <command> <subcommand> [flags]
slack <subcommand> --help
```

```shell
$ slack login                    # Log in to your Slack account
$ slack create                   # Create a new Slack app
$ slack init                     # Initialize an existing Slack app
$ slack run                      # Start a local development server
$ slack deploy                   # Deploy to the Slack Platform
$ slack docs search "Block Kit"  # Search Slack developer docs
```

## Options / Props

| Flag | Type | Purpose |
| --- | --- | --- |
| `--accessible` | — | Screen-reader friendly prompts |
| `-a, --app` | string | Pick an app ID or environment |
| `--config-dir` | string | Alternative system config directory |
| `-e, --experiment` | strings | Enable experiments |
| `-f, --force` | — | Ignore warnings and continue |
| `-h, --help` | — | Help |
| `--no-color` | — | Plain output |
| `--skill` | — | Print the CLI agent skill (listed on the root command) |
| `-s, --skip-update` | — | No update check |
| `-w, --team` | string | Workspace or organization by team name or ID |
| `--token` | string | Access token for a team; `-` reads stdin |
| `-v, --verbose` | — | Debug logging |

| Command group | Page |
| --- | --- |
| `login`, `logout`, `list`, `auth` | [authorization.md](./authorization.md) |
| `create`, `init`, `samples`, `project` | [project.md](./project.md) |
| `run`, `deploy`, `activity`, `platform` | [platform.md](./platform.md) |
| `install`, `uninstall`, `delete`, `app` | [app.md](./app.md) |
| `manifest`, `sync` | [manifest.md](./manifest.md) |
| `trigger` | [trigger.md](./trigger.md) |
| `datastore` | [datastore.md](./datastore.md) |
| `env` | [env.md](./env.md) |
| `external-auth` | [external-auth.md](./external-auth.md) |
| `function` | [function.md](./function.md) |
| `collaborator` | [collaborator.md](./collaborator.md) |
| `sandbox` | [sandbox.md](./sandbox.md) |
| `api` | [api.md](./api.md) |
| `docs` | [docs.md](./docs.md) |
| `blocks` | [blocks.md](./blocks.md) |
| `doctor`, `version`, `upgrade`, `feedback`, `skill` | [maintenance.md](./maintenance.md) |

## Notes

- The flags above are global. Other pages in this folder list only command-specific flags.
- Experiments (`-e`) are unfinished features used at your own risk; many need a development instance. Available now: `auto-update` (only for a CLI set up by the install scripts: background updates once a command finishes in an interactive terminal; `slack upgrade` installs without asking, also non-interactively) and `lipgloss` (styles).
- Help channels: the [issue tracker](https://github.com/slackapi/slack-cli/issues) and `support@slack.com`.

## Related

- [Installation](./install.md)
- [Hooks](./hooks.md)

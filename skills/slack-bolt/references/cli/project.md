---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_create
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_init
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_samples
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_project
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_project_create
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_project_init
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_project_samples
---

# slack project: create, init, samples

Create a new project from a template or add CLI support to an existing one.

## Signature / Usage

```text
slack create [name | agent <name>] [flags]
slack init [flags]
slack samples [name] [flags]
slack project <subcommand> [flags]
slack project create [name | agent <name>] [flags]
slack project init [flags]
slack project samples [name] [flags]
```

```shell
# Create a new AI Agent app
$ slack create agent my-agent-app
$ slack create my-project -t slack-samples/deno-hello-world
$ slack create my-project -t org/monorepo --subdir apps/my-app
$ slack create . -t slack-samples/bolt-js-starter-template
$ slack init --app A0123456789 --team T0123456789 --environment local
$ slack samples --list --language node  # List Bolt for JavaScript samples
```

## Options / Props

| Command | Flag | Purpose |
| --- | --- | --- |
| `create` | `-b, --branch` string | Git branch to check out |
| `create` | `-E, --environment` string | Environment for a saved existing app (`local`, `deployed`) |
| `create` | `--list` | List app templates |
| `create` | `-n, --name` string | App name; overrides the positional name |
| `create` | `--subdir` string | Use a template subdirectory |
| `create` | `-t, --template` string | Template URL |
| `init` | `-E, --environment` string | Environment for a saved existing app (`local`, `deployed`) |
| `samples` | `--language` string | Runtime, such as `deno`, `node`, `python` |
| `samples` | `--list` | Print without interaction |

## Notes

- The `project create`, `project init` and `project samples` forms take the same flags.
- `agent` as the first argument is a shortcut for an AI Agent app; use `--name agent` to merely name an app "agent".
- `init` adds `.slack/` with `.gitignore`, `config.json` and `hooks.json`.
- `init` adds the CLI hooks dependency: `package.json` for Node.js, `requirements.txt` or `pyproject.toml` for Python, not supported for Deno. It installs dependencies for all three.
- With `--app` or `--environment`, `init` also runs `slack app link`.

## Related

- [app](./app.md)
- [Hooks](./hooks.md)

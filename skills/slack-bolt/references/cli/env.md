---
source:
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_env
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_env_init
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_env_list
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_env_set
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_env_unset
  - https://docs.slack.dev/tools/slack-cli/guides/using-environment-variables-with-the-slack-cli
---

# slack env and environment variables

Manage project environment variables and use the ones the CLI injects.

## Signature / Usage

```text
slack env <subcommand> [flags]
slack env init [flags]
slack env list [flags]
slack env set [name] [value] [flags]
slack env unset [name] [flags]
```

```shell
$ slack env init
$ slack env set MAGIC_PASSWORD abracadbra  # Set an environment variable
# Prompt for an environment variable value
$ slack env set SECRET_PASSWORD
$ slack env unset MAGIC_PASSWORD           # Unset an environment variable
```

## Options / Props

| Command | Flag | Purpose |
| --- | --- | --- |
| `env set` | `--value` string | Variable value |
| `env unset` | `--name` string | Variable name |

| Provided variable | Set when | Use |
| --- | --- | --- |
| `SLACK_APP_TOKEN` | After install, with Socket Mode | App-level API auth and Socket Mode |
| `SLACK_BOT_TOKEN` | After install that requested bot scopes | Calls as the bot user |
| `SLACK_USER_TOKEN` | After install that requested user scopes | Calls as the installing user |
| `SLACK_APP_PATH` | `slack run` with a custom start path | Run from a non-root directory |
| `SLACK_CLI_CUSTOM_FILE_PATH` | Same value as `SLACK_APP_PATH` | Run from a non-root directory |

## Notes

- Commands run inside a project, including `run`, load `.env`. `deploy` also gathers it unless the app uses ROSI features.
- `env init` copies `.env.sample` or `.env.example` into `.env` for variables not already present. ROSI apps should use `slack env set`.
- The CLI-provided variables are only set if not already available.
- `set` and `unset` prompt for anything omitted.
- Not from the official page: A value typed on the command line stays in shell history; for secrets give only the name (`slack env set SECRET_PASSWORD`) and answer the prompt.

## Related

- [platform](./platform.md)
- [api token resolution](./api.md)

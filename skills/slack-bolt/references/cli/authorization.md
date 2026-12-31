---
source:
  - https://docs.slack.dev/tools/slack-cli/guides/authorizing-the-slack-cli
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_auth
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_auth_list
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_auth_login
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_auth_logout
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_auth_revoke
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_auth_token
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_list
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_login
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_logout
---

# Authorization and service tokens

Log the CLI in to a workspace or organization, and obtain service tokens for CI/CD.

## Signature / Usage

```text
slack auth <subcommand> [flags]
slack auth list [flags]
slack auth login [flags]
slack auth logout [flags]
slack auth revoke [flags]
slack auth token [flags]
slack login [flags]
slack logout [flags]
slack list [flags]
```

Interactive login: `slack login` prints a `/slackauthticket` slash command. Send it in any channel or DM of the workspace, confirm the permissions modal, then paste the challenge code back into the terminal. Credentials are saved to `~/.slack/credentials.json`.

```shell
# Login to a Slack account without prompts, this returns a ticket
$ slack auth login --no-prompt
# Login with a user token read from standard input
$ slack auth login --token - < token.txt
$ slack auth logout --all  # Log out of all team
```

Service token workflow:

Adapted (not in the official docs): the placeholders are quoted so that the shell does not read `<` and `>` as redirections.

```shell
slack auth token
slack deploy --token "<your-service-token>"
slack auth revoke --token "<your-service-token>"
```

## Options / Props

| Command | Flag | Purpose |
| --- | --- | --- |
| `auth login` / `login`, `auth token` | `--no-prompt` | Ticket and challenge code flow without prompts |
| `auth login` / `login`, `auth token` | `--ticket` string | Auth ticket value |
| `auth login` / `login`, `auth token` | `--challenge` string | Challenge code |
| `auth login` / `login` | `--token` string | Pre-authenticated login with a token; `-` reads stdin |
| `auth logout` / `logout` | `-A, --all` | Log out of every workspace |

## Notes

- `list` and `auth list` show team ID, user ID, last update and authorization level (Workspace or Organization).
- Service tokens are long-lived, non-rotatable user tokens that do not expire. They are printed, not stored in `credentials.json`, and do not conflict with your normal login.
- `auth revoke` ends the token, so any pipeline still using it can no longer authenticate.
- A service token belongs to the developer who requested it. Larger teams are advised to use a dedicated service account in the workspace.
- The source prose mentions `slack login --auth <your-service-token>`, but its code and the command reference use `--token`.
- The reference describes `auth token` with the same text as `auth login`.
- After any command the CLI checks daily for updates; disable with `-s, --skip-update` or any value in `SLACK_SKIP_UPDATE`. `slack upgrade` ignores both.
- Corrected from the official docs: the guide writes `--token <your-service-token>` bare, which a shell parses as redirection; the value is quoted here.
- Not from the official page: Tokens given as arguments or kept in a file such as `token.txt` can leak: keep such files out of version control, delete them after use, and prefer `--token -` for scripted calls.

## Related

- [CI/CD](./ci-cd.md)
- [Enterprise Grid](./enterprise-grid.md)
- [Global flags](./overview.md)

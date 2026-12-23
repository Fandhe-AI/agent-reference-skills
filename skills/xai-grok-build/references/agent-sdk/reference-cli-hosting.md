---
source: https://docs.grok.com/build/agents-window/agent-sdk/reference/cli
---

# Agent SDK CLI: managed hosting and environment

`agent-sdk` managed hosting commands (`deploy`, `deployment`, `secret`), environment variables, and exit codes. Part of the CLI reference; see [CLI](./reference-cli.md) for the other commands.

## Signature / Usage

### Deploy agents

```text
agent-sdk deploy [--dir <path>] [--slug <slug> | --all] [--team <id>]
  [--repo <https-url>] [--ref <git-ref>] [--path <agent-path>]
  [--cursor-events-repo <repo>]... [--no-wait] [--json]
```

### Inspect deployments

```text
agent-sdk deployment list [--team <id>] [--limit <n>] [--page-token <token>]
  [--json [--fields <a,b.c>]]
agent-sdk deployment get <slug> [--team <id>] [--json [--fields <a,b.c>]] [--web]
```

### Change a deployment

```text
agent-sdk deployment <command> <slug> [--team <id>] [--json] [--dry-run]
```

### Replace event repositories

```text
agent-sdk deployment update <slug> (--event-repo <owner/name>... | --no-event-repos)
  [--team <id>] [--dry-run] [--json]
```

### Manage deployment secrets

```text
agent-sdk secret set <slug> NAME [NAME2 ...]
  [--team <id>] [--from-argv] [--json]
agent-sdk secret list <slug> [--team <id>] [--limit <n>] [--page-token <token>] [--json]
agent-sdk secret delete <slug> NAME [--team <id>] [--yes] [--dry-run] [--json]
```

On a TTY, `secret set` prompts for each hidden value. With one name, redirected stdin is the whole value minus one trailing newline, so a PEM key keeps its line breaks:

```bash
agent-sdk secret set my-bot GITHUB_APP_PRIVATE_KEY < ./app.private-key.pem
```

## Options / Props

### Deployment lifecycle commands

| Command | What it does | Undoable? |
| - | - | - |
| `stop` | Stop the deployment. `--cancel-runs` also cancels active runs and reminder wakes. | Yes |
| `start` | Resume a stopped deployment. A kill lock stays. | Yes |
| `kill` | Lock deploys, stop the deployment, and cancel its runs and reminder wakes. To recover, run `unlock` and then `start`. | No |
| `unlock` | Remove the kill lock so deploys, upgrades, and rollbacks work again. Traffic stays stopped. | Yes |
| `cancel-runs` | Cancel active runs and reminder wakes. | No |
| `update` | Replace the event repositories. | Yes |
| `upgrade` | Move to a ready release, the newest unless you pass `--release`. | Yes |
| `rollback` | Move to an earlier ready release, the previous one unless you pass `--release`. | Yes |
| `delete` | Remove the deployment and free its slug. | No |
| `rotate-token` | Replace the alias token. The old one stops working at once. | No |

### Environment variables

The CLI tries `--api-key`, `CURSOR_API_KEY`, `CURSOR_API_KEY_FILE`, `CURSOR_SERVICE_ACCOUNT_KEY`, then the stored `agent-sdk login` credential, in that order.

| Variable | Contract |
| - | - |
| `CURSOR_API_KEY` | Grok Build credential. |
| `CURSOR_API_KEY_FILE` | Path to a Grok Build credential file. |
| `CURSOR_SERVICE_ACCOUNT_KEY` | Team service-account credential. |
| `CURSOR_API_BASE_URL` | Backend for login, account, deployment, and event commands. |
| `CURSOR_BACKEND_URL` | Backend for agent turns. Set it with `CURSOR_API_BASE_URL` for a non-default backend. |
| `AGENT_SERVE_CONFIG_DIR` | CLI config directory for stored credentials and update state. |
| `AGENT_SERVE_NO_UPDATE_CHECK`, `NO_UPDATE_NOTIFIER`, `CI` | Turn off update checks when set to a value other than `0`. |
| `GITHUB_WEBHOOK_SECRET` | Default secret for GitHub forwarding and replay. |
| `GITHUB_APP_ID`, `GITHUB_APP_PRIVATE_KEY`, `GITHUB_APP_INSTALLATION_ID` | GitHub App credentials for outbound API calls. |
| `GITHUB_TOKEN`, `GH_TOKEN` | Tokens for outbound GitHub calls. |
| `GITLAB_TOKEN`, `GITLAB_WEBHOOK_SECRET` | GitLab API token and default webhook token. |
| `GITLAB_API_BASE_URL` | GitLab REST base URL for self-managed hosts. |
| `BITBUCKET_TOKEN`, `BITBUCKET_WEBHOOK_SECRET` | Bitbucket API token and default signing secret. |
| `BITBUCKET_API_BASE_URL` | Bitbucket Data Center REST base URL. |
| `SLACK_BOT_TOKEN`, `SLACK_APP_TOKEN` | Slack tokens for one agent. Multi-agent servers use `<PREFIX>_SLACK_BOT_TOKEN` and `<PREFIX>_SLACK_APP_TOKEN`. |

### Exit status

Every command uses these exit codes, and `agent-sdk help --json` lists them as `exitCodes`.

| Code | Meaning |
| - | - |
| `0` | `ok` |
| `1` | `failed`, `aborted`, `invalid_argument`, `rate_limited`, or `unavailable` |
| `2` | `usage`, for a bad command, flag, or argument |
| `3` | `pending`, while the work still runs |
| `4` | `not_found` |
| `5` | `unauthenticated` or `permission_denied` |
| `6` | `conflict` or `failed_precondition` |

## Notes

- `--cursor-events-repo` sets the repositories whose Grok Build events the deployment receives. Write `owner/name` for GitHub, `gitlab.com/<group>/<project>` for GitLab, or `bitbucket.org/<workspace>/<repo>` for Bitbucket. A GitLab path can include subgroups. Repeat the flag once per repository. Each deploy replaces the whole list. Without the flag, the deployment watches its GitHub source repository.
- The repositories you pass replace the deployment's whole event repository list, and `--no-event-repos` clears it.
- `secret delete`, `image delete`, `slack destroy`, and the `deployment` commands marked No in the [lifecycle table](#deployment-lifecycle-commands) can't be undone. On a terminal they ask you to type the slug or name, and a mismatch exits `1`. Without a terminal, they exit `2` unless you pass `--yes`.
- Every command here that changes a deployment takes `--dry-run`, which runs the reads, stops at the first change, prints that request with secrets redacted, and exits `0`.
- `secret delete`, `image delete`, `slack destroy`, and the `deployment` commands marked No in the lifecycle table above can't be undone. On a terminal they ask you to type the slug or name, and a mismatch exits `1`. Without a terminal, they exit `2` unless you pass `--yes`.
- Deploying needs a team with agent hosting turned on, and a team service-account key with agent access can deploy. The CLI infers `--repo`, `--ref`, and `--path` from the current checkout, and the repository must use HTTPS.
- `deploy` deploys one agent. On a folder of several agents, pass `--slug` to pick one. `--all`, or picking several agents, prints one `agent-sdk deploy --dir` command per agent and exits `1`.
- `--cursor-events-repo` sets the repositories whose Grok Build events the deployment receives. Write `owner/name` for GitHub, `gitlab.com/<group>/<project>` for GitLab, or `bitbucket.org/<workspace>/<repo>` for Bitbucket. A GitLab path can include subgroups. Repeat the flag once per repository. Each deploy replaces the whole list. Without the flag, the deployment watches its GitHub source repository.
- `deploy` waits until the deployment runs and exits nonzero if it fails, unless you pass `--no-wait`. The first deploy of a slug can print an alias token once. Slugs use lowercase letters, digits, `_`, and `-`, start with a letter or digit, and have at most 64 characters. See [Deployment](./deployment.md) for egress hosts and the alias token.
- `deployment list` shows each deployment's slug, status, and update time, and `deployment get` adds the release, watched repositories, routes, secret names, and latest error. `--web` opens the deployment in Deployed Agents (https://grok.com/dashboard/cloud-agents/deployed-agents), and an early-alpha deployment shows the steps to migrate it.
- `deployment update`: the repositories you pass replace the deployment's whole event repository list, and `--no-event-repos` clears it.
- With several secret names, give one line per name. `set` rejects `NAME=VALUE` arguments unless you pass `--from-argv`, because shell history keeps them. Names use `UPPER_SNAKE_CASE`, and the `CURSOR_` prefix is reserved. `secret list` returns names, never values.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/reference/cli (retrieved 2026-12-07; event repository and confirmation notes added 2026-12-23)

## Related

- [CLI](./reference-cli.md)
- [CLI: channel helpers](./reference-cli-channels.md)
- [Deployment](./deployment.md)
- [Access](./reference-access.md)

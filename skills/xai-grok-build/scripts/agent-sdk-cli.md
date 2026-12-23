---
source: https://docs.grok.com/build/agents-window/agent-sdk/reference/cli
---

# Agent SDK CLI

Scaffold, run locally, evaluate, and deploy agents with the `agent-sdk` CLI (Node 22.13 or newer).

## Signature / Usage

Install and sign in first (see install-update.md and auth-login.md in this directory). Run `agent-sdk <command> --help` to see every flag for a command.

### Create and run a project

```bash
agent-sdk init ./pr-reviewer
cd pr-reviewer
agent-sdk dev
```

In a second terminal, confirm the agent replies:

```bash
agent-sdk run --dir . --message "Introduce yourself in one sentence."
```

```text
agent-sdk dev ./agent-sdk-pr-reviewer --port 3000
```

### Inspect and validate a project

```text
agent-sdk info [--dir <path>] [--view info|manifest] [--json [--fields <a,b.c>]]
```

```text
agent-sdk validate [--dir <path>]
```

### Help and docs

```text
agent-sdk help --all
```

```text
agent-sdk docs [--port <n>] [--host 127.0.0.1] [--print]
```

### Run evals

```text
agent-sdk eval [--dir <path>] [evalId...]
  [--list] [--tag <tag>]... [--json] [--verbose]
  [--timeout-ms <n>] [--strict] [--max-concurrency <n>]
  [--junit <path>] [--artifacts <dir> | --no-artifacts]
  [--skip-report] [--no-stream]
  [--url <baseUrl>] [--no-wait] [--slug <slug>]
```

```text
agent-sdk eval list --url <baseUrl> [--limit <n>] [--page-token <token>]
agent-sdk eval get <evalId> --url <baseUrl>
agent-sdk eval cancel <evalId> --url <baseUrl>
```

### Inspect hosted sessions

```bash
agent-sdk session list --prod
agent-sdk session get <sessionId> --prod --slug <slug> --view events
```

```text
agent-sdk session create --message <text> [--session <ses_...>]
  [--slug <slug>] [--team <id>] [--wait [--timeout-ms <n>]]
  [--read-only] [--as-of <instant>] [--component <key>] [--dry-run] [--json]
```

### Deploy an agent

Every command that changes a deployment takes `--dry-run`, which runs the reads, stops at the first change, prints that request with secrets redacted, and exits `0`. Deploying needs a team with agent hosting turned on.

```text
agent-sdk deploy [--dir <path>] [--slug <slug> | --all] [--team <id>]
  [--repo <https-url>] [--ref <git-ref>] [--path <agent-path>]
  [--cursor-events-repo <repo>]... [--no-wait] [--json]
```

Each deploy replaces the whole event repository list, so repeat every `--cursor-events-repo` on each deploy. Without the flag, the deployment watches only its source repository.

```text
agent-sdk deployment list [--team <id>] [--limit <n>] [--page-token <token>]
  [--json [--fields <a,b.c>]]
agent-sdk deployment get <slug> [--team <id>] [--json [--fields <a,b.c>]] [--web]
```

### Change or remove a deployment

> **Warning**: `kill`, `cancel-runs`, `delete`, and `rotate-token` can't be undone. `delete` removes the deployment and frees its slug; `rotate-token` replaces the alias token and the old one stops working at once. On a terminal these ask you to type the slug; without a terminal they exit `2` unless you pass `--yes`.

```text
agent-sdk deployment <command> <slug> [--team <id>] [--json] [--dry-run]
```

`<command>` is one of `stop`, `start`, `kill`, `unlock`, `cancel-runs`, `update`, `upgrade`, `rollback`, `delete`, `rotate-token`.

### Manage deployment secrets

```text
agent-sdk secret set <slug> NAME [NAME2 ...]
  [--team <id>] [--from-argv] [--json]
agent-sdk secret list <slug> [--team <id>] [--limit <n>] [--page-token <token>] [--json]
```

With one name, redirected stdin is the whole value minus one trailing newline, so a PEM key keeps its line breaks:

```bash
agent-sdk secret set my-bot GITHUB_APP_PRIVATE_KEY < ./app.private-key.pem
```

> **Warning**: `secret set` rejects `NAME=VALUE` arguments unless you pass `--from-argv`, because shell history keeps them. `secret delete` can't be undone.

```text
agent-sdk secret delete <slug> NAME [--team <id>] [--yes] [--dry-run] [--json]
```

### Connect an MCP client

```text
agent-sdk mcp serve --url <baseUrl> [--bearer-token <token>]

agent-sdk mcp install --url <baseUrl> [--bearer-token <token>]
  [--name <server-name>] [--dry-run] [--json]
```

An entry made with `--bearer-token` contains that token, so treat every printed or written copy as a credential.

### Test webhooks and install bundled skills

```text
agent-sdk skills install [--dry-run] [--json]
agent-sdk skills list [--json [--fields <a,b.c>]] [--limit <n>] [--page-token <token>]
```

```text
agent-sdk github doctor [--install] [--json]
```

## Notes

- Source: https://docs.grok.com/build/agents-window/agent-sdk/reference/cli (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/agents-window/agent-sdk/quickstart (retrieved 2026-12-07)
- Exit codes: `0` ok; `1` failed, aborted, invalid_argument, rate_limited, or unavailable; `2` usage; `3` pending; `4` not_found; `5` unauthenticated or permission_denied; `6` conflict or failed_precondition.
- `agent-sdk run` writes an NDJSON trace unless you pass `--no-trace`. `--url` and `--prod` are mutually exclusive; `chat`, `run`, `tool call`, `eval`, `mcp serve`, and `mcp install` exit with a usage error under `--prod`.
- Older names such as `agent-sdk deployments` or `agent-sdk secrets set` still run; the `bdk` command remains available.
- Not listed here: Slack, Microsoft Teams, GitLab, Bitbucket, PagerDuty, and full GitHub webhook helper syntax, `chat`, `logs`, `tool call`, `migrate`; see the CLI reference pages.
- The Agent SDK here (`@grok/agent-sdk`, `agent-sdk` CLI) is Grok Build's own; it is separate from the Claude Agent SDK and OpenAI Agents SDK (see the anthropic-agent-sdk and openai-agents skills).

## Related

- [Agent SDK CLI reference](../references/agent-sdk/reference-cli.md)
- [Agent SDK CLI hosting commands](../references/agent-sdk/reference-cli-hosting.md)
- [Agent SDK CLI channel commands](../references/agent-sdk/reference-cli-channels.md)
- [Agent SDK deployment](../references/agent-sdk/deployment.md)

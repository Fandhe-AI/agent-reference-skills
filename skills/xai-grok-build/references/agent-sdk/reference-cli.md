---
source: https://docs.grok.com/build/agents-window/agent-sdk/reference/cli
---

# Agent SDK CLI

The `agent-sdk` CLI: development, session, eval, project, credential, and version commands. Managed hosting is in [CLI: managed hosting](./reference-cli-hosting.md); MCP, Slack, Teams, and webhook helpers are in [CLI: channel helpers](./reference-cli-channels.md).

## Signature / Usage

The CLI needs Node 22.13 or newer. Run `agent-sdk <command> --help` to see every flag for that command.

```text
agent-sdk <command>
```

`agent-sdk help --all` prints every command, and `agent-sdk help <command> --json` prints one command's flags as JSON.

### Serve agents

`serve` mounts every project discovered under `--dir`:

```text
agent-sdk serve [--dir <path>] [--port <n>] [--host <host>]
  [--mode multi|single] [--dev] [--api-key <key>]
  [--state-root <path>]
  [--bearer-token <secret> | --allow-anonymous]
  [--allow-anonymous-cursor-github]
  [--allow-anonymous-cursor-account-mcp]
  [--public-url <url>]
  [--peers-url <url>]
  [--no-schedules] [--no-playground] [--no-docs]
  [--cursor-events --repo <owner/name>]...
```

### Develop locally

`dev` is `serve --dev` with an optional project path:

```text
agent-sdk dev
agent-sdk dev ./agent-sdk-pr-reviewer --port 3000
```

### Serve the docs

```text
agent-sdk docs [--port <n>] [--host 127.0.0.1] [--print]
```

### Chat with an agent

```text
agent-sdk chat [--url <baseUrl>] [--message <text>]
  [--session <id> | --resume] [--continuation-token <token>]
  [--slug <slug>] [--json] [--text] [--no-color]
```

### Run turns

```text
agent-sdk run [--dir <path>] [--message <text>]...
  [--messages-file <path>] [--url <baseUrl>]
  [--session <id>] [--continuation-token <token>]
  [--trace <file> | --no-trace] [--json]
  [--timeout-ms <n>] [--no-stream] [--slug <slug>] [--dry-run]
```

### Call a tool

```text
agent-sdk tool call <tool> [--input <json>]
  [--dir <path> | --url <baseUrl>]
  [--session <id>] [--slug <slug>] [--json]
```

### List sessions

```text
agent-sdk session list [--url <baseUrl> | --prod] [--since <duration|instant>]
  [--view sessions|cost] [--slug <slug>] [--team <id>]
  [--bearer-token <token>] [--limit <n>] [--page-token <token>] [--json]
```

### Inspect a session

```text
agent-sdk session get <sessionId> [--url <baseUrl> | --prod]
  [--slug <slug>] [--team <id>]
  [--view trajectory|events|cost] [--json [--fields <a,b.c>]]
  [--trace <file.ndjson>] [--web [--print]]

agent-sdk session get --file <file.ndjson> [--json]
```

For a hosted deployment:

```bash
agent-sdk session list --prod
agent-sdk session get <sessionId> --prod --slug <slug> --view events
```

### Start a hosted session

```text
agent-sdk session create --message <text> [--session <ses_...>]
  [--slug <slug>] [--team <id>] [--wait [--timeout-ms <n>]]
  [--read-only] [--as-of <instant>] [--component <key>] [--dry-run] [--json]
```

### Follow logs

```text
agent-sdk logs [sessionId] [--url <baseUrl> | --prod]
  [--session <sessionId>] [--slug <slug>] [--team <id>] [--once] [--json]
```

### Run evals

`eval` discovers `evals/**/*.eval.{ts,js}` and runs the selected cases:

```text
agent-sdk eval [--dir <path>] [evalId...]
  [--list] [--tag <tag>]... [--json] [--verbose]
  [--timeout-ms <n>] [--strict] [--max-concurrency <n>]
  [--junit <path>] [--artifacts <dir> | --no-artifacts]
  [--skip-report] [--no-stream]
  [--url <baseUrl>] [--no-wait] [--slug <slug>]
```

These commands require `--url`:

```text
agent-sdk eval list --url <baseUrl> [--limit <n>] [--page-token <token>]
agent-sdk eval get <evalId> --url <baseUrl>
agent-sdk eval cancel <evalId> --url <baseUrl>
```

### Scaffold a project

```text
agent-sdk init [directory] [--template <name>] [--var id=value]... [--json] [--dry-run]
agent-sdk init [directory] --from automation:<url-or-uuid> [--dry-run] [--json]
```

### Migrate an early-alpha project

```text
agent-sdk migrate [--dir <path>] [--repo <https-url>] [--ref <git-ref>]
  [--path <agent-path>] [--no-wait] [--json] [--api-key <key>]
```

### Install and list coding-agent skills

```text
agent-sdk skills install [--dry-run] [--json]
agent-sdk skills list [--json [--fields <a,b.c>]] [--limit <n>] [--page-token <token>]
```

### Inspect a project

```text
agent-sdk info [--dir <path>] [--view info|manifest] [--json [--fields <a,b.c>]]
```

### Validate a project

```text
agent-sdk validate [--dir <path>]
```

### Manage credentials

```text
agent-sdk login [--api-key <key>] [--key-name <name>]
agent-sdk whoami [--json]
agent-sdk logout
```

### Print the version and update the CLI

```text
agent-sdk version [--json]
agent-sdk --version
```

```text
agent-sdk update
```

## Options / Props

### Development commands

| Command | Contract |
| - | - |
| `help`, `--help`, `-h` | Print the command index, or one command's help |
| `serve` | Serve one or more agents over HTTP |
| `dev` | Serve agents with local-development behavior |
| `docs` | Serve the bundled documentation |
| `init` | Scaffold a project, or convert an Automation |
| `migrate` | Open a pull request that migrates an early-alpha project |
| `skills list`, `skills install` | List or refresh the bundled coding-agent skills |
| `info` | Print a project's discovered parts or deployment manifest |
| `validate` | Check project diagnostics and set the exit status |
| `version` | Print the installed package version |
| `update` | Upgrade the installed CLI |
| `login`, `logout`, `whoami` | Store, remove, or show the Grok Build credential |

### Session and eval commands

| Command | Contract |
| - | - |
| `chat` | Talk to a running agent, or reattach a session |
| `run` | Run turns on a local or running agent |
| `tool call` | Call a server tool without a model turn |
| `logs` | Follow or dump agent logs |
| `session list` | List sessions, or their costs |
| `session get` | Inspect a session or a saved trace |
| `session create` | Start or continue a hosted session |
| `eval` | Run evals, or list, get, and cancel remote eval batches |

### Targets

| Target | Selection | Commands |
| - | - | - |
| Ephemeral local server | Omit `--url` and `--prod` | `run`, `tool call`, `eval` |
| Running server | Pass `--url <baseUrl>` | `chat`, `run`, `tool call`, `eval`, `logs`, `session list`, `session get`, `mcp serve` |
| Default local server | Omit `--url` and `--prod` to use `http://127.0.0.1:3000` | `chat`, `logs`, `session list`, `session get` |
| Hosted deployment | Pass `--prod` | `session list`, `session get`, `logs`. `session create` is always hosted. |

## Notes

- The command catalog also lists managed hosting commands (`deploy`, `deployment ...`, `secret`) and connection and channel commands (`mcp`, `slack`, `teams`, `github`, `gitlab`, `bitbucket`, `pagerduty`); they are on the sibling CLI pages linked above.
- Commands are named `agent-sdk <resource> <verb>`, such as `agent-sdk deployment list`, apart from workflow verbs such as `init`, `dev`, and `deploy`. Older names, such as `agent-sdk deployments` or `agent-sdk secrets set`, still run and print the new form on stderr. The `bdk` command remains available.
- A hosted deployment supports only the commands in its row. `chat`, `run`, `tool call`, `eval`, `mcp serve`, and `mcp install` exit with a usage error when you pass `--prod`. To test a hosted agent, start a turn with `session create` and inspect it with `session get`.
- `--url` and `--prod` are mutually exclusive. An explicit `--url` must include the slug for a multi-agent server, such as `http://127.0.0.1:3000/pr-approver`. Otherwise `--slug` picks the agent, and under `--prod` it defaults to the `--dir` basename. `--json` prints one JSON document on stdout, including errors. Without it, output is text, even when piped.
- `serve` listens on `127.0.0.1:3000`, or the next free port when that one is taken. `--mode multi`, the default, mounts each project at `/<slug>/v1/*`, and `--mode single` mounts one project at `/v1/*`. `--dev` turns off schedule and reminder firing and admits unsigned loopback GitHub deliveries. `--bearer-token` requires a token on routes that don't declare their own authentication. `--allow-anonymous` admits every caller as one principal, so use it only behind a trusted network boundary. The slugs `v1`, `channels`, `playground`, and `docs` are reserved.
- `dev` accepts every `serve` option. Don't combine the path with a different `--dir`. When an agent has a Microsoft Teams channel, `dev` also opens a cloudflared quick tunnel and prints that channel's messaging endpoint. Pass `--tunnel devtunnel` for an endpoint that stays the same across restarts, and `--tunnel-id <id>` to pick the dev tunnel.
- `docs` serves the bundled documentation on a loopback port until you press Ctrl-C. `--print` prints the URL without opening a browser.
- On a TTY, `chat` opens a REPL and sends any `--message` first. Without a TTY, it sends `--message` as one turn, or reads newline-delimited messages until EOF. `--session <id>` reattaches a stored session, and `--resume` picks the most recent one.
- Repeat `--message` for a multi-turn run. `run` prints the compact trajectory, writes an NDJSON trace unless you pass `--no-trace`, and exits `1` when the trajectory fails. It has no default timeout.
- `tool call`: `--input` takes JSON and defaults to `{}`. `--session` runs the tool in that session's workspace and records the call. The command exits `1` unless the response has `ok: true`. See [Tools](./reference-tools.md) for error codes.
- `session list`: `--limit` sets the page size, 20 by default and at most 100. With `--prod`, it lists the most recently active hosted sessions, and `--since` reads back to a cutoff such as `24h` or an ISO-8601 instant. `--view cost` works only against a running server.
- `session get` prints a compact trajectory, or raw events (see [Sessions](./reference-sessions.md)) with `--view events`. `--view cost` and `--trace` work only locally. `--file` reads a saved trace and exits `1` when that trajectory failed, and `--web` opens the session in the playground.
- `session create` sends one `--message` to the hosted deployment. Without `--wait`, it exits `0` once the deployment accepts the turn, before a new session has an ID. `--wait` polls until the session starts. It exits `3` when `--timeout-ms` passes first and `1` when the delivery is skipped or fails. `--session` continues a session that `session create` started. `--read-only` stubs write tools, and `--as-of` freezes the session's clock at an ISO-8601 instant. See "Verify a hosted turn" in [Deployment](./deployment.md).
- `logs` follows output until Ctrl-C, and `--once` prints the current buffer and exits. With `--prod`, it follows the hosted deployment's recent sessions and prints a `==> <sessionId> (<channel>) <==` header when the output switches sessions. A session ID follows one hosted session and requires `--prod`.
- `eval`: select an exact case such as `weather/nyc`, a file prefix such as `weather`, several IDs, or none for every case. Put an ID that is also a subcommand word after `--`, as in `agent-sdk eval -- list`. The project needs an eval configuration (see [Evals reference](./reference-evals.md)). `--strict` fails a scored case below its soft threshold. The command exits `1` for failed cases and `2` for invalid options or no matching cases. A running server prints an Eval ID when it accepts the batch, and `--no-wait` returns at that point. `eval get` exits `3` while the batch runs and `1` when it failed or was cancelled.
- `init`: without a directory, it prints the setup guide. With one, it adds missing scaffold files, installs dependencies, and tries to put `agent-sdk` on `PATH`. On a TTY, it also asks the template's questions and starts login when needed. `--template` takes `agentic-owners`, `agents-md`, `code-wiki`, `demo`, `security-help`, `security-reviewer`, `thermo-quality-review`, `thermo-review`, `triage-jira`, or `triage-linear`. `triage` selects `triage-linear`. `--var id=value` answers a template question without a prompt. `--dry-run` lists the files without writing them.
- `init --from automation:` takes a Grok Build Automation dashboard URL or UUID and writes to `./<automation-name>` unless you name a directory. Generated files don't overwrite existing paths, but the `npm install` that follows can run lifecycle scripts from an existing `package.json`. See Convert a Grok Build Automation ([guide-convert-automation.md](./guide-convert-automation.md)).
- `migrate` applies only to projects that deployed with `architecture: "v1"` during the early alpha. It starts a Grok Build cloud agent on a pushed Git ref with the bundled `agent-sdk-migrate-v2` skill, and the agent opens a pull request with the source changes. The command never deploys or changes secrets. With nothing to change, it prints `Nothing to migrate.` and exits `0`, and it exits `1` if the run ends without a pull request. `deploy` refuses a project that sets `architecture: "v1"` and points to `migrate`. See Migrate an early-alpha project ([guide-migrate.md](./guide-migrate.md)).
- `skills install` copies the bundled coding-agent skills, replaces the installed copies and removes stale ones, and `skills list` prints each skill's bundled and installed versions. The `agent-sdk-cli` skill teaches agents to run `agent-sdk` safely. These are skills of this SDK's coding-agent integration, distinct from Claude Code, Codex, and OpenCode skills.
- `info`: text output lists what discovery found, such as tools, channels, and diagnostics. `--view manifest` summarizes one project's deployment metadata without a network request.
- `validate` prints every discovered project's diagnostics and exits `1` when any diagnostic has error severity. It fails when an SCM webhook secret or GitHub credential is a literal or a getter, and the error message shows the `{ secretName }` form to use. A project that still sets `architecture: "v1"` gets the same finding as a warning.
- `login` stores a supplied API key, or opens browser sign-in and stores the key it creates. `whoami` shows the active credential and its source. `logout` removes the stored credential but doesn't revoke the key, so revoke it in the Grok Dashboard.
- `update` upgrades a recognized global or project install to npm's `latest` tag, or prints a manual upgrade command. Published installs check for updates daily unless an update-check variable is set (see [CLI: managed hosting](./reference-cli-hosting.md)).
- Source: https://docs.grok.com/build/agents-window/agent-sdk/reference/cli (retrieved 2026-12-07)

## Related

- [CLI: managed hosting](./reference-cli-hosting.md)
- [CLI: channel helpers](./reference-cli-channels.md)
- [Project layout](./reference-project-layout.md)
- [Sessions](./reference-sessions.md)
- [Deployment](./deployment.md)

---
source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/my-machines
---

# My machines

My Machines is the personal Self-Hosted Machines configuration: a specific user runs Cloud Agent tool calls on a machine they already use (laptop, devbox, remote VM). The agent loop runs in Grok Build's cloud; terminal commands, file edits, browser actions, and other tool calls execute on your machine. No inbound ports or firewall changes are required.

## Signature / Usage

Install the CLI.

Adapted (not in the official docs): the official one-liners pipe remote scripts into a shell; split into download, inspect, run.

```bash
# macOS, Linux, and WSL
curl -fsS -o cursor-install.sh https://cursor.com/install
less cursor-install.sh
bash cursor-install.sh
```

Adapted (not in the official docs): the official PowerShell one-liner pipes a remote script into `iex`; split into download, inspect, run.

```powershell
# Windows PowerShell
irm 'https://cursor.com/install?win32=true' -OutFile cursor-install.ps1
Get-Content cursor-install.ps1
./cursor-install.ps1
```

Confirm the CLI, sign in, and start the worker:

```bash
cursor-agent --version
```

```bash
cursor-agent login
```

```bash
cursor-agent worker start
```

Then at cursor.com/agents select the machine under **My Machines** in the menu that sets where the agent runs, and send a task.

Common options:

```bash
cursor-agent worker start --name "my-devbox"
```

```bash
cursor-agent worker start --worker-dir /path/to/repo
```

```bash
cursor-agent worker \
  --worker-dir "$HOME/repos/app" \
  --worker-dir "$HOME/repos/infra" \
  start
```

```bash
cursor-agent worker start --api-key "your-user-api-key"
```

```bash
cursor-agent worker start --auth-token "your-user-scoped-token"
```

```bash
cursor-agent worker start --auth-token-file /var/run/cursor/token
```

```bash
cursor-agent worker --identity-socket start
```

```bash
cursor-agent worker --computer-use --name "my-mac" start
```

```bash
cursor-agent worker --connect-workspace start
```

Connectivity check, run on the worker:

```bash
for h in api2.cursor.sh api2direct.cursor.sh api3.cursor.sh downloads.cursor.com cloud-agent-artifacts.s3.us-east-1.amazonaws.com agent-stores.s3.us-east-1.amazonaws.com; do printf '%-50s ' "$h"; curl -s -o /dev/null -m 10 -w '%{http_code}\n' "https://$h/" || echo BLOCKED; done
```

Preflight debug report:

```bash
cursor-agent worker debug
```

## Options / Props

Failure modes:

| If you block... | Effect |
|---|---|
| `api2.cursor.sh` or `api2direct.cursor.sh` | The worker can't start or continue an agent session. |
| `downloads.cursor.com` | CLI updates and the first-time Cursor Computer Use install on macOS fail. A worker that already has both installed keeps running. |
| `agent-stores.s3.us-east-1.amazonaws.com` and `cloud-agent-artifacts.s3.us-east-1.amazonaws.com` | Artifact and screenshot uploads fail without an error, even though the worker's API calls succeed. PR embeds, dashboard previews, and notification attachments that depend on artifacts are missing. The agent session and other tool calls keep working. |
| `cursor.blob.core.windows.net` | On workers started with `--connect-workspace`, the live workspace can't start. The agent keeps running. |
| An outbound host a specific tool or integration needs | Only that tool or integration fails. The agent continues. |

MCP transports:

| Transport | Runs on | Use case |
|---|---|---|
| Command (stdio) | Your machine | The MCP process starts on your machine and can reach private networks, internal APIs, and local services. |
| HTTP / SSE (url) | Grok Build backend | Grok Build handles OAuth, session caching, and auth for HTTP-based MCP servers. |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/my-machines (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)
- Managed Cloud Agents are the recommended path for most teams. My Machines is for a devbox that already has your repo and tools, one user's machine for a specific repo, reusing machine-local state, or trying the worker model before a pool.
- A My Machines worker is long-lived: it stays connected until you stop it. My Machines workers require a personal credential (browser login, a personal user API key from https://grok.com/dashboard/api-keys, or a user-scoped token). Service account API keys only start pool workers (`--pool`); team Admin API keys and organization API keys can't start workers. Mint a user-scoped token with `POST /v1/sub-tokens`; `--auth-token-file` suits Kubernetes because secret volumes update while the pod runs.
- Each `--worker-dir` path must exist; for each root with a Git remote the worker registers routing metadata. An agent started with `POST /v1/agents` (`env.type: "machine"`) gets one repo in `repos`; use an any-repo pool for several repos. A Cloud Agent environment only sets which repositories a run uses; the machine keeps its own tools, credentials, and network.
- `--identity-socket` lets claimed agents mint OIDC tokens (see [identity-oidc.md](./identity-oidc.md)). `--computer-use` installs **Cursor Computer Use** on macOS on first start (grant **Accessibility** and **Screen Recording**); on Linux install the desktop packages first (see [self-hosted-computer-use.md](./self-hosted-computer-use.md)). `--connect-workspace` (Linux, Grok Build 3.25 or later, runs as your OS user).
- Triggering from chat surfaces: use `worker=` or `machine=` after starting the machine with `--name`. Slack: `@Build worker=my-devbox fix the flaky test` or `@Build machine=my-devbox fix the flaky test`. GitHub: `@cursoragent worker=my-devbox fix the flaky test` or `@cursoragent machine=my-devbox fix the flaky test` (trusted repo commenter; the machine must belong to the Grok Build user linked to your GitHub account). Linear: mention `@Build` in a comment; `worker=` / `machine=` in the issue body, or a parent label `worker` / `machine` with a child label such as `my-devbox`, is honored only for that trigger (assigning or delegating the issue ignores them).
- A `worker=<name>` request runs only when the machine belongs to the triggering Grok Build user, the `--name` matches, and the machine's registered repo matches the trigger's target repo (Slack: `repo=` in the message, then channel, user, team default; Linear: repo resolved from the issue or project; GitHub: the repo of the issue, PR, or review comment). Registered repos come from the git remotes of worker directories. A mismatch is rejected with: `worker=<name>` is registered on your machine but for a different repository. Start the worker in a checkout of the target repo first. With no matching machine the request fails instead of falling back. `self_hosted`, `pool=`, and `repo=` on their own don't target My Machines.
- Hooks: command-based hooks from `.cursor/hooks.json` in the workspace you start the worker from, and from `~/.cursor/hooks.json` on your machine; on Enterprise also team and enterprise-managed hooks. These are Grok Build hooks, not Claude Code hooks (skill `anthropic-claude-code-extend`).
- Artifacts are on by default and uploaded by the worker to managed storage over HTTPS. To disable, block `agent-stores.s3.us-east-1.amazonaws.com` and `cloud-agent-artifacts.s3.us-east-1.amazonaws.com`. `*.s3.us-east-1.amazonaws.com` covers both but opens every bucket in the region; prefer exact hosts. Any HTTP status from the connectivity check means reachable (the S3 buckets return `403`); `000` or `BLOCKED` means blocked.
- Required outbound hosts: `api2.cursor.sh`, `api2direct.cursor.sh`, `api3.cursor.sh`, `downloads.cursor.com`, `agent-stores.s3.us-east-1.amazonaws.com`, `cloud-agent-artifacts.s3.us-east-1.amazonaws.com`, and `cursor.blob.core.windows.net` (only for `--connect-workspace`). No inbound ports; set `HTTPS_PROXY` or `https_proxy` for a proxy.
- MCP: stdio servers run on your machine; HTTP / SSE servers are handled by Grok Build's backend. Command servers bundled in local plugins in `~/.cursor/plugins/local/` run on your machine, and URL servers in those plugins don't load; the worker also starts command and loopback URL servers from `~/.cursor/mcp.json`. Browser **Authenticate** works only for HTTP servers; give command servers credentials via the server's `env` config. These MCP settings are Grok Build's, separate from Claude Code, Codex, and OpenCode MCP (skills `anthropic-claude-code-extend`, `openai-codex`, `opencode-usage`).
- Troubleshooting: `cursor-agent worker debug` checks authentication, privacy routing, repo labels, and whether Grok Build can see matching workers; `cursor-agent worker start --debug` prints the same diagnostics before starting. If the machine doesn't appear in the picker: confirm the worker is running, the app and CLI use the same account, the worker directory has the expected Git remote, and outbound access works.
- Adapted from the official docs: the piped one-line installers (`curl ... | bash` / `curl ... | sh` / `irm ... | iex`) are split into download, inspect, run so the script can be reviewed before it executes.
- Security note: `--api-key` / `--auth-token` on the command line is visible in process listings and shell history; prefer the `CURSOR_API_KEY` environment variable or a secret store, and use a placeholder-only value in examples.

## Related

- [self-hosted.md](./self-hosted.md)
- [self-hosted-pool.md](./self-hosted-pool.md)
- [self-hosted-worker-reference.md](./self-hosted-worker-reference.md)
- [self-hosted-computer-use.md](./self-hosted-computer-use.md)

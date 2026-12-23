---
source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool
---

# Pools

A pool is a named routing target that connects requests with Self-Hosted Machines workers. Requests wait in the pool until an available worker claims them. For Enterprise teams that want Cloud Agents to run inside company-managed infrastructure. Pools do not move the agent loop out of Grok Build's cloud.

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

```bash
cursor-agent --version
```

Authenticate with a service account API key:

```bash
export CURSOR_API_KEY="your-service-account-api-key"
```

Adapted (not in the official docs): `--pool` is added, because a service account key only starts pool workers; without `--pool` the command starts a personal (My Machines) worker.

```bash
cursor-agent worker --pool --api-key "your-service-account-api-key" start
```

Start a pool worker from the workspace it should serve:

```bash
cd /path/to/repo
cursor-agent worker --pool start
```

```bash
cursor-agent worker --pool my-pool --idle-release-timeout 600 start
```

```bash
cursor-agent worker --pool my-pool --computer-use start
```

On an x64 Windows machine, start it from PowerShell in a signed-in desktop session, on a physical machine or VM, not in a container:

```powershell
cursor-agent.cmd worker --pool my-pool --computer-use start
```

```bash
cursor-agent worker --pool my-pool --connect-workspace start
```

Multiple repo roots:

```bash
export WORKER_ROOT="$HOME/cursor-repos/my-org"
mkdir -p "$WORKER_ROOT"

git clone git@github.com:my-org/app.git "$WORKER_ROOT/app"
git clone git@github.com:my-org/infra.git "$WORKER_ROOT/infra"

export CURSOR_API_KEY="<key>"
```

```bash
cursor-agent worker \
  --pool my-pool \
  --name app-infra-worker \
  --worker-dir "$WORKER_ROOT/app" \
  --worker-dir "$WORKER_ROOT/infra" \
  debug --json
```

```bash
cursor-agent worker \
  --pool my-pool \
  --name app-infra-worker \
  --worker-dir "$WORKER_ROOT/app" \
  --worker-dir "$WORKER_ROOT/infra" \
  start --verbose
```

Verbose startup logs for a successful multi-repo worker:

```text
repo=my-org/app
repo=my-org/infra
workspacePaths: [app, infra]
x-repository-urls: ["git@github.com:my-org/app.git","git@github.com:my-org/infra.git"]
```

Any-repo pool:

```bash
mkdir -p "$HOME/cursor-sandboxes/default"
cursor-agent worker --pool my-pool --worker-dir "$HOME/cursor-sandboxes/default" start
```

Repository instructions for every any-repo request (`.cursor/rules/repo-info.mdc` in the `--worker-dir` directory):

```text title=".cursor/rules/repo-info.mdc"
---
alwaysApply: true
---

This any-repo worker can clone from `github.acme.internal` with the
pre-authenticated `gh` CLI.

- For requests about payments, billing, or checkout, use
  `platform/payments-service`. If it is missing, run:
  `GH_HOST=github.acme.internal gh repo clone platform/payments-service`
- For requests about the member portal or account settings, use
  `web/member-portal`. If it is missing, run:
  `GH_HOST=github.acme.internal gh repo clone web/member-portal`
- Clone only the repositories needed for the request. Run subsequent commands
  from the cloned repository.
- If no mapping matches the request, report that the repository is not
  configured. Do not guess a repository name, clone URL, or credentials.
```

```bash
cursor-agent worker --pool my-pool --clone-git-repos start
```

Pool names:

```bash
cursor-agent worker --pool my-pool start
```

```bash
export CURSOR_WORKER_POOL_NAME=my-pool
cursor-agent worker --pool start
```

Session lifecycle:

```bash
cursor-agent worker --pool my-pool --idle-release-timeout 600 start
```

Default-pool routing:

```text
flowchart TD
    named("Names a pool or machine?")
    defRepo("Default pool serves the repo?")
    otherRepo("Another pool with a worker in the last 30 days serves the repo?")
    defAny("Default pool is any-repo?")
    toNamed["Named pool or machine"]
    toDefault1["Default pool"]
    toOther["That pool"]
    toDefault2["Default pool"]
    asBefore["Routes as if no default"]
    named -->|yes| toNamed
    named -->|no| defRepo
    defRepo -->|yes| toDefault1
    defRepo -->|no| otherRepo
    otherRepo -->|yes| toOther
    otherRepo -->|no| defAny
    defAny -->|yes| toDefault2
    defAny -->|no| asBefore
```

Hibernation: give the pool a reconnect window, then restore with the same worker id:

```bash
curl --request POST \
  --url "https://api.cursor.com/v0/private-workers/pools" \
  -u "$CURSOR_API_KEY:" \
  --header 'Content-Type: application/json' \
  --data '{
    "scope": "team",
    "poolName": "my-pool",
    "workerReadyTimeoutSeconds": 900
  }'
```

```bash
export CURSOR_AGENT_WORKER_ID="<claimedWorkerId>"
cursor-agent worker --pool my-pool start
```

## Options / Props

`cursor-agent worker [options] start` flags (pool-relevant):

| Flag | Description |
|---|---|
| `--worker-dir <path>` | Workspace root to expose to agents. Repeatable up to 20 paths. Each path must exist and be a directory. Git remotes are optional; see any-repo pools. Default: current directory. |
| `--management-addr <addr>` | Address for `/healthz`, `/readyz`, and `/metrics` endpoints, for example `:8080`. |
| `--label <key=value>` | Add a label. Repeatable. Mutually exclusive with `--labels-file`. |
| `--labels-file <path>` | Path to JSON or TOML labels file. Mutually exclusive with `--label`. Env var: `CURSOR_WORKER_LABELS_FILE`. |
| `--idle-release-timeout <sec>` | Seconds to stay connected after a session ends. Default: `3600`. Pass `0` to disable idle-based release. Env var: `CURSOR_WORKER_IDLE_RELEASE_TIMEOUT`. |
| `--computer-use` | Let claimed agents drive this machine's desktop. On macOS, installs Cursor Computer Use if needed; grant it Accessibility and Screen Recording. On x64 Windows, installs it if needed and drives the signed-in session's primary monitor. |
| `--no-computer-use` | Turn computer use off on this worker. |
| `--display <display>` | Linux only. Existing X11 display to require for `--computer-use`, for example `:0`. When omitted, a reachable `DISPLAY` is reused or a managed desktop is started. |
| `--share-desktop [mode]` | Linux and macOS. Let authorized viewers watch or control the worker's desktop: `view` (watch only) or `view_and_control`. Defaults to `view_and_control` on Linux, which shares an isolated agent desktop, and to `view` on macOS, which shares the real login session. Separate from computer use. |
| `--connect-workspace` | Linux only. Let the Grok Build desktop app open a live workspace (files, changes, terminal, forwarded ports) for this worker's agents, as the worker's OS user. Requires Grok Build 3.25 or later. Off by default. |
| `--pool [name]` | Register for pool assignment. Optional pool name; defaults to `default`. Each session claims one worker at a time. Env var: `CURSOR_WORKER_POOL_NAME`. |
| `--single-use` | Legacy alias for `--pool`. |
| `--pool-name <name>` | Deprecated alias for `--pool <name>`. Env var: `CURSOR_WORKER_POOL_NAME`. |
| `--api-key <key>` | Service account API key for pool workers. Env var: `CURSOR_API_KEY`. |
| `--auth-token <token>` | Pre-minted access token. Used by the Kubernetes operator and other automation that exchanges an API key for a short-lived token externally. |
| `--auth-token-file <path>` | File containing an access token, such as a session token. The CLI re-reads this file when reconnecting after an auth failure or disconnect, which lets a controller rotate the mounted token without restarting the pod. |
| `--clone-git-repos` | On claim, check out the agent's GitHub repos in the workspace: reuse a clean checkout of the same repo already in the worker directory, and clone the rest. Any-repo named pools only (not `default`, and not a bound repo or named machine). Implies `--mint-scm-token`. Requires `git` on `PATH`. Default: off. |
| `--mint-scm-token` | Receive short-lived SCM tokens during claimed runs. Pool workers only. A team admin must turn on **SCM token minting** in Cloud Agents → Self-hosted Machines. The flag and the setting are both required. At most one credential-enabled worker per OS user or container. |
| `--sync-dashboard-secrets` | Receive team and user Cloud Agent secrets for the run's repositories, plus API `envVars`, as environment variables during claimed runs. Any-repo pools get only secrets not limited to a repository. With `--clone-git-repos`, a user's runs also get the secrets limited to the repos the worker clones, as long as that user can read every one of them and each is a private GitHub repository. Environment-scoped secrets, Build Secrets, and HTTP secrets aren't sent. Pool workers only. Requires team-admin enablement (**Secret sync**). Same one-worker-per-user rule. |
| `--on-session-start <command>` | Run a `sessionStart` command after each claim, in addition to hooks from `.cursor/hooks.json`. Pool workers only. |
| `--on-session-end <command>` | Run a `sessionEnd` command before each claim is torn down. Pool workers only. |
| `--identity-socket` | Serve a per-claim OIDC token socket to claimed agents. Sets `CURSOR_AGENT_SOCKET` to the socket's path in their shells. Off by default. |
| `--worker-id <id>` | Stable worker id used with claim. Prefer the env var so older CLI builds ignore an unknown flag. Env var: `CURSOR_AGENT_WORKER_ID`. |
| `-e, --endpoint <url>` | API endpoint. Default: `https://api2.cursor.sh`. |

## Notes

- A Windows pool worker with `--computer-use` waits for the helper app before it connects. If it can't download the helper from `downloads.cursor.com`, it gives up after about 10 minutes at most and connects without computer use.
- Adapted from the official docs: the source shows `cursor-agent worker --api-key "your-service-account-api-key" start` under the service-account authentication step without `--pool`, while the same page says service account keys are for pool workers and user / personal keys run personal workers on My Machines; the example adds `--pool`.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool (retrieved 2026-12-24; product naming re-checked against the source 2026-12-10)
- These pools are Grok Build self-hosted worker pools, not Claude Code, Codex, or OpenCode features (skills `anthropic-claude-code-deploy`, `openai-codex`, `opencode-usage`).
- Managed Cloud Agents are the recommended path for most teams. Use a pool for centrally managed workers, service account authentication, Kubernetes or autoscaling, labels routing, and company-owned hosts. Workers only need outbound access; hosts are listed in [self-hosted-pool-ops.md](./self-hosted-pool-ops.md).
- Source inconsistency: this page says Self-Hosted Machines support up to 200 workers per user and 1000 per team, while the Self-Hosted Machines overview page ([self-hosted.md](./self-hosted.md)) says up to 10,000 per user and per team; both are kept as written.
- Prerequisites: a Grok Build Enterprise plan; self-hosted settings by a team admin at https://grok.com/dashboard/cloud-agents/machines (**Enable self-hosted machines**, **Require self-hosted and personal machines**); a service account API key; a worker machine or image with `cursor-agent`, `git` on `PATH` (required when serving git remotes or using `--clone-git-repos`), a workspace directory, and access to your build tools, registries, secrets, and internal services. Windows workers need Git for Windows including Git Bash, or the worker doesn't start.
- Authentication: pool workers use a service account API key, or a session token minted from it for a single claim. User, personal, team, and organization API keys can't start pool workers; use personal keys with My Machines.
- `--pool` registers the worker for pool assignment; each Cloud Agent session claims one worker at a time. Omitted name joins `default`. `--idle-release-timeout` default is `3600` seconds.
- Multi-repo roots: the first `--worker-dir` is the primary repository for assignment identity and dashboard display; extra roots don't add repositories to a request; Create An Agent takes one repo for the `default` pool or a repo-backed pool; use an any-repo pool with `--clone-git-repos` for several repos. Use writable paths under `$HOME`. Place worker options before `start` or `debug`; run under a supervisor. The dashboard shows a self-hosted worker under its primary repo; check `workspacePaths` and `x-repository-urls` in verbose logs. Non-git directories can be execution roots but add no repo routing metadata.
- Any-repo pools: a repo-backed pool matches `repo=<owner/repo>` requests; an any-repo pool matches on pool name alone (**Any repo** in the dashboard). `alwaysApply: true` includes the rule in every request. `--clone-git-repos` is opt-in, requires **SCM token minting** by a team admin, `git` on `PATH`, HTTPS GitHub remotes, and only any-repo named pools (not `default`); the CLI exits with an error on a bound-repo worker, a named machine, the `default` pool, or a My Machines worker. Branch names clone with `--branch`; a 40-character SHA uses a detached checkout. A clean existing checkout with the same `origin` is reused (git 2.26 or later); otherwise a new folder is cloned. Repos cloned for a claim are deleted when the claim ends; reused checkouts are kept. If clone fails, the request stays in the queue. `--clone-git-repos`, `--mint-scm-token`, and `--sync-dashboard-secrets` assume one worker per container or OS user. Start agents against any-repo pools with `env.type: "pool"` and `env.name` set to the pool name.
- Manage pools with the Cloud Agents API: `POST /v0/private-workers/pools` registers a pool (include `repoOwner`, `repoName`, `repoUrl` for repo-backed), `GET /v0/private-workers/pools` lists pools with connected and in-use counts, `DELETE /v0/private-workers/pools` soft-deletes a pool without affecting connected machines. Pools are durable and a new pool name creates the pool implicitly. See [api-endpoints-workers-pools.md](./api-endpoints-workers-pools.md).
- Triggering: pool requests for a repository carry a `repo=<owner/repo>` label; named pools also `pool=<name>`. Opt in with `self_hosted=true` or `sh=1` (accepting `true`, `t`, `1` to opt in and `false`, `f`, `0` to opt out; other values stay as prompt text and options inside code blocks are ignored), or `pool=<name>`. Slack: `@Build` with these options; admins can set a team default pool with `@Build pool set <name>` and any member a channel default with `@Build pool set <name> channel`. GitHub: `@cursor self_hosted=true ...`, `@cursor sh=1 ...`, `@cursor pool=<name> ...` (repo `OWNER` and `COLLABORATOR` only route to self-hosted). Linear: `self_hosted=true`, `sh=1`, `pool=<name>`, or `[pool=<name>]` in the `@Build` comment (not the issue description), or issue/project labels with parent label `pool`; labels are the only way when delegating an issue. When **Require self-hosted and personal machines** is on and no pool worker can take a run naming no pool or machine, it runs on one of your own connected My Machines workers (never a teammate's). The Cloud Agent API uses the same resolver with `usePrivateWorker` and `labels` fields. Once the setting is on, Grok Build refuses follow-ups to the team's agents that ran on managed infrastructure.
- Default pool: **Default pool** in the Self-hosted machines section (shown once **Enable self-hosted machines** is on; the picker excludes pools with no worker connected in the last 30 days and repo-bound pools you can't access; **None** turns it off). Routing order: (1) a pool or machine named in the request (`pool=<name>`, `worker=`, `machine=`); (2) the default pool, when it serves the run's repository; (3) another pool that serves the repository with a worker connected in the last 30 days; (4) the default pool, when it's an any-repo pool; (5) no match. A run the default takes waits a limited time for that pool's workers, then fails; it never falls back to My Machines. A pool named `default` qualifies only when it serves a repository. Slack team and channel default pools are separate and win for `@Build` mentions.
- Session lifecycle: Grok Build forwards all agent tool calls to the machine; `--idle-release-timeout` (env `CURSOR_WORKER_IDLE_RELEASE_TIMEOUT`) is how long the worker stays connected after a session ends; when it fires the CLI exits with code 0 so a supervisor can recycle the machine; `0` disables idle-based release. Releasing a claim is a separate API that frees the worker right away; Grok Build refuses it while a turn is using the worker. A pool worker process serves one agent and refuses claims from others while waiting for follow-ups. A restarted chat reconnects to a fresh machine; workspace state doesn't carry over unless the pool uses hibernation.
- Hibernation: `workerReadyTimeoutSeconds` (default `0`) controls how long Grok Build waits for a claimed machine to reconnect. Shorten `--idle-release-timeout`, snapshot the machine when the worker exits (code 0) or Get An Agent reports `status` `IDLE`, then stop it. A follow-up for an offline claimed machine appears as a `claimedWorkerId` / `wakeTimeoutMs` entry in List Pending Pool Requests and a `claimed_offline` event on the stream. Restore the snapshot and start a worker with the same id before the window lapses. If the machine isn't coming back, release the claim; if you do nothing the window lapses, the claim expires, and the request is re-advertised as an unclaimed entry (fresh `created` event).
- The controller and tokens are covered in [self-hosted-worker-controller.md](./self-hosted-worker-controller.md); hooks, labels, MCP, and home-folder config in [self-hosted-pool-config.md](./self-hosted-pool-config.md).
- Adapted from the official docs: the piped one-line installers (`curl ... | bash` / `curl ... | sh` / `irm ... | iex`) are split into download, inspect, run so the script can be reviewed before it executes.
- Security note: `--api-key` on the command line is visible in process listings and shell history; prefer the `CURSOR_API_KEY` environment variable or `--auth-token-file`, and keep the service account key out of scripts and logs.

## Related

- [self-hosted.md](./self-hosted.md)
- [self-hosted-pool-config.md](./self-hosted-pool-config.md)
- [self-hosted-worker-controller.md](./self-hosted-worker-controller.md)
- [self-hosted-pool-ops.md](./self-hosted-pool-ops.md)
- [self-hosted-worker-reference.md](./self-hosted-worker-reference.md)
- [self-hosted-my-machines.md](./self-hosted-my-machines.md)

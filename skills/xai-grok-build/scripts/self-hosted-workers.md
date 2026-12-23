---
source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/worker-reference
---

# Self-hosted workers (cursor-agent)

Run Cloud Agent tool calls on a machine you manage with `cursor-agent worker`: My Machines, pools, and worker controllers.

## Signature / Usage

Install `cursor-agent` first (see install-update.md in this directory). Place worker options before `start` or `debug`.

### My Machines: start a personal worker

```bash
cursor-agent login
```

```bash
cursor-agent worker start
```

Name the machine, or point it at another repo directory:

```bash
cursor-agent worker start --name "my-devbox"
```

```bash
cursor-agent worker start --worker-dir /path/to/repo
```

Register multiple repository roots by repeating `--worker-dir`:

```bash
cursor-agent worker \
  --worker-dir "$HOME/repos/app" \
  --worker-dir "$HOME/repos/infra" \
  start
```

Use a personal user API key where browser login isn't practical:

```bash
cursor-agent worker start --api-key "your-user-api-key"
```

> **Warning**: `--api-key` exposes the key in the process list to other local users. Prefer the `CURSOR_API_KEY` environment variable or a token file.

Use a user-scoped token, or read it from a file for long-lived workers:

```bash
cursor-agent worker start --auth-token "your-user-scoped-token"
```

```bash
cursor-agent worker start --auth-token-file /var/run/cursor/token
```

### Pool: authenticate and start workers

Pool workers authenticate with a service account API key:

```bash
export CURSOR_API_KEY="your-service-account-api-key"
```

Adapted (not in the official docs): `--pool` is added, because a service account key only starts pool workers; without `--pool` the command starts a personal (My Machines) worker.

```bash
cursor-agent worker --pool --api-key "your-service-account-api-key" start
```

Run the worker from the workspace it should serve:

```bash
cd /path/to/repo
cursor-agent worker --pool start
```

Join a named pool and exit cleanly after work completes (seconds; default `3600`):

```bash
cursor-agent worker --pool my-pool --idle-release-timeout 600 start
```

Any-repo pool with a worker directory, or with cloning of the claimed agent's repos:

```bash
mkdir -p "$HOME/cursor-sandboxes/default"
cursor-agent worker --pool my-pool --worker-dir "$HOME/cursor-sandboxes/default" start
```

```bash
cursor-agent worker --pool my-pool --clone-git-repos start
```

Start a pool worker with a service account API key (install `cursor-agent` first; see install-update.md):

```bash
export CURSOR_API_KEY=your_service_account_api_key
cursor-agent worker --pool start
```

### Check a worker before you rely on it

```bash
cursor-agent worker debug --json
```

```bash
cursor-agent worker \
  --pool my-pool \
  --name app-infra-worker \
  --worker-dir "$WORKER_ROOT/app" \
  --worker-dir "$WORKER_ROOT/infra" \
  debug --json
```

### Optional capabilities

> **Warning**: `--connect-workspace` gives anyone who can open the worker's agents a terminal and file access as the worker's OS user. `--computer-use` lets agents click, type, and take screenshots on this machine. Read the official pages before enabling either.

Live workspace (Linux workers; off by default):

```bash
# My Machines
cursor-agent worker --connect-workspace start

# Pools
cursor-agent worker --pool my-pool --connect-workspace start
```

Computer use:

```bash
cursor-agent worker --computer-use --name "my-mac" start
```

```bash
cursor-agent worker --pool my-pool --computer-use start
```

x64 Windows, from PowerShell on the signed-in desktop (not as administrator; add `--pool <name>` for a pool worker), then check readiness:

```powershell
cursor-agent.cmd worker --computer-use --name "win-desktop-01" start --verbose
cursor-agent.cmd worker --computer-use debug
```

Turn computer use off on a worker with `--no-computer-use`.

Linux computer-use desktop packages:

```bash
sudo apt-get install -y --no-install-recommends \
  dbus-x11 ffmpeg tigervnc-standalone-server \
  x11-utils x11-xserver-utils xdotool xfce4
```

Let claimed agents mint short-lived OIDC tokens:

```bash
cursor-agent worker --identity-socket start
```

### Worker controller (scale workers on demand)

The spawn hook starts a worker with the same worker id:

Adapted (not in the official docs): the worker is started in the background with `nohup ... &`, so the hook exits right away (the controller requires the spawn hook to exit 0 within 60 seconds, and `worker start` keeps running), and each worker gets its own `--data-dir` named after its worker id, since workers on one OS user otherwise share the default data directory and a second worker cannot start.

```bash
#!/usr/bin/env bash
set -euo pipefail
data_dir="/var/lib/cursor-workers/$CURSOR_AGENT_WORKER_ID"
mkdir -p "$data_dir"
nohup cursor-agent worker --pool "$CURSOR_POOL" --worker-id "$CURSOR_AGENT_WORKER_ID" --data-dir "$data_dir" start >/dev/null 2>&1 &
```

Claim-then-spawn (default mode):

```bash
cursor-agent worker controller --spawn ./spawn.sh --api-key "$CURSOR_API_KEY" --pool my-pool --pool default
```

Warm pool, keeping idle workers connected:

```bash
cursor-agent worker controller --spawn ./spawn.sh --api-key "$CURSOR_API_KEY" --pool my-pool --warm-idle 5
```

Session tokens, so the service account key stays on the controller:

```bash
cursor-agent worker controller --spawn ./spawn.sh --api-key "$CURSOR_API_KEY" --pool my-pool --session-token
```

Adapted (not in the official docs): the worker is started in the background with `nohup ... &`, so the hook exits right away (the controller requires the spawn hook to exit 0 within 60 seconds, and `worker start` keeps running); `install -d -m 700 /run/cursor` creates the token directory (it may not exist on a fresh host or after a reboot); `umask 077` and `install -m 600` keep the token file readable only by its owner, even when the file already exists; and each claim gets its own token file and `--data-dir` named after its worker id, so a later claim does not overwrite the token an earlier worker re-reads on reconnect, and workers do not share one data directory.

```bash
#!/usr/bin/env bash
set -euo pipefail
umask 077
install -d -m 700 /run/cursor
token_file="/run/cursor/$CURSOR_AGENT_WORKER_ID.token"
data_dir="/var/lib/cursor-workers/$CURSOR_AGENT_WORKER_ID"
mkdir -p "$data_dir"
install -m 600 /dev/null "$token_file"
printf '%s' "$CURSOR_AUTH_TOKEN" > "$token_file"
nohup cursor-agent worker --pool "$CURSOR_POOL" --auth-token-file "$token_file" --data-dir "$data_dir" start >/dev/null 2>&1 &
```

### Claim a pending request yourself (Cloud Agents API)

```bash
curl --request POST \
  --url "https://api.cursor.com/v0/private-workers/claim" \
  -u "$CURSOR_API_KEY:" \
  --header 'Content-Type: application/json' \
  --data '{
    "id": "bc-00000000-0000-0000-0000-000000000002",
    "workerId": "pw_123"
  }'
```

After a successful claim, start the worker with the reserved id:

```bash
export CURSOR_API_KEY="your-service-account-api-key"
export CURSOR_AGENT_WORKER_ID="pw_123"
cursor-agent worker --pool gpu --worker-dir /workspace start
```

## Notes

- Adapted from the official docs: the source starts a worker with the service account key as `cursor-agent worker --api-key ... start`, which starts a personal (My Machines) worker; pool workers need `--pool`, so the example adds it.
- Adapted from the official docs: the source spawn hooks run `cursor-agent worker ... start` in the foreground, but the controller option table says the hook "must exit 0 within 60 seconds, so start the worker in the background"; the hooks here start the worker with `nohup ... &` (the session-token hook also sets `umask 077`, creates `/run/cursor` with `install -d -m 700` because `/run` is cleared at boot and the source does not create the directory, and creates the token file with `install -m 600 /dev/null`, which also resets the mode of an existing file, before writing the token). The source hooks also start every worker with the default data directory and write every session token to `/run/cursor/token`; the worker reference says `--wait` waits "for another worker using the same data directory to stop", and a session token serves one claim and is re-read from its file on reconnect, so with several claims or `--warm-idle` the examples give each worker its own `--data-dir` (`/var/lib/cursor-workers/<worker id>`) and token file (`/run/cursor/<worker id>.token`). Remove both when the worker exits.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/worker-reference (retrieved 2026-12-24)
- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/my-machines (retrieved 2026-12-24)
- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool (retrieved 2026-12-24)
- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted (retrieved 2026-12-24)
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-24)
- Source: https://docs.grok.com/build/agents-window/account/enterprise/service-accounts (retrieved 2026-12-24)
- `--api-key` on the command line (including the pool example above) is visible in the process list; prefer the `CURSOR_API_KEY` environment variable or `--auth-token-file`.
- My Machines needs a personal credential; pools need a Grok Build Enterprise plan and a service account API key. Personal logins and other key types can't start pool workers.
- Live workspace requires Linux and Grok Build 3.25 or later. On macOS the first `--computer-use` start installs the Cursor Computer Use helper app (grant Accessibility and Screen Recording). x64 Windows needs no permissions (Windows 10 version 2004 or later; `cursor-agent` `2026.12.04` or later).
- Not listed here: the Kubernetes manifests (`cursor-agent worker \` with many flags in the Kubernetes page), the management-address, label-file, and `--identity-audience` forms; see the reference pages below.
- Grok Build self-hosted workers are unrelated to Claude Code self-hosted runners, OpenAI Codex local environments, and OpenCode (see the anthropic-claude-code-deploy, openai-codex and opencode-usage skills).

## Related

- [Self-hosted machines](../references/cloud-agents/self-hosted.md)
- [My Machines](../references/cloud-agents/self-hosted-my-machines.md)
- [Pool](../references/cloud-agents/self-hosted-pool.md)
- [Worker command reference](../references/cloud-agents/self-hosted-worker-reference.md)
- [Worker controller](../references/cloud-agents/self-hosted-worker-controller.md)

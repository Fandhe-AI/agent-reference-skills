---
source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool
---

# Self-hosted worker pool

Run a pool worker with a service account API key so Cloud Agents execute tools inside your infrastructure, then target the pool from the API.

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

Confirm and authenticate:

```bash
cursor-agent --version
```

```bash
export CURSOR_API_KEY="your-service-account-api-key"
```

Start a worker from the workspace it should serve:

```bash
cd /path/to/repo
cursor-agent worker --pool start
```

Join a named pool and exit after idle:

```bash
cursor-agent worker --pool my-pool --idle-release-timeout 600 start
```

Enable computer use:

```bash
cursor-agent worker --pool my-pool --computer-use start
```

Send an agent to the pool through the Cloud Agents API:

Adapted (not in the official docs): the pool name is `my-pool`, the pool the workers above join; the source request targets a `sandbox` pool that no step here starts.

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "prompt": {
      "text": "Clone the payments service and add a health check"
    },
    "env": {
      "type": "pool",
      "name": "my-pool"
    }
  }'
```

## Notes

- Requires a Grok Build Enterprise plan, self-hosted settings enabled by a team admin, and a service account API key; user, personal, team, and organization API keys cannot start pool workers.
- Workers only need outbound HTTPS; the agent loop stays in Grok Build's cloud while tools run on your host.
- `--pool` without a name joins `default`. `--idle-release-timeout` defaults to `3600` seconds.
- Adapted: the official install uses `curl ... | bash` and `irm ... | iex`; they are split into download, inspect, run here.
- Adapted from the official docs: the API request in the source sends the agent to a pool named `sandbox`; here it targets `my-pool` so that it matches the workers started above.
- Windows workers need Git for Windows, including Git Bash. On an x64 Windows worker, start computer use from PowerShell on the signed-in desktop with `cursor-agent.cmd worker --pool my-pool --computer-use start`.
- The request omits `repos`, which the API reference describes as targeting an any-repo pool; a repo-backed pool takes one repository in `repos`. A restricted pool returns `403 pool_access_denied` when the caller isn't on its list.
- Self-hosted workers are Grok Build infrastructure, unrelated to Claude Code, OpenAI Codex, or OpenCode runners.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool (retrieved 2026-12-24)
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-24)

## Related

- [Cloud Agents API create agent and run](./cloud-agents-api-create-run.md)
- [self-hosted-pool reference](../references/cloud-agents/self-hosted-pool.md)
- [self-hosted-pool-config reference](../references/cloud-agents/self-hosted-pool-config.md)

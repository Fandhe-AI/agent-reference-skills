---
source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool
---

# Pool operations: networking, monitoring, security, FAQ

Outbound hosts, artifact handling, Kubernetes pointers, worker metrics, security model, and FAQ for pool workers.

## Signature / Usage

Connectivity check, run on the worker:

```bash
for h in api2.cursor.sh api2direct.cursor.sh api3.cursor.sh downloads.cursor.com cloud-agent-artifacts.s3.us-east-1.amazonaws.com agent-stores.s3.us-east-1.amazonaws.com; do printf '%-50s ' "$h"; curl -s -o /dev/null -m 10 -w '%{http_code}\n' "https://$h/" || echo BLOCKED; done
```

Management server for health and metrics:

```bash
cursor-agent worker --pool --management-addr ":8080" start
```

```bash
curl http://localhost:8080/metrics
```

CLI form:

```bash
cursor-agent worker [options] start
```

## Options / Props

Failure modes:

| If you block... | Effect |
|---|---|
| `api2.cursor.sh` or `api2direct.cursor.sh` | The worker can't start or continue an agent session. |
| `downloads.cursor.com` | CLI updates and the first-time Cursor Computer Use install on macOS and Windows fail. A worker that already has both installed keeps running. A Windows worker retries the install while it runs. |
| `agent-stores.s3.us-east-1.amazonaws.com` and `cloud-agent-artifacts.s3.us-east-1.amazonaws.com` | Artifact and screenshot uploads fail without an error, even though the worker's API calls succeed. PR embeds, dashboard previews, and notification attachments that depend on artifacts are missing. The agent session and other tool calls keep working. |
| `cursor.blob.core.windows.net` | On workers started with `--connect-workspace`, the live workspace can't start. The agent keeps running. |
| An outbound host a specific tool or integration needs | Only that tool or integration fails. The agent continues. |

Gauges:

| Metric | Type | Description |
|---|---|---|
| `cursor_self_hosted_worker_connected` | Gauge | `1` when the outbound connection to Grok Build's cloud is active, `0` otherwise. |
| `cursor_self_hosted_worker_session_active` | Gauge | `1` when a cloud agent session is running on this worker, `0` when idle. |
| `cursor_self_hosted_worker_last_activity_unix_seconds` | Gauge | Unix timestamp of the last frame or heartbeat from Grok Build's cloud. `0` if no activity yet. |

Counters:

| Metric | Type | Description |
|---|---|---|
| `cursor_self_hosted_worker_connect_attempts_total` | Counter | Outbound connection attempts to Grok Build's cloud. |
| `cursor_self_hosted_worker_connect_retry_total` | Counter | Connection retries after a failed attempt. |
| `cursor_self_hosted_worker_session_ends_total` | Counter | Agent sessions ended on this worker, labeled by `reason`. |

Session end `reason` values:

| Reason | Description |
|---|---|
| `stream_end` | Connection closed normally. |
| `stream_error` | Connection failed with an error. |
| `session_closed` | HTTP/2 session closed cleanly. |
| `session_error` | HTTP/2 session entered an error state. |
| `connection_timeout` | Initial connection timed out before streaming started. |
| `session_aborted` | Session was aborted, for example because the worker was stopped. |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool (retrieved 2026-12-24)
- Workers need outbound HTTPS to `api2.cursor.sh` and `api2direct.cursor.sh` (agent session), `api3.cursor.sh` (worker metrics), `downloads.cursor.com` (CLI installer, updates, first-time Cursor Computer Use install on macOS and Windows), `agent-stores.s3.us-east-1.amazonaws.com` (agent store sync and artifact uploads), `cloud-agent-artifacts.s3.us-east-1.amazonaws.com` (artifact uploads when the agent's store isn't available), and `cursor.blob.core.windows.net` (live workspace server download, only with `--connect-workspace`). `*.s3.us-east-1.amazonaws.com` covers both artifact hosts but opens every other bucket in the region; prefer exact hosts. No inbound ports, public IPs, or VPN tunnels; set `HTTPS_PROXY` or `https_proxy` for a proxy. Any HTTP status from the check means reachable (the S3 buckets return `403`); `000` or `BLOCKED` means blocked.
- Artifacts: identical on self-hosted workers and managed agents; the worker uploads them to managed storage over HTTPS. On by default. To disable, block both artifact hosts (the first is used first, the second only when the agent's store isn't available, so blocking only `cloud-agent-artifacts` doesn't stop uploads).
- Kubernetes: start from https://github.com/anysphere/k8s-workers (Helm sample running the worker controller with `--spawn`; one worker Pod per claimed request, or warm idle Pods with `--warm-idle`; no CRD). The operator and `WorkerDeployment` chart are deprecated (see [self-hosted-kubernetes.md](./self-hosted-kubernetes.md)). Any VM, container, or bare-metal machine that can install `cursor-agent` and reach Grok Build over outbound HTTPS can run a pool worker under `systemd`, Docker, or your own process manager.
- Monitoring: `--management-addr` exposes `GET /metrics`, `GET /healthz`, and `GET /readyz`.
- Security: two things leave your network, file chunks the model reads during inference and Cloud Agent artifacts the worker uploads; repos, build caches, and secrets stay on your machines. Workers connect outbound over HTTPS. Privacy Mode applies. Each agent session gets its own dedicated worker. Every team member can use a pool until you restrict it (see Pool access below). Pool workers authenticate with a service account API key or a one-claim session token; other API key types are rejected. Team admins can see all connected workers; team members see only workers assigned to them.
- FAQ: there is no fixed worker spec; size each worker like a CI runner or devbox for the repo it serves. Project-level skills in `.cursor/skills/` or `.agents/skills/` are automatically available on self-hosted workers and appear in the `/` menu; synced personal skills also load; skills in the worker's `~/.cursor/skills/` reach the agent. MCP servers and hooks work on self-hosted workers. A pool worker serves one agent at a time; add workers or scale the pool when requests wait. Mac pool workers can run computer use (start with `--computer-use`; Screen Recording can't be granted silently by MDM, so approve once on the template and image from there). x64 Windows pool workers can too: start from PowerShell in a signed-in desktop session with `cursor-agent.cmd worker --pool <name> --computer-use start` (a Windows container has no desktop session); the worker waits for the helper app before it connects, and gives up after about 10 minutes at most and connects without computer use if it can't download it.
- Pool access: each pool is **Follow team default** (`team_default`), **Everyone on the team** (`everyone`), or **Restricted** (`restricted`); the team default is Everyone until a team admin changes it. A restricted list holds people, team groups (direct members only), and service accounts (own entry required), with role **Can run** (`can_run`) or **Pool Admin** (`pool_admin`); it holds at most 147 entries (all Can run) or 105 (all Pool Admin), and an empty list admits no one, team admins included. People not listed don't see the pool, their runs are refused (API `403` `pool_access_denied`), and their follow-ups, terminal, desktop, and files are refused; the running turn finishes after removal. The list doesn't restrict the service account key that starts workers. Read or replace access with `GET` / `PUT /teams/private-workers/pools/access` (see [admin-api-members-and-limits.md](../account/admin-api-members-and-limits.md)); `PUT` replaces the whole list, so send it back with `expectedStateToken`. `POST /v0/private-workers/pools` ignores `mode` / `entries`, so set access before starting workers. A delete keeps the setting and list: before retiring a pool, stop its workers, close it (`restricted`, empty list), then delete.
- These skills and hooks are Grok Build's, not Claude Code, Codex, or OpenCode (skills `anthropic-claude-code-extend`, `openai-codex`, `opencode-usage`).
- Security note: `--management-addr ":8080"` listens on all interfaces; restrict it to a trusted network or bind to loopback (for example `127.0.0.1:8080`) when the metrics do not need to be scraped remotely.

## Related

- [self-hosted-pool.md](./self-hosted-pool.md)
- [self-hosted-pool-config.md](./self-hosted-pool-config.md)
- [self-hosted-worker-controller.md](./self-hosted-worker-controller.md)

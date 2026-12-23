<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/troubleshooting / last verified: 2026-12-23 -->

# Troubleshooting

## Signature / Usage

Read the migration log (schema change before servers start) and the server log. First check that you run the latest release.

Kubernetes:

```bash
server=$(kubectl -n cma-server get deployment -l anthropic.com/role=server -o jsonpath='{.items[*].metadata.name}')
echo "$server"
```

```bash
kubectl -n cma-server logs job/$server-migrate
kubectl -n cma-server logs -l anthropic.com/role=server --prefix --tail=20
```

Docker Compose (in the Compose directory):

```bash
docker compose logs migrate cma-server
```

## Options / Props

### Upgrades and rollbacks

| Symptom | Fix |
| --- | --- |
| `helm upgrade` hangs or times out | The migration Job keeps running: check it before upgrading again (`kubectl -n cma-server get job $server-migrate`). For `a migration still waits for {lock}`, let the blocking transaction finish, or end it with `SELECT pg_terminate_backend(<pid>);` (discards its work) |
| `servers of another release are still running` | Stop every server and repeat the upgrade (wait 20 seconds after an unclean stop) |
| `has invalid keys` | Delete the named setting (`server.config` on Kubernetes) and rerun |
| Helm conflict on only `.spec.replicas` | Rerun with `--force-conflicts` |
| `tar` or `keep-names.sh` error | Save edits to the new `.env` / `compose.config.yaml`, then rerun the failed commands |
| `CMA_PG_USER is missing` | Run `keep-names.sh` again; don't hand-add the names unless the script asks, or the stack can start with an empty database |
| `sealed under a different encryption key` | Set `CMA_STORE__CREDENTIALS_ENCRYPTION_KEY` (newest) and `..._KEYS_RETIRING` |
| `no encryption key is configured` (old Compose release) | Copy the key line to the old `.env`, `docker compose down` there, start the new server and run `cma-server reseal`, then redeploy the old release |
| `helm upgrade` fails although servers are ready (after restore) | An environment key newer than the backup: if the Job log says `Secret {namespace}/{name} records key {key}`, delete that Secret and upgrade again |
| Existing sessions fail after rollback to 0.16.x or earlier | Start new sessions. `model_request_failed_error` sessions can continue after the next upgrade; `unknown_error` sessions have ended |

### Sessions and tools

| Symptom | Fix |
| --- | --- |
| Stalls at a tool call | Make sure a worker polls the session's environment; also check memory store mounts |
| `tool_use_limit_reached_error` | Send a `user.message` (set a session budget if your client does this automatically). After 500 tool-calling replies with no worker or client answer, or `This turn stopped because 5 model responses` (ask for smaller pieces) |
| `bash` call denied without a prompt | Have the agent escape invisible or control characters (CRLF, non-breaking spaces) under `always_ask` |
| MCP tools missing | Fix connection or authentication, send a message (most failures are retried), else start a new session (with a vault after a `401`) |
| Repository missing | Fix the `session.error` cause; custom images must run `cma-with-repositories` before the worker |
| Agent with web tools refused (`400`) | Turn web tools on or disable the tool in the agent, and keep the agent within the server's limits |
| `web_fetch` `url_not_in_prior_context` | Send the URL in a user message (send the final URL if the page redirects to another site) |
| Scheduled deployment stops | Check run errors: paused (fix and unpause by creator), archived (create a new one), active (fix the error). Custom authorization services don't run schedules |
| Deleted session lost memory changes | Unrecoverable. Before deleting: wait until not `running`, copy `/workspace` files, archive, wait 2 minutes, delete |
| Disk low on Compose | Copy files, archive finished sessions, then `docker compose exec sandbox cma-clean-workspaces now` (permanently deletes files of archived or idle-limit sessions). Don't prune volumes |

```bash
docker compose exec sandbox cma-clean-workspaces now
```

On a full disk, `529` errors can follow and PostgreSQL can stop: stop the session's container, copy its volume to another disk, remove it with `docker volume rm <volume-name>` (**permanently deletes its files**), then `docker compose restart postgres` and `docker compose up -d`.

### Model gateways

- Every turn fails: check the gateway address and credential. If it refuses streamed calls and you can't change that, raise gateway and proxy read timeouts to match `limits.model_call_timeout` (20 minutes), switch to the `gateway` provider, and set `inference.gateway.streaming: false`.
- Only long replies fail: with streaming, turn off buffering (retries after `limits.stream_idle_timeout`, 5 minutes, might each be billed); without streaming, raise read timeouts.

## Notes

- When you point cURL samples at your server, replace `https://api.anthropic.com` with `$ANTHROPIC_BASE_URL`, or your credential goes to Anthropic.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/troubleshooting.md (fetched 2026-12-23).

## Related

- [Upgrade](./upgrade.md)
- [Roll back](./roll-back.md)
- [Restore a backup](./restore-a-backup.md)

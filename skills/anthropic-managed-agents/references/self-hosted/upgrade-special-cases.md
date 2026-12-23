<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/upgrade/special-cases / last verified: 2026-12-23 -->

# Upgrade special cases

## Signature / Usage

Extra steps for customized deployments and older releases. Unless a row says otherwise, do the work while the old release is still running and change settings only in the new release's files.

Upgrading from 0.15.0 or earlier with `earlierNames: true`, each sandbox values file that sets `egress.mode: gateway` must name the server's two Services:

```yaml
egress:
  gateway:
    serverService: cma-onprem
    serverEgressService: cma-onprem-egress
```

## Options / Props

| Case (applies to) | What to do |
| --- | --- |
| Separate migration database role | Set `migrate.grantTo` (Kubernetes) or `store.migrate_grant_to` (Compose) to the servers' role, or the servers can't start |
| Egress gateway, own sandbox image, or Files API on Kubernetes | Rebuild and push the gateway, custom, and `cma-filesync` images from the new archive |
| Agent identity on Compose | Copy the `agent-identity` directory with `cp -a` and repeat the `volumes:` edit |
| Autoscaled servers stopped for an upgrade, a rollback, or a restore | The usual `helm upgrade` leaves them at zero replicas. (1) Run the server's `helm upgrade` with `--set server.autoscaling.enabled=false --set server.replicas=2` added; if it fails, keep those options when you retry. (2) When the servers are ready, run it without those options to turn autoscaling back on |
| Volumes of deleted sessions (from 0.16.0 or earlier, Kubernetes) | The upgrade can permanently delete them: copy needed files while the old release still runs (commands below) |
| Compose paths (from 0.15.0 or earlier) | `./bin` becomes `../bin`, service `cma-onprem` becomes `cma-server`, `/etc/cma-onprem/` and `/run/cma-onprem/` become `cma-server` |
| PgBouncer transaction mode | 0.20.0 needs 1.26+, but the old release can stall behind 1.26+: leave transaction mode before upgrading (direct connection or session mode; allow 29 connections per server on Compose, 58 on Kubernetes) |
| Own authorization service | 0.20.0 renames and splits actions: **old rules can silently grant more access**. Add the new names, review `list` patterns, change `auth.server/authorizer@v1` to `@v2`, and keep old names while you might roll back |
| Shared issuer such as Google or GitHub Actions (from 0.17.0 or earlier) | Restrict `roles` entries; outsiders can get valid tokens |
| `http://` issuer (from 0.17.0 or earlier) | Move to HTTPS keeping the entry `name` and subjects, and add the HTTPS URL to every deny rule that matches the issuer |
| Services that verify agent tokens (from 0.17.0 or earlier) | The `sub` format changes; match on `agent_id` (and `iss`). A new `nbf` claim appears |

### Find the volumes of deleted sessions

From 0.16.0 or earlier on Kubernetes, find the sessions that were deleted or lost in a restore in the dispatcher's log, for each environment with its namespace in place of `cma`:

```bash
kubectl -n cma logs deployment/cma-dispatcher --since=6m \
  | grep "could not check the claim's session" | grep "403 Forbidden"
```

Each line names a session after `session_id`. The dispatcher writes these lines every 5 minutes, so if a session is missing, wait and run the command again. Then copy the files that you need from those sessions' volumes with your own Kubernetes tools.

### Command names in a rollback

When you roll back or restore, use the old release's names in your commands:

| Old release | Name in these docs | Name to use |
| --- | --- | --- |
| 0.15.0 or earlier | `cma-server` Compose service | `cma-onprem` |
| 0.14.0 or earlier | `cma-server-admin` command | `cma-onprem-admin` |

For Kubernetes object names with `earlierNames: true`, see [Upgrade](./upgrade.md).

### Connection strings

The server starts only if: the host is named (string, service file, or `PGHOST`); one port or one per host; no `:` in the username; the password is only in the URL after the username, the `password` key, or `PGPASSWORD`; URL query values don't conflict with the rest; TLS uses `sslmode` (not `ssl`); `channel_binding=require` only with SCRAM passwords. From 0.17.0 or earlier, the migration needs a direct connection (not a transaction pooler), and control and listen URLs must reach the same database.

### Secrets earlier releases could expose

A secret that an earlier release exposed stays valid until you replace it. You can fix these cases before you upgrade:

| Case | What to do |
| --- | --- |
| You gave `cma-server-admin` an environment key in place of an ID | The key might be in the server log: search your logs for environment keys (`sk-ant-oat01-...`) and replace each one that you find |
| Your own worker has the server API key in an environment variable | Agents can read it. Remove it from the worker first, then replace the server API key and your environment keys |
| Your own workers use the `srt` sandboxing script | Sandbox code could read the environment key. Set up the script and its policy again from the documentation in the new archive, then replace the environment key |
| The egress gateway, with `environment_variable` credentials whose value contains `%25` or ends in `%2` | Sandbox code could read those values. Replace them **after** you upgrade every egress gateway |
| The sample server API key `<pick-a-strong-server-api-key>` (from 0.17.0 or earlier) | It's publicly known and the new release doesn't start with it. Follow the [official steps](https://platform.claude.com/docs/en/managed-agents/self-hosted/upgrade/special-cases#placeholder-key) on the running release while no session is running: they generate a key with `openssl rand -hex 32` and save the server logs before the restart erases them. Then revoke any environment key that you don't recognize, and check your agents and vault credentials for changes |

If you rotated the encryption key because it might have leaked, anyone with the earlier key and an old backup can still sign workers' tokens. Replace the signing key during the upgrade, right after you back up the database: make sure that every server has stopped (on Docker Compose, stay in the old Compose directory and run `docker compose stop cma-server`, or `cma-onprem` on 0.15.0 or earlier), then run `DELETE FROM store_config WHERE key = 'worker_token_key';` in your database. The new release creates another key when it starts. On Docker Compose:

```bash
echo "DELETE FROM store_config WHERE key = 'worker_token_key';" \
  | docker compose exec -T postgres sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
```

If you've already upgraded, first follow "Stop running work" in [Upgrade](./upgrade.md), then do the same and start the new release again.

## Notes

- Proxies, firewalls, and gateways (from 0.16.0 or earlier): mirror `/cma-onprem/` rules for `/cma-server/`; point the dispatcher's `ANTHROPIC_BASE_URL` at the final address (no redirects); don't add `cache_control`; allow the `anthropic-beta` header and `thinking.block_binding`. On Kubernetes, stop the dispatcher before changing its proxy or address, or it can delete session files.
- Custom headers (from 0.18.0): `_` in an `inference.headers` name is read as `-`; reserved or repeated names stop the server. The server forwards `tracestate`; unset `OTEL_LOGS_EXPORTER` unless you want the server log exported.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/upgrade/special-cases.md (fetched 2026-12-23).

## Related

- [Upgrade](./upgrade.md)
- [Roll back](./roll-back.md)

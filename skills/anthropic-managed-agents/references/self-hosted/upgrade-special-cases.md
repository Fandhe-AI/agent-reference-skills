<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/upgrade/special-cases / last verified: 2026-12-23 -->

# Upgrade special cases

## Signature / Usage

Extra steps for customized deployments and older releases. Upgrading from 0.15.0 or earlier with `earlierNames: true`, each sandbox values file that sets `egress.mode: gateway` must name the server's two Services:

```yaml
egress:
  gateway:
    serverService: cma-onprem
    serverEgressService: cma-onprem-egress
```

## Options / Props

| Case (applies to) | What to do |
| --- | --- |
| Separate migration database role | Set `migrate.grantTo` (Kubernetes) or `store.migrate_grant_to` (Compose) to the servers' role |
| Egress gateway, own sandbox image, or Files API on Kubernetes | Rebuild and push the gateway, custom, and `cma-filesync` images from the new archive |
| Agent identity on Compose | Copy the `agent-identity` directory with `cp -a` and repeat the `volumes:` edit |
| Autoscaled servers stopped for upgrade or rollback | Run `helm upgrade` with `--set server.autoscaling.enabled=false --set server.replicas=2`, then again without them |
| Volumes of deleted sessions (from 0.16.0 or earlier, Kubernetes) | Copy needed files before the upgrade; it can permanently delete them |
| Compose paths (from 0.15.0 or earlier) | `./bin` becomes `../bin`, service `cma-onprem` becomes `cma-server`, `/etc/cma-onprem/` and `/run/cma-onprem/` become `cma-server` |
| PgBouncer transaction mode | 0.20.0 needs 1.26+, but the old release can stall behind 1.26+: leave transaction mode before upgrading (direct connection or session mode; allow 29 connections per server on Compose, 58 on Kubernetes) |
| Own authorization service | 0.20.0 renames and splits actions: **old rules can silently grant more access**. Add the new names, review `list` patterns, change `auth.server/authorizer@v1` to `@v2`, and keep old names while you might roll back |
| Shared issuer such as Google or GitHub Actions (from 0.17.0 or earlier) | Restrict `roles` entries; outsiders can get valid tokens |
| `http://` issuer (from 0.17.0 or earlier) | Move to HTTPS keeping the entry `name` and subjects, and add the HTTPS URL to every deny rule that matches the issuer |
| Services that verify agent tokens (from 0.17.0 or earlier) | The `sub` format changes; match on `agent_id` (and `iss`). A new `nbf` claim appears |

### Connection strings

The server starts only if: the host is named (string, service file, or `PGHOST`); one port or one per host; no `:` in the username; the password is only in the URL after the username, the `password` key, or `PGPASSWORD`; URL query values don't conflict with the rest; TLS uses `sslmode` (not `ssl`); `channel_binding=require` only with SCRAM passwords. From 0.17.0 or earlier, the migration needs a direct connection (not a transaction pooler), and control and listen URLs must reach the same database.

### Secrets earlier releases could expose

Replace environment keys that appear in logs (`sk-ant-oat01-...`), a server API key left in a worker's environment, and keys readable through the `srt` sandboxing script. The sample key `<pick-a-strong-server-api-key>` is publicly known and the new release refuses it: generate one with `openssl rand -hex 32`, save the logs for review, and check for unfamiliar environment keys, agents, and vault credentials. If the encryption key might have leaked, delete the signing key after stopping every server:

```bash
echo "DELETE FROM store_config WHERE key = 'worker_token_key';" \
  | docker compose exec -T postgres sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
```

## Notes

- Proxies, firewalls, and gateways (from 0.16.0 or earlier): mirror `/cma-onprem/` rules for `/cma-server/`; point the dispatcher's `ANTHROPIC_BASE_URL` at the final address (no redirects); don't add `cache_control`; allow the `anthropic-beta` header and `thinking.block_binding`. On Kubernetes, stop the dispatcher before changing its proxy or address, or it can delete session files.
- Custom headers (from 0.18.0): `_` in an `inference.headers` name is read as `-`; reserved or repeated names stop the server. The server forwards `tracestate`; unset `OTEL_LOGS_EXPORTER` unless you want the server log exported.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/upgrade/special-cases.md (fetched 2026-12-23).

## Related

- [Upgrade](./upgrade.md)
- [Roll back](./roll-back.md)

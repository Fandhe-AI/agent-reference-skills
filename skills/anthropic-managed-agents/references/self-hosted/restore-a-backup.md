<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/restore-a-backup / last verified: 2026-12-23 -->

# Restore a backup

## Signature / Usage

Restore when a rollback's old release refuses the migrated database (you can also restore without changing releases). **A restore discards everything that clients have written since the backup started.** Stop clients and self-started workers, load the backup into a second database, then swap the names.

Before you begin you need the backup and its backup key, `age` 1.4.0 or later, the old release's archive and settings (with idle cleanup off), disk space for two databases, and, on Kubernetes, a database administrator login.

Kubernetes (create the second database as a database administrator, then load with a `pg_restore` of the server's major version):

```sql
CREATE DATABASE <database>_restored OWNER <role>;
```

```bash
age -d -i cma-backup.agekey cma_server-<old-version>.dump.age \
  | PGSSLMODE=require pg_restore -d '<connection-string-for-restored-database>' --no-owner --exit-on-error
```

Docker Compose: in the terminal that you use for every `docker compose` command of the restore, first unset the variables that Compose would pass to your server, and export `COMPOSE_FILE` and `COMPOSE_PROJECT_NAME` if your stack uses them:

```bash
unset ANTHROPIC_BASE_URL ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN
```

Then unset `CMA_SANDBOX_WORKSPACE_KEEP`, because a value in your terminal can turn idle cleanup back on and delete files:

```bash
unset CMA_SANDBOX_WORKSPACE_KEEP
```

Run `docker compose down` in the Compose directory where you last started the stack (after a failed redeploy, the old one), go to the old Compose directory, stay there for the rest of the restore, and run `docker compose up -d --wait postgres`. Then:

```bash
docker compose exec -T postgres sh -c 'psql -U "$POSTGRES_USER" -d postgres \
    -c "DROP DATABASE IF EXISTS ${POSTGRES_DB}_restored" -c "CREATE DATABASE ${POSTGRES_DB}_restored"' \
  && age -d -i cma-backup.agekey cma_server-<old-version>.dump.age \
  | docker compose exec -T postgres sh -c 'pg_restore -U "$POSTGRES_USER" -d "${POSTGRES_DB}_restored" --no-owner --exit-on-error'
```

On an error, fix the cause and load again (on Kubernetes, first run `DROP DATABASE <database>_restored;`).

## Options / Props

### Swap the databases

Stop the dispatcher, sandbox pods, and servers first, or sessions created since the backup can lose their files before you copy them. The current database stays on disk with `_upgraded` added to its name. Then run `ANALYZE`.

Kubernetes (as a database administrator, connected to `postgres`):

```sql
ALTER DATABASE <database> RENAME TO <database>_upgraded;
ALTER DATABASE <database>_restored RENAME TO <database>;
```

Docker Compose:

```bash
docker compose exec -T postgres sh -c 'psql -U "$POSTGRES_USER" -d postgres \
    -c "ALTER DATABASE $POSTGRES_DB RENAME TO ${POSTGRES_DB}_upgraded" \
    -c "ALTER DATABASE ${POSTGRES_DB}_restored RENAME TO $POSTGRES_DB"'
```

```bash
docker compose exec -T postgres sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -c ANALYZE'
```

### Before the old server starts

| Item | What to do |
| --- | --- |
| Credentials | The restored database holds the secrets as of the backup: revoke any you replaced or removed since, at the issuing service |
| Worker token key | If you replaced it since the backup, delete the restored one (`DELETE FROM store_config WHERE key = 'worker_token_key';`) |
| Encryption key rotated since | Set `CMA_STORE__CREDENTIALS_ENCRYPTION_KEY` to the newest key and `CMA_STORE__CREDENTIALS_ENCRYPTION_KEYS_RETIRING` to the key the server had at backup time |
| Scheduled deployments (backups from 0.20.0 or later) | Pause them all, or they run on the backup's schedules even if later archived, paused, or edited |
| Workflow runs (0.20.0 or later) | The server resumes runs that were open at backup time, so end those that must not continue (`cma-server sched` with no server running) |

```bash
docker compose exec -T postgres sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" \
    -c "UPDATE deployments SET paused = TRUE, next_run_at = NULL WHERE archived_at IS NULL AND NOT paused RETURNING id"'
```

### Start the old server

Start only the server, without its sandboxes. Kubernetes (from the old archive's top directory, deploy only the server chart; if the command fails although the servers are ready, see [Troubleshooting](./troubleshooting.md)):

```bash
helm upgrade cma-server kubernetes/server/chart --namespace cma-server -f cma-server-values.yaml --wait
```

Docker Compose (with `docker-compose.scale.yml`, add `lb` to the end):

```bash
docker compose up --build -d cma-server
```

### Redo later changes

Connect to your server from a second terminal (on Kubernetes, first port-forward `svc/$server 8400:8400`; on Docker Compose, don't run `docker compose` there). Then repeat the changes that you made after the backup, such as archiving agents again. Environment keys return to their backup state: revoked keys work again and newer keys are gone, so list and revoke:

```bash
echo "$ANTHROPIC_API_KEY" | ./cma-server-admin list-keys \
  -base-url http://127.0.0.1:8400 -env env_01595EKxaaTTGwwY3kyXdtbs \
  -key-file - -all
```

```bash
echo "$ANTHROPIC_API_KEY" | ./cma-server-admin revoke-key \
  -base-url http://127.0.0.1:8400 -env env_01595EKxaaTTGwwY3kyXdtbs \
  -key-id etok_01AbCdEfGhIjKlMnOpQrStUv -key-file -
```

### Copy workspace files

List the session volumes on Docker Compose (`docker volume ls --filter label=cma-server.workspace=true`) or the sandbox claims on Kubernetes, and copy each session's files to a `.tar`:

```bash
SANDBOX=<sandbox-name>
kubectl -n cma exec "$SANDBOX" -c worker -- tar -C /workspace -cf - . > "$SANDBOX.tar"
```

```bash
project=<project>
session=<session-id>
docker volume inspect "$project-ws-$session" >/dev/null &&
docker run --rm --pull never --user 0 --entrypoint tar \
  --mount "type=volume,source=$project-ws-$session,target=/workspace,readonly" \
  "$project-sandbox" -C /workspace -cf - . > "workspace-$session.tar"
```

Files in the `.tar` were written by an agent, so treat them as untrusted: unpack in an empty directory and don't run `git` there.

### Start the sandboxes

**Starting the sandboxes permanently deletes the `/workspace` files of sessions created since the backup, even with idle cleanup off.** Start any workers that you stopped, then the sandboxes. Kubernetes (from the old archive's top directory, for each environment):

```bash
helm upgrade cma kubernetes/chart --namespace cma -f cma-values.yaml --wait
```

Docker Compose (in your first terminal):

```bash
docker compose up --build -d
```

### Check the result and clean up

Start a session and run a command, and start your clients again only if it runs. The `_upgraded` database still holds what clients wrote between the backup and the restore. Deleting it is permanent, so wait until you're sure that you don't need those records.

Kubernetes (as a database administrator, connected to `postgres`):

```sql
DROP DATABASE <database>_upgraded;
```

Docker Compose (in the old Compose directory):

```bash
docker compose exec -T postgres sh -c 'psql -U "$POSTGRES_USER" -d postgres -c "DROP DATABASE ${POSTGRES_DB}_upgraded"'
```

## Notes

- A restore also lifts later agent pauses (including from risk detection) and can remove workload authorization grant credentials. See [Keep a pause through a database restore](./keep-a-pause-through-a-database-restore.md).
- Workspace files of sessions created since the backup and Files API outputs written after it are lost unless you copy or download them first; unfinished turns run again, so tool calls can repeat.
- After the restore, also check when it's safe to turn idle cleanup back on (see [Roll back](./roll-back.md)), ask creators to unpause schedules, and with the Files API run `cma-server files audit`.
- **Test a backup** by loading it into a second database and deleting that database afterward. Don't start a server on it: it would rerun unfinished turns, call your inference provider and MCP servers, and could delete stored files.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/restore-a-backup.md (fetched 2026-12-23).

## Related

- [Roll back](./roll-back.md)
- [Upgrade](./upgrade.md)
- [Troubleshooting](./troubleshooting.md)

<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/roll-back / last verified: 2026-12-23 -->

# Roll back an upgrade

## Signature / Usage

Roll back when an upgrade causes a problem you can't fix (if the upgrade itself failed, troubleshoot it first). You can't reverse a migration, so the method depends on whether the old release accepts the migrated database. If unsure, try a redeploy: a release that refuses the database leaves it unchanged.

| Method | Use when | Effect on your database |
| --- | --- | --- |
| **Redeploy** the old release | It accepts the migrated database | You keep every record |
| **Restore** your backup | It refuses the migrated database (log contains `cannot downgrade`) | You lose everything written since the backup started |

Before you redeploy, plan for an outage: stop your clients and let running sessions finish if they can, then stop any workers that you started yourself.

If the old release is 0.16.x or earlier, [copy the files that you need](./restore-a-backup.md) now, because sessions can lose them when it starts. You can recover the files only on Docker Compose.

Redeploy on Kubernetes (after stopping the dispatcher, sandbox pods, and servers):

```bash
server=$(kubectl -n cma-server get deployment -l anthropic.com/role=server -o jsonpath='{.items[*].metadata.name}')
echo "$server"
```

```bash
kubectl -n cma scale deployment cma-dispatcher --replicas=0
kubectl -n cma wait --for=delete pod -l anthropic.com/role=dispatcher \
  --field-selector=status.phase=Running --timeout=2m
kubectl -n cma delete pod -l anthropic.com/role=sandbox
```

```bash
kubectl -n cma-server scale deployment/$server --replicas=0
kubectl -n cma-server wait --for=delete pod -l anthropic.com/role=server --timeout=90s
```

```bash
helm upgrade cma-server kubernetes/server/chart --namespace cma-server -f cma-server-values.yaml --wait
```

```bash
helm upgrade cma kubernetes/chart --namespace cma -f cma-values.yaml --wait
```

Docker Compose: in the terminal where you run Compose commands, unset the variables that Compose would pass to your server (export `COMPOSE_FILE` and `COMPOSE_PROJECT_NAME` if your stack uses them), and unset `CMA_SANDBOX_WORKSPACE_KEEP`, because a value in your terminal overrides the `0` in `.env`:

```bash
unset ANTHROPIC_BASE_URL ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN
unset CMA_SANDBOX_WORKSPACE_KEEP
```

Let idle sandboxes save their memory store files: wait 1 minute longer than `CMA_SANDBOX_MAX_IDLE` in the new `.env` (by default, 2 minutes). Then, in the new Compose directory, stop the sandboxes and the rest of the stack:

```bash
docker compose stop sandbox
docker compose down
```

In the old Compose directory, start the stack:

```bash
docker compose up --build -d
```

## Options / Props

### Releases that refuse the database

| Release | Refuses after |
| --- | --- |
| 0.18.0 and earlier | An agent has started a dynamic workflow run (even a failed one), or all servers have had `skills.store` at the same time |
| 0.17.0 and earlier | Can refuse the `self-hosted-2026-12-01` beta: remove it from clients while they're stopped |

### Stop using what the old release lacks (while 0.20.0 still runs)

| Feature | Before rolling back |
| --- | --- |
| Advisors | Remove the session advisor from each agent |
| Long Claude Haiku 4.5 sessions (to 0.16.x or earlier) | Finish needed tasks; sessions over 200,000 tokens end at their next turn |
| `multiagent_20261001` | Change to `coordinator` (or remove `multiagent` if there are no subagents) |
| Async tools | Let sessions finish, then archive them |
| Files API | Let sessions finish, download outputs, stop sending `self-hosted-files-2026-12-09` |

### Turn idle cleanup back on later

While idle cleanup is off, idle sessions keep their files, so watch your disk space. Leave it off for as long as either of these applies:

- **You run 0.17.x or earlier:** wait until you upgrade again.
- **You recently restored a backup:** wait until your usual idle limit, such as 7 days, has passed since the restore.

**Days with cleanup off count as idle time.** Within minutes of applying the limit, you can lose the `/workspace` files of every session that's past it. When neither case applies, [copy the files that you want to keep](./restore-a-backup.md), then put your limit back:

- **Kubernetes:** in the running release's sandbox values files, set `dispatcher.retentionDays` to the values that you wrote down, and run the sandbox chart's `helm upgrade` for each environment from that release's archive.
- **Docker Compose:** set up the terminal as above (unset the three `ANTHROPIC_*` variables; export `COMPOSE_FILE` and `COMPOSE_PROJECT_NAME` if your stack uses them). In the running release's `.env`, set `CMA_SANDBOX_WORKSPACE_KEEP` to the value that you wrote down (if you added the line, delete it instead). Wait until no session is running, because the next command stops running sandboxes, then run `docker compose up --build -d` in that release's Compose directory.

## Notes

- With `0.16.x` or earlier, sessions the new release served can fail or end after the rollback and can lose `/workspace` files; on Docker Compose the volumes remain on disk and can be copied. Before upgrading again, copy the volumes of archived, deleted, or restore-lost sessions, because the upgrade deletes them.
- **Turn off idle cleanup first** (`dispatcher.retentionDays: 0`, or `CMA_SANDBOX_WORKSPACE_KEEP=0` in both `.env` files). Turning it back on counts the days it was off as idle time, so copy the files you need first.
- Put back the old values files, but repeat later security changes in them: current `auth.issuers`, removed access (roles, allowed hosts), replaced credentials, and the egress gateway if you turned it on. Carry over server memory limits and `limits.max_event_read_bytes` / `limits.max_model_request_bytes`.
- 0.18.0 and earlier ignore an environment's own host list and role permission changes (enforce them in your firewall or identity provider), and ask a custom authorization service about whole resources only. They can stall behind PgBouncer 1.26+ in transaction mode.
- GKE: return to 0.16.x or earlier only if the cluster is still on GKE 1.35. With Argo CD, turn off automated sync first. With workload authorization grants, read their rollback rules first.
- Scheduled deployments can stay, but they don't run until you upgrade again.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/roll-back.md (fetched 2026-12-23).

## Related

- [Restore a backup](./restore-a-backup.md)
- [Upgrade](./upgrade.md)
- [Troubleshooting](./troubleshooting.md)

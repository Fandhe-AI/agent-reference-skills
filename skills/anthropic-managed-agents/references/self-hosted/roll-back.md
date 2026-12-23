<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/roll-back / last verified: 2026-12-23 -->

# Roll back an upgrade

## Signature / Usage

Roll back when an upgrade causes a problem you can't fix. If the upgrade itself failed, [troubleshoot it](./troubleshooting.md) first, because you might be able to finish it. If you use workload authorization grants, read [their rollback rules](./workload-authorization-grants.md) before you continue: a rollback can lose their credentials or bring back access that you removed.

**Follow the sections below in order.** The commands under "Redeploy the old release" are safe only after the sections before them: skipping one can delete `/workspace` files, end sessions permanently, or give back access that you removed.

### 1. Choose how to roll back

You can't reverse a migration, so the method depends on whether the old release can run on the migrated database.

| Method | Use when | Effect on your database |
| --- | --- | --- |
| **Redeploy** the old release | It accepts the migrated database | You keep every record |
| **Restore** your backup | It refuses the migrated database | You lose everything written since the backup started |

If you aren't sure, try a redeploy: an old release that refuses the database leaves it unchanged, so you can still restore.

- **0.16.x or earlier (redeploy):** sessions that the new release served can fail or end after the rollback and can lose their `/workspace` files.
- **GKE (either method):** return to 0.16.x or earlier only if the cluster is still on GKE 1.35.
- **0.18.0 and earlier** refuse the database after an agent has started a dynamic workflow run, even one that failed (to prevent a first run, set `workflows.enabled` to `false` now), or after all of your servers have had `skills.store` at the same time, even if you removed it later.
- **0.17.0 and earlier** can refuse the `self-hosted-2026-12-01` beta: remove it from your clients while they're stopped.

Check the new archive's `CHANGELOG.md` for extra work to go back from each release, and add it to the next two sections, which both methods share.

### 2. Prepare the old release's files

If you've added settings since the upgrade, look up each one's rollback steps in the documentation in the new archive. You have to undo some, such as TLS for the egress gateway, while the new release still runs. Record what you undo.

The old server can't start with a setting from a later release, so go back to the files that it had before the upgrade:

- **Kubernetes:** save a copy of the new release's values files (repeating the upgrade overwrites them). Then put the old server values file and each old sandbox values file in the top directory of the old release's archive.
- **Docker Compose:** save a copy of `.env` and `compose.config.yaml` from the new Compose directory (repeating the upgrade overwrites them, and they might hold your only copy of a secret). Then open the same two files in the old Compose directory, where the stack ran before the upgrade.

Repeat these later changes in the old files:

| Change | What to do in the old files |
| --- | --- |
| Sign-in issuers | Replace `auth.issuers` with its current value; otherwise one person might be able to pass as another |
| Removed access | Remove any access that the new files don't allow, such as a group's role or an allowed host |
| Replaced credentials | Update each credential that you replaced during or after the upgrade |
| Egress gateway | If you turned it on after the upgrade, turn it on here too; otherwise sandboxes get their earlier network access back |
| Server memory | Repeat any memory limit that your server has now, in `server.resources.limits.memory` (Kubernetes) or on the server's service in the old `docker-compose.yml`. A session that has outgrown the old release's limits ends permanently at its next turn |
| Session size | Copy `limits.max_event_read_bytes` or `limits.max_model_request_bytes` if you raised it. Skip this for 0.16.x or earlier, which doesn't start with either setting |

0.18.0 and earlier can also need changes outside those files:

- **Access limits:** they ignore an environment's own list of hosts and any changes to what a role may do. Enforce those limits in your firewall or identity provider.
- **Your own authorization service:** they ask about a whole resource, such as a memory store, and never about its parts. If your rules deny only a part, deny the whole resource before you roll back.
- **PgBouncer:** they can stall behind PgBouncer 1.26 or later in transaction mode, so leave transaction mode (see [Upgrade special cases](./upgrade-special-cases.md)).

### 3. Turn off idle cleanup

Idle cleanup deletes a session's `/workspace` files after the session has been idle for a set time. On 0.17.x or earlier and after any restore, it can delete files that you still need. **Turn it off for every rollback**, because a redeploy can end in a restore, and change both releases' files so that it stays off whichever release you start.

- **Kubernetes:** write down any `dispatcher.retentionDays` value in the new sandbox values files. Then change it to `0` in each old and new file that sets it.
- **Docker Compose:** write down any `CMA_SANDBOX_WORKSPACE_KEEP` value in the new `.env`. Then set `CMA_SANDBOX_WORKSPACE_KEEP=0` in both `.env` files, which is safe on a release without idle cleanup. Add the line if it's missing, because the default limit is 7 days.

**If you're restoring, stop here and continue with [Restore a backup](./restore-a-backup.md).** If you're redeploying, go on.

### 4. Stop using what the old release lacks

If you've used any of these on 0.20.0, make the change while that release is still running:

| Feature | Before you roll back |
| --- | --- |
| Advisors | Remove the session advisor from each agent that has one, or the old release can't start sessions for those agents |
| Long Claude Haiku 4.5 sessions | Before 0.16.x or earlier, finish any task that you need from them. There, one with more than 200,000 tokens of history ends permanently at its next turn |
| The `multiagent_20261001` type | Change the agent's `multiagent` type to `coordinator` (or remove `multiagent` if it has no subagents), or the old release refuses its sessions or drops its subagents |
| Async tools | Let each session that uses them finish and then archive it; its turns can fail on the old release |
| Files API | Stop giving agents work, let sessions finish, and [download the outputs](./files.md) that you need, because the old release can't serve them. Then have clients stop sending the `self-hosted-files-2026-12-09` beta |

You can leave scheduled deployments as they are, but they don't run until you upgrade again.

### 5. Redeploy the old release

Plan for an outage. Stop your clients and let running sessions finish if they can. Then stop any workers that you started yourself.

If the old release is 0.16.x or earlier, copy the files that you need now (see "Copy workspace files" in [Restore a backup](./restore-a-backup.md)), because sessions can lose them when it starts. You can recover the files afterward only on Docker Compose. For 0.15.0 or earlier, use its earlier names in the commands below (see [Upgrade special cases](./upgrade-special-cases.md)).

#### Kubernetes

First, set `server.resources.limits.memory` in the old server values file to the limit that you run now, which is `6Gi` unless you changed it. With the old chart's 4 GiB limit, a session that has a thread larger than 512 MiB ends permanently.

If a tool such as Argo CD manages your deployment, turn off its automated sync, or it can undo your changes and restart what you stop. Leave it off until everything runs again and the tool's source matches what you deployed.

Set `$server` to the name of your server's Deployment. If the output is empty, check that `kubectl` points to the right cluster:

```bash
server=$(kubectl -n cma-server get deployment -l anthropic.com/role=server -o jsonpath='{.items[*].metadata.name}')
echo "$server"
```

1. Stop the dispatcher and end the sandbox pods, for each environment with its namespace after `-n`:

   ```bash
   kubectl -n cma scale deployment cma-dispatcher --replicas=0
   kubectl -n cma wait --for=delete pod -l anthropic.com/role=dispatcher \
     --field-selector=status.phase=Running --timeout=2m
   kubectl -n cma delete pod -l anthropic.com/role=sandbox
   ```

2. Stop your servers:

   ```bash
   kubectl -n cma-server scale deployment/$server --replicas=0
   kubectl -n cma-server wait --for=delete pod -l anthropic.com/role=server --timeout=90s
   ```

3. In a second terminal, deploy the server chart from the old archive's top directory. With autoscaling, the usual `helm upgrade` doesn't start stopped servers: follow the two steps for autoscaled servers in [Upgrade special cases](./upgrade-special-cases.md).

   ```bash
   helm upgrade cma-server kubernetes/server/chart --namespace cma-server -f cma-server-values.yaml --wait
   ```

4. While Helm waits, read the migration log in your first terminal. A failed migration's log disappears, so repeat step 3 if you miss it.

   ```bash
   kubectl -n cma-server logs job/$server-migrate
   ```

   The right log shows the old release's number after `binary:`. If you see the new release's, run the command again. **If the log contains `cannot downgrade`, wait for Helm to fail, skip the rest of this page, and [restore the backup](./restore-a-backup.md).**

5. Only after Helm succeeds, deploy the sandbox chart in the second terminal, for each environment with its own Helm release name, namespace, and sandbox values file:

   ```bash
   helm upgrade cma kubernetes/chart --namespace cma -f cma-values.yaml --wait
   ```

#### Docker Compose

In the terminal where you run Compose commands, unset the variables that Compose would pass to your server. If your stack uses extra Compose files, list every file in `COMPOSE_FILE` (including `docker-compose.yml` and any `docker-compose.override.yml`), and export a custom project name as `COMPOSE_PROJECT_NAME`.

```bash
unset ANTHROPIC_BASE_URL ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN
```

1. Unset the cleanup limit, because a value in your terminal overrides the `0` in `.env`:

   ```bash
   unset CMA_SANDBOX_WORKSPACE_KEEP
   ```

2. Let idle sandboxes save their memory store files: wait 1 minute longer than `CMA_SANDBOX_MAX_IDLE` in the new `.env` (by default, 2 minutes).
3. In the new Compose directory, stop the sandboxes and then the rest of the stack:

   ```bash
   docker compose stop sandbox
   docker compose down
   ```

4. In the old Compose directory, start the stack. The command waits until the server is ready.

   ```bash
   docker compose up --build -d
   ```

   If it fails, run `docker compose logs`. **If the log contains `cannot downgrade`, stop here and [restore the backup](./restore-a-backup.md).**

### 6. Check the result

Restart any port-forward and any workers that you stopped. Then start a session and ask the agent to run a command. Start your clients again only if the command runs. If this check or an earlier step fails, see [Troubleshooting](./troubleshooting.md).

### 7. Turn idle cleanup back on later

While idle cleanup is off, idle sessions keep their files, so watch your disk space. Leave it off for as long as either of these applies:

- **You run 0.17.x or earlier:** wait until you upgrade again.
- **You recently restored a backup:** wait until your usual idle limit, such as 7 days, has passed since the restore.

**Days with cleanup off count as idle time.** Within minutes of applying the limit, you can lose the `/workspace` files of every session that's past it. When neither case applies, copy the files that you want to keep (see [Restore a backup](./restore-a-backup.md)), then put your limit back:

- **Kubernetes:** in the running release's sandbox values files, set `dispatcher.retentionDays` to the values that you wrote down, and run the sandbox chart's `helm upgrade` for each environment from that release's archive.
- **Docker Compose:** set up the terminal as in section 5. In the running release's `.env`, set `CMA_SANDBOX_WORKSPACE_KEEP` to the value that you wrote down (if you added the line, delete it instead). Wait until no session is running, because the next command stops running sandboxes, then run `docker compose up --build -d` in that release's Compose directory.

## Notes

- **Recover files on Docker Compose:** 0.16.x and earlier don't mount session volumes, so earlier files are missing from `/workspace` and new ones last only until the sandbox stops. The volumes are still on disk, so you can copy the files. **Before you upgrade again, copy the volumes of sessions that were archived, deleted, or lost in a restore**, because the upgrade deletes those volumes even with idle cleanup off. For other sessions, upgrading again returns the files as they were before the rollback.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/roll-back.md (fetched 2026-12-23).

## Related

- [Restore a backup](./restore-a-backup.md)
- [Upgrade](./upgrade.md)
- [Upgrade special cases](./upgrade-special-cases.md)
- [Troubleshooting](./troubleshooting.md)

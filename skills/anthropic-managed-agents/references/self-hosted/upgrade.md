<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/upgrade / last verified: 2026-12-23 -->

# Upgrade self-hosted Claude Managed Agents

How to upgrade a self-hosted deployment on Kubernetes or Docker Compose to 0.20.0 and back up the database. If the new release does not work, see [Roll back](./roll-back.md) and [Restore a backup](./restore-a-backup.md). Upgrade if you run a release earlier than 0.20.0 (your release number is in the archive name; you don't need to install the releases in between) and plan a maintenance window.

## Signature / Usage

Follow the steps in this order: prepare the new release, make the changes for your release, stop running work, back up the database, start the new release, and check the result. A patch release (only the third number changes) has no migration: you can skip the "From" changes and the backup, and on Kubernetes you can leave your servers running.

You need the new release's archive, `age` 1.4.0 or later, and, on Kubernetes, `pg_dump` of the same major version as your database server (16 or later).

### Prepare the new release

Do this before the maintenance window, and keep the old archive, images, and settings for a rollback.

Kubernetes: extract the new archive; build and push the images, tagged with its release number (leave the old sandbox image in your registry, because some existing sessions keep using it); copy `cma-server-values.yaml` and each sandbox values file to the new archive's top directory; set `release: 0.20.0` at the top level of every copy, or `helm upgrade` fails; and point any `image.tag`, `image.reference`, or `image.references` at the new images, or the old images keep running even if Helm reports success.

Docker Compose: run `unset ANTHROPIC_BASE_URL ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN` (Compose passes them to your server), export `COMPOSE_FILE` (listing every file) and `COMPOSE_PROJECT_NAME` if your stack uses them, put the new archive in a permanent directory, and run `umask 022` if your umask is stricter. With the old stack running, run this in its Compose directory:

```bash
releases="<directory>"
tar -xzf "$releases/<archive>.tar.gz" -C "$releases" &&
sh "$releases/<archive>/compose/keep-names.sh" && cp .env compose.config.yaml "$releases/<archive>/compose/"
```

`keep-names.sh` records your database and volume names in `.env` so that the new stack finds your data. Also copy any files you added to the old Compose directory, and repeat your edits to shipped files in the new ones.

### Make the changes for your release

Start with "From 0.18.0" and stop after the section for your release. Unless an item says otherwise, act before the maintenance window and edit only the new release's files: the old release doesn't start with a setting that it doesn't support.

#### From 0.18.0

**Dynamic workflows are on by default in 0.20.0.** After the first workflow run, you can roll back only by restoring a backup, which loses later writes. Set `workflows.enabled` to `false` until you're sure that you'll keep 0.20.0.

Check these security risks:

| Risk | What to do |
|-----------|--------|
| An impostor host can collect your database password | Check that every connection string that uses a password has `sslmode=verify-full` or `require_auth=scram-sha-256`. The second works only if your database and any pooler support SCRAM authentication. The Compose stack's own string needs no change |
| Earlier releases could expose secrets | Check which secrets to replace: "Secrets earlier releases could expose" in [Upgrade special cases](./upgrade-special-cases.md) |
| On Kubernetes, sandboxes might be able to send data out in pings | Some network plugins let pings bypass network policies, so [check that pings are blocked](https://platform.claude.com/docs/en/managed-agents/self-hosted/kubernetes#check-pings) |

Requests, clients, and cost:

| What changed in 0.20.0 | What to do |
|-----------|--------|
| `web_fetch` refuses some URLs | Send URLs that come from elsewhere (such as a system prompt) in a user message |
| Skill names must be unique across an agent and its subagents | Remove or rename one, or you can't create a session |
| A request can send at most 50 events | Split larger batches (`400`) |
| Removing an MCP server from a session takes two changes | Remove the server and its toolset in the same update; otherwise the update returns a `400` and the agent keeps its access |
| Four routes under `/cma-server/` need another beta (`sessions/{id}/sandbox`, `sessions/{id}/egress`, `environments/{id}/sandbox_options`, `admin/model_requests/{message_id}`) | Add `self-hosted-2026-12-01` to the `anthropic-beta` header of each such request, not to your client's defaults. From 0.17.0 or earlier, add it after the upgrade |
| The old admin CLI's `find-message` command fails | Use `cma-server-admin` from the new archive |
| A repeated answer to a tool call might get no idle event | Don't wait for `session.status_idle` after you approve, deny, or send a result for a call that's already closed |
| Each `web_fetch` call makes an extra model request | Your inference provider bills it |
| Each model request can carry up to 256 KiB more of MCP tools' input schemas | Enable only the MCP tools that an agent needs; a request that overflows the context window ends the session |
| A workflow run can start up to 1,000 agents, and an agent of type `multiagent_20261001` can start a run without being asked | If you leave workflows on, limit what a run spends (see [Dynamic workflows](./dynamic-workflows.md)) |
| A turn that calls sandbox or custom tools doesn't stop at 500 model replies | Give every unattended session a [session budget](../sessions/budgets.md) |

Depending on your setup:

| If you have | What to do |
|-----------|--------|
| PgBouncer in transaction mode, including Azure's built-in one | Change how your servers connect **before** you upgrade, or sessions can end permanently (see [special cases](./upgrade-special-cases.md)) |
| Connection strings that you wrote | Check them for forms that stop your server from starting (see [special cases](./upgrade-special-cases.md)) |
| Your own authorization service | Update its rules and your settings, or your server doesn't start or the rules allow more than you intend (see [special cases](./upgrade-special-cases.md)) |
| A service that trusts session metadata in headers or agent tokens | Keep the `developer` role only for people that you trust: a `developer` can set that metadata to pose as someone else |
| Vaults or credentials archived before 0.20.0 | Delete them before or after the upgrade, or their secrets can stay in your database or secret manager |
| Sessions with Git repositories | Check who can commit, because 0.20.0 tells agents to follow the skills in a repository's `.claude/skills` |
| Sandbox code that uses the egress gateway | Write hostnames in lowercase, or its requests can be refused |
| `inference.headers`, exported traces, or `OTEL_LOGS_EXPORTER` | Check your headers and telemetry (see [special cases](./upgrade-special-cases.md)) |
| Plans to keep skills in a bucket with `skills.store` | Wait until you're sure that you'll keep 0.20.0: after your servers run with it, 0.18.0 and earlier don't start on your database |
| Kubernetes with an egress gateway whose certificate authority isn't self-signed | If a tool such as cert-manager writes the certificate, remove that certificate from the tool permanently. After you stop the sandbox pods in "Stop running work", [renew the certificate](https://platform.claude.com/docs/en/managed-agents/self-hosted/agent-identity#renew-the-certificate); otherwise the egress gateway doesn't start |
| Kubernetes with a quota or policy that caps memory | Allow 6 GiB for each server, or it doesn't start. To keep the old limits on memory and session size, set `server.resources.limits.memory` to `4Gi` |
| A GKE cluster or sandbox chart that still uses `v1alpha1` | [Hold cluster upgrades](https://platform.claude.com/docs/en/managed-agents/self-hosted/kubernetes#hold-upgrades), which can break sandboxes, and rehearse the steps for your GKE version |
| GKE 1.36.3-gke.1767000 or later | Use Helm 3, or Helm 4.1.1 or later: the sandbox chart can refuse Helm 4.0.0 through 4.1.0 |

#### From 0.17.0 or earlier

**On Kubernetes, 0.17.0 and earlier can delete files that a session still needs if `dispatcher.retentionDays` is more than `0`.** Before you upgrade, set it to `0` and apply the change to the old release, through Argo CD or a similar tool if you use one. If you've paused an agent on Kubernetes, keep `dispatcher.retentionDays` at `0` until that agent's sessions have run again.

#### From 0.16.0 or earlier

**On Kubernetes, the upgrade can permanently delete the `/workspace` volumes of sessions that were deleted or lost in a restore.** While the old release still runs, copy any files that you need (see [Upgrade special cases](./upgrade-special-cases.md)).

**These two sections hold only the data-loss warnings.** From 0.17.0 or earlier, more changes are required (for example, the server refuses an `issuer_url` or a secret manager address that starts with `http://`), so also follow each "From" section down to your release on the [official page](https://platform.claude.com/docs/en/managed-agents/self-hosted/upgrade#make-the-changes-for-your-release).

### Stop running work

The maintenance window starts here. Stop sandboxes while the server is still running, or they lose any memory store files that they haven't saved.

Steps 1 and 2 apply to both platforms; then follow steps 3 and 4 for yours.

1. Stop your clients from sending messages. In a second terminal that points to your server, run `ant beta:sessions list --status running` until no session is running; interrupt the agent if a session doesn't finish.
2. Gracefully stop each session of any worker that you run outside the sandbox chart or stack, sending the requests to your server, and wait until no work item is `stopping`.

Kubernetes (with Argo CD or a similar tool, turn off automated sync first and leave it off until everything runs again and its source matches what you deployed): set `$server` to the name of your server's Deployment before you start. If the output is empty, check that `kubectl` points to the right cluster:

```bash
server=$(kubectl -n cma-server get deployment -l anthropic.com/role=server -o jsonpath='{.items[*].metadata.name}')
echo "$server"
```

3. Stop the dispatcher and end the sandbox pods, for each environment with its namespace after `-n`:

```bash
kubectl -n cma scale deployment cma-dispatcher --replicas=0
kubectl -n cma wait --for=delete pod -l anthropic.com/role=dispatcher \
  --field-selector=status.phase=Running --timeout=2m
kubectl -n cma delete pod -l anthropic.com/role=sandbox
```

4. Stop your servers:

```bash
kubectl -n cma-server scale deployment/$server --replicas=0
kubectl -n cma-server wait --for=delete pod -l anthropic.com/role=server --timeout=90s
```

Docker Compose (in a terminal set up as above):

3. Let idle sandboxes save their memory store files: wait 1 minute longer than `CMA_SANDBOX_MAX_IDLE` in the old `.env` (by default, 2 minutes).
4. In the old Compose directory, stop the sandboxes (add `cma-egress` if you use the egress gateway). Leave the rest of the stack running, because the backup needs its database.

```bash
docker compose stop sandbox
```

### Back up the database

Create an age key pair once (keep the private key away from backups; the dump holds every conversation in plain text):

```bash
age-keygen -o cma-backup.agekey
age-keygen -y cma-backup.agekey > cma-backup.agepub
```

Use an unused file name, because `age` overwrites existing files. If either command prints an error, the file left behind is not a backup.

Kubernetes (take the connection string from `migrate.database.url`, or `database.url`, in the server values file, without any password):

```bash
set -o pipefail
PGSSLMODE=require pg_dump -d '<connection-string>' -Fc \
  | age -r "$(cat cma-backup.agepub)" -o cma_server-<old-version>.dump.age
```

Docker Compose (in the old Compose directory):

```bash
set -o pipefail
docker compose exec -T postgres sh -c 'pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" -Fc' \
  | age -r "$(cat cma-backup.agepub)" -o cma_server-<old-version>.dump.age
```

If you ever rotated the encryption key because it might have leaked, replace the signing key now, before you start the new release (see "Secrets earlier releases could expose" in [Upgrade special cases](./upgrade-special-cases.md)).

### Start the new release

The new release migrates the database and then starts the server.

Kubernetes: check that `pg_stat_activity` shows no long-running query or transaction, then, from the new archive's top directory, upgrade the server chart (add `--timeout 30m` for a database larger than a few gigabytes). With autoscaling, the usual `helm upgrade` doesn't start stopped servers: follow the two steps for autoscaled servers in [Upgrade special cases](./upgrade-special-cases.md).

```bash
helm upgrade cma-server kubernetes/server/chart --namespace cma-server -f cma-server-values.yaml --wait
```

After that command succeeds, upgrade the sandbox chart, which starts the dispatcher again. On GKE 1.36.3-gke.1767000 or later with sandboxes on the `v1alpha1` API, follow the [steps for your GKE version](https://platform.claude.com/docs/en/managed-agents/self-hosted/kubernetes#choose-your-path) instead. On any other cluster, run this command for each environment with its Helm release name, namespace, and sandbox values file:

```bash
helm upgrade cma kubernetes/chart --namespace cma -f cma-values.yaml --wait
```

Docker Compose: from the old Compose directory, check that the new `.env` exists and stop the old stack, then start the new one. `<new-directory>` is the full path of the new archive's `compose` directory. Never add `-v` to `docker compose down`, because it deletes your database.

```bash
ls "<new-directory>/.env" && docker compose down
```

```bash
cd "<new-directory>" && docker compose up --build -d
```

### Check the result

Start a session and ask the agent to run a command. If the command runs, your clients can send messages again. Then finish any changes that had to wait for the upgrade, such as replacing exposed secrets. If the new release doesn't start, see [Troubleshooting](./troubleshooting.md); if you can't fix the cause, [roll back](./roll-back.md).

## Options / Props

### If the upgrade fails

| Log shows | Meaning | Action |
|-----------|---------|--------|
| `refusing to migrate: servers of another release are still running against this database` | Upgrade needs every server stopped first; migration changed nothing | Stop every server and run `helm upgrade` again; if a server did not shut down cleanly wait 20 seconds first |
| `cannot downgrade` (deploying the old release again) | Old release cannot run on the changed schema | Restore the backup |
| Another migration error | No rollback needed; on Kubernetes the servers stay as they were until the migration succeeds | Fix the cause and rerun `helm upgrade` or `docker compose up --build -d` |

### `earlierNames` and object names

| Deployment name | Line in `cma-server-values.yaml` |
|-----------------|----------------------------------|
| `cma-onprem` | `earlierNames: true` |
| `cma-server` | `earlierNames: false` |

| Object | Name on these pages | Name with `earlierNames: true` |
|--------|---------------------|--------------------------------|
| The server's Deployment and Service | `cma-server` | `cma-onprem` |
| The migration Job | `cma-server-migrate` | `cma-onprem-migrate` |
| The Job of each environment | `cma-server-environment-<name>` | `cma-onprem-environment-<name>` |
| The Secret with the database password | `cma-server-db` | `cma-onprem-db` |
| The Secret with the inference provider's credential | `cma-server-upstream` | `cma-onprem-upstream` |
| The Secret with the server API key and the encryption key | `cma-server-keys` | `cma-onprem-server` |

## Notes

- This is the self-hosted Claude Managed Agents server (you host the whole service). It is not a `self_hosted` environment / self-hosted sandbox (see `../environments/self-hosted-sandboxes.md` and the `../environments/self-hosted-sandboxes*.md` pages): there Anthropic hosts the service and you host only the tool-execution worker.
- Access to self-hosted Claude Managed Agents requires contacting your Anthropic account team.
- For less common changes, read each later release's entry in the new archive's `CHANGELOG.md`, and look for security fixes that call for replacing keys. Use the upgrade procedure on this page in place of the changelog's.
- Kubernetes: if you use the egress gateway, your own sandbox image, the Files API, or a separate database role for migrations, follow the matching rows in [Upgrade special cases](./upgrade-special-cases.md) while you prepare the new release. Clients following an event stream on a replaced server must reconnect.
- Docker Compose: `docker compose down` keeps the database. The `migrate` container updates the schema before the server starts. The old and new directories control the same stack, so `docker compose down -v` in either one deletes your database.
- Diagnosis: Kubernetes migration failure: `helm upgrade` waits a few minutes while the Job retries; read `kubectl -n cma-server logs job/$server-migrate` in a second terminal (the log is deleted when the Job stops retrying). Compose: `docker compose logs`. If migration succeeds but servers do not become ready: `kubectl -n cma-server logs -l anthropic.com/role=server --prefix --tail=20` or `docker compose logs cma-server`; a line containing `has invalid keys` names a setting under `server.config` the new release rejects. Fix and rerun before considering a restore.
- Settings and paths to check before upgrading: (1) if the settings file has no `web_tools` section or sets no keys, `web_search` and `web_fetch` are off after upgrade (an agent whose toolset turns either on cannot start a session); (2) on Kubernetes each sandbox values file must set `egress.mode` (add `mode: publicInternet` under `egress` to keep public internet access; without it the chart default `closed` makes `helm upgrade` fail with `egress.mode is closed and egress.closed.hosts is empty`); (3) `sandbox.idleTimeout`: unset, a session's pod goes away about 5 minutes after the turn ends (files in `/workspace` stay by default); add `idleTimeout: 30m` under `sandbox` for 30 minutes; (4) delete `inference.attribution` and `CMA_INFERENCE__ATTRIBUTION` if present, because the new release's server does not start if either is set; (5) with the Claude API as inference provider, each model call carries the IDs of its session, agent, and environment.
- `earlierNames` must be in `cma-server-values.yaml` (find the Deployment name with `kubectl -n cma-server get deployment -l anthropic.com/role=server`); keep it for every later upgrade, otherwise the server chart's `helm upgrade` errors naming `earlierNames` and changes nothing. The namespace is always `cma-server` and the image `cma-server-image`. Sandbox values files with `egress.mode: gateway` must name the server's two Services under `egress.gateway`.
- Docker Compose layout: if the old release has no `compose` directory, its `docker-compose.yml` was at the archive top beside `bin`; in your own Compose files change paths such as `./bin` to `../bin` and rename the `cma-onprem` service to `cma-server`. Change paths under `/etc/cma-onprem/` or `/run/cma-onprem/` to `/etc/cma-server/` or `/run/cma-server/` (in `volumes:` lines only the part after the first colon).
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/upgrade.md (fetched 2026-12-23).

## Related

- [Upgrade special cases](./upgrade-special-cases.md)
- [Roll back](./roll-back.md)
- [Restore a backup](./restore-a-backup.md)
- [Kubernetes](./kubernetes.md)
- [Call the API](./call-the-api.md)
- [Configuration reference](./configuration-reference.md)
- [Differences](./differences.md)
- [Agent identity and credentials](./agent-identity.md)
- [Data and access](./data-and-access.md)
- [Self-hosted sandboxes](../environments/self-hosted-sandboxes.md)

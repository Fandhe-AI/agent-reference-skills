<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/keep-a-pause-through-a-database-restore / last verified: 2026-12-10 -->

# Keep a pause through a database restore

A database restore undoes each pause, forced stop, archive, and delete that came after the backup. These steps restore the backup and pause the agents again before any sandbox starts. Covers the same releases as the pause page.

## Signature / Usage

The official page has no code example. Snippet taken from https://platform.claude.com/docs/en/managed-agents/self-hosted/pause-an-agent (the pause request you repeat in step 5, as an administrator):

```bash
curl "$ANTHROPIC_BASE_URL/v1/agents/agent_local_011CYm1BLqPXpQRk5khsSXrs/pause" \
  -sS \
  --fail-with-body \
  -X POST \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01"
```

## Options / Props

Before you begin: an administrator's credential and a terminal, set up as for `./pause-an-agent.md`.

| # | Step | Detail |
|---|------|--------|
| 1 | Stop what starts work, and list the paused agents | Before the restore, stop your own workers, the applications that call the server, and what starts sandboxes: on Docker Compose stop the `sandbox` service; on Kubernetes scale each `cma-dispatcher` Deployment to 0. Pods keep running, so stop each sandbox you suspect. Last, as an administrator read every page of `GET /v1/agents?include_archived=true` and note each agent that has a `status`. If no server runs, first start the new release's servers as in step 4; if they cannot start, read the list in step 5 |
| 2 | Revoke credentials that cannot wait | If the agent must not use a vault credential even for a few minutes, revoke it at the service that issued it. Unfinished turns can restart as soon as the servers start, with their model and MCP calls |
| 3 | Restore the backup | Follow the restore steps (see `./restore-a-backup.md`) until the step that starts the old release. On Kubernetes, read the agent list again just before you stop the servers. Do not run the start commands yet, because they also start sandboxes |
| 4 | Start only the servers | Docker Compose: if you replaced the server API key, first set `CMA_SERVER__API_KEY` to the new key in the `.env` of the release you start (otherwise the old key works again), then start the `cma-server` service, not the whole stack. Compose passes `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, and `ANTHROPIC_BASE_URL` to that service, so use a terminal where they are not set; export `COMPOSE_FILE` there too if you did for the stack; with `docker-compose.scale.yml` also start its load balancer `lb`. Kubernetes: run `helm upgrade` only on the server chart; skip the sandbox-chart command even where the Upgrade page says to run it. If `helm upgrade` fails although the servers are ready, fix that first (see `./troubleshooting.md`) |
| 5 | Pause agents again | As an administrator, pause each agent you noted in step 1. If you could not read the list, read it now and note each agent with a `status`; the list lacks pauses made after the backup, so pause every agent, including archived ones, and later unpause one you did not note only if sure it was not paused before the restore. Then repeat each forced stop, revoke keys again (see "Redo later changes" in `./restore-a-backup.md`), archive each session that ended after the backup, and delete again each one you deleted. A `running` session refuses both, and an `idle` one with a queued message can refuse the archive: pause its agent and retry when the agent is `paused` (interrupting instead can make the agent answer a queued message again). If you read the list in step 1 and did not note or archive that agent, unpause it after the last archive and delete. Do not start applications or workers before step 8 |
| 6 | Copy files | Copy the `/workspace` files of the sessions you just archived and of sessions newer than the backup; they lose those files after sandboxes start |
| 7 | Protect the volumes | Note your usual `CMA_SANDBOX_WORKSPACE_KEEP` in `.env` or `dispatcher.retentionDays` in each sandbox values file, if set. If rolling back, the old release's files can lack it or hold an older value, so read it in the newer release's `.env`, or run `helm get values <release> --namespace <namespace>` for each sandbox-chart release. If you read a temporary `0` (pause, rollback, or restore), note the value from before that. If you cannot find it, note `0` unless sure nobody set one. Then set the value to `0` in the files of the release you start, even if they lack the line, or idle sessions can lose `/workspace` at the start. A value exported in a terminal overrides `.env`: note that one instead and unset it in the terminal of step 4 |
| 8 | Start everything else | Start applications and workers, and start sandboxes so the value applies. Docker Compose: `docker compose up --build -d` from the terminal of step 4 (`docker compose start` keeps the old value). Kubernetes: `helm upgrade` on each sandbox-chart release, which starts its dispatcher; if it stops on a conflict over `.spec.replicas` alone, rerun with `--force-conflicts`; do not scale the dispatcher up first and do not use `helm rollback`, which can raise the value again |
| 9 | Finish the restore | Return to the restore steps and continue with "Check the result and clean up" in `./restore-a-backup.md`, which covers deleting the `_upgraded` database |
| 10 | Set the value back later | Only after your usual limit has passed since the restore (on 0.17.x or earlier, also wait until you upgrade); sessions idle for longer then lose `/workspace`, so first reset the idle time of those you unpaused. In the files of the release running then, set each value noted in step 7; where you noted none, remove the setting from `.env` so the default applies (on Kubernetes `0` is the default, so leave it). Docker Compose: applying the value stops running sandboxes; work in that release's Compose directory in a terminal where `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_BASE_URL`, and `CMA_SANDBOX_WORKSPACE_KEEP` are not set (export `COMPOSE_FILE` if you did for the stack), then `docker compose up --build -d`. Kubernetes: from the top directory of that release's archive, `helm upgrade` the sandbox chart with that release's values files, as in step 8 |

## Notes

- Access to self-hosted Claude Managed Agents is requested through your Anthropic account team. Self-hosted servers only.
- A database restore undoes each pause that came after the backup (source intro); see `./pause-an-agent.md` for what a pause does and doesn't stop.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/keep-a-pause-through-a-database-restore.md (fetched 2026-12-10)

## Related

- [Pause an agent](./pause-an-agent.md)
- [Stop a sandbox](./stop-a-sandbox.md)
- [Upgrade](./upgrade.md)
- [Kubernetes](./kubernetes.md)

<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/dynamic-workflows / last verified: 2026-12-23 -->

# Dynamic workflows on your server

With dynamic workflows (beta), an agent takes on a large task by writing a script that starts many agents and combines their results. Your server runs the script in the background as a workflow run. They are **on by default**: an agent with the `multiagent_20261001` type has workflows unless its definition turns them off, and it can start a run without being asked.

## Signature / Usage

Turn them off for the whole server in the settings file (not `.env`), then apply the change:

```yaml
workflows:
  enabled: false
```

To check the result, create an agent with this multiagent configuration; the server returns `400` with `this server runs no workflows`:

```json
{ "type": "multiagent_20261001", "workflows": { "type": "enabled" } }
```

## Options / Props

| Need | What to do |
| --- | --- |
| Limit cost | Set a session budget on each session whose agent has workflows |
| Smaller overrun | Lower `workflows.max_live_threads_per_run` (each new run) and `workflows.max_live_threads` (all of a session's runs) |
| Smaller runs | Lower `workflows.max_agents_per_run` |
| List open runs, end runs | `cma-server sched ... runs`, then `end-run <session-id> <run-id>` or `end-run <session-id> --all` |

List open runs on Kubernetes (with `earlierNames: true`, use the earlier object names):

```bash
kubectl -n cma-server exec deployment/cma-server -- /usr/local/bin/cma-server sched -config /etc/cma-server/config.yaml runs
```

A run that you end can't be resumed, and the session's agent can still start another one. To prevent that, save the files you need and archive the session.

## Notes

- **After the first workflow run, even a failed one, releases that predate dynamic workflows can't start on your database.** To roll back to one you must restore a backup from before that run and lose later changes (see [Roll back](./roll-back.md)). To prevent a first run, turn workflows off.
- The script runs inside your server's process (the only agent-written code that does). An interpreter keeps it from reaching files, the network, other programs, environment variables, credentials, and other sessions, but there is no sandbox around the interpreter. Keep workflows on only if your organization accepts agent-written code that runs outside a sandbox.
- Run agents are threads of the same session; an agent the script defines has the tools, credentials, and permission policies of the session's agent.
- By default one run can start 1,000 agents and can last about a day. At a session budget, each running agent finishes its current model request, so a run can spend several times a small budget.
- While workflows are off, you can't start a session with an agent that still has them. First turn them off in those agents (and move scheduled deployments and clients to the new versions). Runs already open continue until they finish or you end them.
- With the default `scheduler.max_concurrent_turns`, each server runs up to 128 workflow agents on top of 128 other turns. Near that load, give each server 4 vCPUs and 8 GiB (plus 1 GiB with the Files API).
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/dynamic-workflows.md (fetched 2026-12-23).

## Related

- [Workflow runs](../orchestration/workflow-runs.md)
- [Configuration reference](./configuration-reference.md)
- [Upgrade](./upgrade.md)

<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/stop-a-sandbox / last verified: 2026-12-23 -->

# Stop a sandbox on your server

Stop a sandbox by hand on a self-hosted Claude Managed Agents server when you suspect it is compromised (code can freeze its worker and keep running with the sandbox's network access) or its session is still `pausing` after a minute.

## Signature / Usage

**First pause the session's own agent** (which can be a coordinator; see `./pause-an-agent.md`), or a new sandbox can repeat the tool call. If the session has ended, stopping its sandbox can delete its files, so decide whether to copy them first. Then stop the sandbox with your session's ID, and continue with steps 2 and 3 below. Docker Compose:

```bash
docker kill $(docker ps -q \
  --filter label=cma-server.session=sesn_local_011CZkZAtmR3yMPDzynEDxu7)
```

GKE (delete only the pod, because the `/workspace` volume goes with the `sandbox` object; the second command finds the pod's name where it differs from the sandbox's):

```bash
SANDBOX=$(kubectl -n cma get sandboxes \
  -l anthropic.com/session-id=sesn_local_011CZkZAtmR3yMPDzynEDxu7 \
  -o jsonpath='{.items[*].metadata.name}')
POD=$(kubectl -n cma get sandbox "${SANDBOX:?}" \
  -o jsonpath='{.metadata.annotations.agents\.x-k8s\.io/pod-name}')
kubectl -n cma delete pod "${POD:-${SANDBOX:?}}" --grace-period=1
```

Other Kubernetes (delete only the pod, because the volume goes with the `sandboxclaim` and `sandbox` objects):

```bash
SANDBOX=$(kubectl -n cma get sandboxclaims \
  -l anthropic.com/session-id=sesn_local_011CZkZAtmR3yMPDzynEDxu7 \
  -o jsonpath='{.items[*].status.sandbox.name}')
POD=$(kubectl -n cma get sandbox "${SANDBOX:?}" \
  -o jsonpath='{.metadata.annotations.agents\.x-k8s\.io/pod-name}')
kubectl -n cma delete pod "${POD:-${SANDBOX:?}}" --grace-period=1
```

Your own workers: stop the container or VM that runs the session's tools.

## Options / Props

Before you begin: an administrator's credential and a terminal, set up as for `./pause-an-agent.md`. First pause the session's own agent (which can be a coordinator); otherwise a new sandbox can repeat the tool call. If the session has ended, stopping its sandbox can delete its files, so decide whether to copy them first (its code runs while you copy). These steps lose memory edits that the worker has not uploaded.

Steps:

| # | Step | Detail |
|---|------|--------|
| 1 | Stop the sandbox | Command above. If nothing matches, check the ID and the Docker host or namespace; on Kubernetes also stop a `Terminating` pod of the session |
| 2 | Force-stop the work item | As an administrator, force-stop the session's work item (its entry in the environment's queue), which ends the worker's token for the session. A deleted session gets `404`. Check the work item is `stopped` |
| 3 | Revoke and replace credentials | Each credential the sandbox could read, such as the environment key of a worker that polls for work. Code with the server API key can unpause agents. A restart erases a server that has no database. Event streams opened by a leaked key or worker token can stay open until you restart the servers; a stream opened by a single sign-on token ends a minute after the token expires |

On Kubernetes a replacement pod can start. `kubectl` prints `deleted` before the pod has stopped, so the old pod can run until the command returns. Do not add `--force`, which hides the pod and does not stop it. If the command hangs after `deleted`, press Ctrl+C (the delete stays in effect), then start at step 3 of "Stop a `Terminating` pod" with `${POD:-$SANDBOX}` as the pod's name.

Force-stop the work item (with a token, change the header as in the pause page):

```bash
curl "$ANTHROPIC_BASE_URL/v1/environments/env_local_01595EKxaaTTGwwY3kyXdtbs/work/sesn_local_011CZkZAtmR3yMPDzynEDxu7/stop" \
  -sS \
  --fail-with-body \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01" \
  -H "content-type: application/json" \
  -d '{"force": true}'
```

```bash
ant beta:environments:work stop \
  --environment-id env_local_01595EKxaaTTGwwY3kyXdtbs \
  --work-id sesn_local_011CZkZAtmR3yMPDzynEDxu7 \
  --force
```

## Stop a `Terminating` pod

Minutes after a session ends, the dispatcher (which starts sandboxes on Kubernetes) deletes the session's sandbox, so step 1 finds nothing. While the pod shows `Terminating`, its code can keep running for up to 6 minutes on a `Ready` node; another delete does not always end it sooner, and `--force` only hides it. `/workspace` can go with the pod, so decide whether to copy the session's files first.

1. List the sandbox pods and their nodes:

```bash
kubectl -n cma get pods -l anthropic.com/role=sandbox -o wide
```

2. Print the session ID of each `Terminating` pod, with the pod's name in the command. If nothing prints, add `--previous` after `fetch`. Treat a pod that still shows no ID as your session's:

```bash
kubectl -n cma logs cma-sandbox-x7k2p -c fetch \
  | grep "assigned session"
```

3. End the processes in each pod of your session (in another session's pod, this ends that session's work):

```bash
kubectl -n cma exec cma-sandbox-x7k2p -c worker -- \
  /bin/sh -c 'kill -KILL -1'
```

4. Repeat step 1 to check the pod no longer shows `Terminating` (a new pod can have the same name).
5. Force-stop the work item, as in step 2 above.
6. If the pod still shows `Terminating`, its code can still run, with no time limit if its node is not `Ready`. Powering off the node's machine stops it but also ends the node's other pods (their commands can run again, and all the node's sessions wait until it is repaired or deleted). If you cannot wait, power off the machine, and delete the node only after that.
7. Revoke and replace credentials, as in step 3 above.

After step 7, skip steps 2 and 3 of "Stop a sandbox".

## Notes

- Access to self-hosted Claude Managed Agents is requested through your Anthropic account team.
- The official page also shows the force-stop request in Python, TypeScript, C#, Go, Java, PHP, Ruby, and Rust (`environments.work.stop` with `force` set); the cURL and CLI forms are kept here.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/stop-a-sandbox.md (fetched 2026-12-23)

## Related

- [Pause an agent](./pause-an-agent.md)
- [Keep a pause through a database restore](./keep-a-pause-through-a-database-restore.md)
- [Kubernetes](./kubernetes.md)
- [Agent identity](./agent-identity.md)

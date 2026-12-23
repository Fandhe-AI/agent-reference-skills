<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/pause-an-agent / last verified: 2026-12-23 -->

# Pause an agent on your server

On a self-hosted Claude Managed Agents server, a pause interrupts the agent's running sessions and refuses new work until you unpause it. It cannot stop a compromised sandbox, so you might also need to stop the sandbox yourself. The SDK and the `ant` CLI have no method for pausing an agent, so pause and unpause are HTTP requests.

## Signature / Usage

Pause (this ends the sandboxes of the agent's sessions; see the warning under "Pause the agent". The `x-api-key` header holds the server API key; with a token send `Authorization: Bearer $ANTHROPIC_AUTH_TOKEN` instead, here and in later requests):

```bash
curl "$ANTHROPIC_BASE_URL/v1/agents/agent_local_011CYm1BLqPXpQRk5khsSXrs/pause" \
  -sS \
  --fail-with-body \
  -X POST \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01"
```

The response is the agent with a `status` object, shortened:

```json
{
  "id": "agent_local_011CYm1BLqPXpQRk5khsSXrs",
  "type": "agent",
  "status": {
    "type": "pausing",
    "paused_reason": {
      "type": "manual",
      "paused_by": { "type": "api_actor", "api_key_id": "server" },
      "paused_at": "2026-11-30T19:47:31.371070Z"
    }
  }
}
```

Unpause, only after the checks under "Unpause the agent" (the response is the agent with a `status.type` of `active`; each of its own sessions waits for a message or for the answer to an open call unless one of the session's workflow runs ends; a coordinator's session can run the agent's work at once):

```bash
curl "$ANTHROPIC_BASE_URL/v1/agents/agent_local_011CYm1BLqPXpQRk5khsSXrs/unpause" \
  -sS \
  --fail-with-body \
  -X POST \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01"
```

## Options / Props

Before you begin:

| Need | Detail |
|------|--------|
| Credential | The single sign-on token of an administrator or the agent's creator (the terminal login command prints one with `-print-env`; give it the server's `https://` address or a port forward to `127.0.0.1`), or the server API key if there is no single sign-on or no token. Your single sign-on settings can refuse the key |
| Terminal | Pointed at your server. With a token, unset `ANTHROPIC_API_KEY` and set `ANTHROPIC_AUTH_TOKEN` |

What clients see during a pause:

| Where | Change |
|-------|--------|
| Requests | New sessions, messages, and tool confirmations get a `400` with `error.details.error_code` of `agent_paused`; so do new sessions of a coordinator that lists the agent as a subagent. The server still accepts tool results unless the request also has an interrupt |
| Session status | For each session that has not ended, `status` is an object like the agent's, not a string. The C#, Java, PHP, Ruby, and Rust SDKs can throw when your code reads it |

The server API key counts as an administrator. With the built-in roles, only an administrator can lift a pause an administrator set; if an administrator pauses an agent a non-administrator already paused, the pause becomes the administrator's.

What a pause does not stop:

| Case | What can continue | What to do |
|------|-------------------|------------|
| Running commands | Sandbox images usually end them at once, or within about 30 seconds if the worker still responds; other workers can finish them | Stop the sandbox; check whether the last tool calls took effect |
| Queued commands and file writes | While `pausing`, any worker can start one, even if history shows it interrupted | Stop the sandbox; check the last tool calls |
| Background processes | Run until the session's container or pod ends; a worker outside a container or pod can leave them running after it ends | Stop the sandbox |
| MCP and custom tool calls | Calls already sent can finish, even if history shows them interrupted; your application can start a custom tool call, even at `paused` | Stop your application; check the tool's own records |
| Tool listings and web tools | MCP tool listings can retry; web searches and fetches can run without appearing in history | Check the tool's own records |
| Git transfers | End within about 10 seconds | Stop the sandbox to end them sooner |
| Egress gateway traffic | The gateway can send credentials for 1 minute and keep connections for 2 minutes | Stop the sandbox |
| Memory store writes | The worker's token can write for up to an hour, even at `paused` | Do all the steps to stop the sandbox and audit memory changes |
| Work as a subagent | The coordinator's session is not paused; its sandbox can keep its access and the subagent's calls can start or finish | Pause each coordinator whose sessions have the agent in `agent.multiagent` |
| A database restore | A pause or forced stop newer than the backup is lost, so agents can work again | See `./keep-a-pause-through-a-database-restore.md` |

The list of the agent's sessions leaves out sessions of coordinators that use the agent as a subagent.

## Pause the agent

Warning: a pause ends the sandboxes of the agent's sessions (idle ones included) and of coordinators' sessions where the agent is running a command. Unpausing does not bring back their processes, logs, or files outside a `/workspace` volume.

If the console shows risk detection, you can instead use the console for an agent that is not archived or paused: under **Agents**, open the agent, check its ID in the URL, click **Pause agent**, and confirm.

### Check the result

Run until the agent's `status.type` is `paused` (usually within 30 seconds). Only an administrator sees all sessions:

```bash
curl "$ANTHROPIC_BASE_URL/v1/agents/agent_local_011CYm1BLqPXpQRk5khsSXrs" \
  -sS \
  --fail-with-body \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01"

# Pass next_page back as the page query parameter to fetch the next page.
curl "$ANTHROPIC_BASE_URL/v1/sessions?agent_id=agent_local_011CYm1BLqPXpQRk5khsSXrs&include_archived=true" \
  -sS \
  --fail-with-body \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01"
```

CLI equivalent:

```bash
ant beta:agents retrieve --agent-id agent_local_011CYm1BLqPXpQRk5khsSXrs

ant beta:sessions list --agent-id agent_local_011CYm1BLqPXpQRk5khsSXrs --include-archived
```

The console can show the agent's sessions as **Idle** even when it labels the agent **Pausing...** or **Paused**. `paused` covers only what the server recorded about the agent's own sessions, so check which containers or pods still run. A sandbox can outlast `paused` if its session is terminated, archived, or deleted; its worker lost contact with the server; or someone force-stopped its work item (which code in the sandbox can do). See `./stop-a-sandbox.md`.

## Unpause the agent

When you follow a linked page, send its requests to `$ANTHROPIC_BASE_URL`, not `https://api.anthropic.com`, or you send your token or server key to Anthropic. Check first:

- **Status:** wait for `paused`; otherwise a worker can run an open tool call with no message from your client, or the agent can answer an earlier message. Custom tool calls and calls waiting for approval can stay open at `paused`.
- **Sandboxes:** stop each sandbox you suspect (`./stop-a-sandbox.md`); a running one can regain Git and gateway access.
- **Repeated calls:** after the next message, an interrupted call can run again in a sandbox with the same `/workspace`.
- **Tools:** existing sessions keep the tools they started with. If you changed the agent's tools, update each session's tools while the agent is `paused`, or archive the session (see `../sessions/session-operations.md`).
- **Archiving:** prevents a repeated call but cannot be undone, and the session can lose `/workspace` at the stack's next check, which can come at once. Follow all the stop steps, copy the files, then archive. With the built-in roles only an administrator can archive during an administrator's pause.
- **Unfinished turns:** if a session's last model call failed or came back empty, the next message can make the server repeat it, and the agent can call tools before it reads that message; a late or repeated tool result can also restart a failed model call. Archiving prevents both; otherwise hold back applications and your own workers until you end those turns.
- **Scheduled deployments:** the agent's scheduled deployments start sessions again after you unpause, so pause or archive any that you don't want to run (see `./scheduled-deployments.md`).
- **Workflow runs:** if a run ends after you unpause, such as at its time limit, the agent can start a turn with no message. To prevent that, end each session's runs and wait until they leave the list of open runs (see `./dynamic-workflows.md`). Runs that paused with the agent stay paused, and that time counts toward their time limits; to continue one, send its session a message that asks the agent to resume it.
- **Files:** a session past its idle limit can lose `/workspace` soon after you unpause; reset its idle time first.
- **Risk detection:** only an administrator can lift an automatic pause, and the next check can pause the agent again. The console calls unpausing **Resume**.

### End unfinished turns

After you unpause, as an administrator, for each of the agent's sessions that has not ended (including sessions of unpaused coordinators that use the agent):

1. Send a `user.interrupt` event by itself (see `../orchestration/events-and-streaming.md`). It closes open tool calls, but the agent can then answer an earlier message and call tools.
2. Wait a few seconds, read the session's status, and list its events with `order` set to `desc` (newest first).
3. Repeat until the session is `idle` and no `session.thread_status_running` event is newer than the last interrupt. Also stop if the session is `idle` and the `stop_reason.type` of its newest `session.status_idle` event is `budget_reached`.

A session at its budget can continue its turn when someone raises or removes the budget (see `../sessions/budgets.md`). Archiving prevents that and needs no new pause, but cannot be undone and the session can lose `/workspace`. If that turn must not continue, copy the session's files, then archive. After the last session, start your applications and workers again.

## Files in `/workspace`

If a session has no `/workspace` volume, its files go with its sandbox. A pause does not protect the volumes of terminated, archived, and deleted sessions (they can lose them at any time), nor a coordinator you did not pause.

Copy files from the running container or pod, or mount the volume read-only. On Docker Compose the volume is `<project>-ws-<session-id>`; on Kubernetes `workspace-<sandbox-name>`. Use a tool that does not follow symbolic links, such as `tar`; check the copy printed no error and that `tar -tf` lists the expected files; unpack in an empty folder.

Idle time can keep counting during a pause:

- **Docker Compose:** the next check after you unpause (hourly or at a restart) can delete a volume past the idle limit. `CMA_SANDBOX_WORKSPACE_KEEP` in `.env` sets it; default 7 days.
- **Kubernetes:** the days of `dispatcher.retentionDays` restart from zero only if the dispatcher recorded the pause. It checks every 5 minutes and records a pause only while the setting is above `0`. If you don't run the latest release, check whether this setting can delete files during a pause ("From 0.17.0 or earlier" in `./upgrade.md`).

To reset idle time, as an administrator send an update session request with no changes to each session that is idle or `paused`. For a paused agent, wait for `paused` and send the requests just before you unpause. Once per session:

```bash
curl "$ANTHROPIC_BASE_URL/v1/sessions/sesn_local_011CZkZAtmR3yMPDzynEDxu7" \
  -sS \
  --fail-with-body \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01" \
  -H "content-type: application/json" \
  -d '{}'
```

```bash
ant beta:sessions update --session-id sesn_local_011CZkZAtmR3yMPDzynEDxu7
```

## Notes

- Access to self-hosted Claude Managed Agents is requested through your Anthropic account team. Applies to self-hosted servers only, not hosted agents.
- The official page also gives Python, TypeScript, C#, Go, Java, PHP, Ruby, and Rust examples for retrieving the agent, listing its sessions (`include_archived`), and resetting idle time (list with `statuses=["idle"]`, then update with no changes); the cURL and CLI forms are kept here.
- The pause is recorded by the server: a database restore can lose it. See `./keep-a-pause-through-a-database-restore.md`.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/pause-an-agent.md (fetched 2026-12-23)

## Related

- [Stop a sandbox](./stop-a-sandbox.md)
- [Keep a pause through a database restore](./keep-a-pause-through-a-database-restore.md)
- [Agent identity](./agent-identity.md)
- [Console](./console.md)
- [Single sign-on](./single-sign-on.md)
- [Session operations](../sessions/session-operations.md)
- [Budgets](../sessions/budgets.md)

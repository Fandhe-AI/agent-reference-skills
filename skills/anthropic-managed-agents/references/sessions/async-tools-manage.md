<!-- source: https://platform.claude.com/docs/en/managed-agents/async-tools-manage / last verified: 2026-12-10 -->

# Manage a session with async tools

Tasks that come up in a session with async tools while the agent's scripts and tool calls are open: sending a message, getting a report, ending a call or script early, interrupting, and reconnecting. Beta header: `managed-agents-2026-04-01`.

## Signature / Usage

Snippet taken from https://platform.claude.com/docs/en/managed-agents/async-tools-run (the official manage page has no code); one possible event order on the stream when you send a message while a deploy call is open (`E1` is the call's event ID; you send the two `user` events):

```text wrap
agent.custom_tool_use      E1, deploy
session.status_idle        requires_action, event_ids: [E1]
session.status_running
user.message               "While that runs, draft the release note."
agent.message              the draft
session.status_idle        requires_action, event_ids: [E1]
session.status_running
user.custom_tool_result    E1
agent.message              the outcome of the deploy
session.status_idle        end_turn
```

## Before you begin

You need a session and a client that answers its tool calls, as [Run a session with async tools](./async-tools-run.md) describes.

## Send a message while calls are open

Send a `user.message` event without waiting for the session to go idle. The agent can read it and respond before its scripts end, or it can read the message later. Its reply might not come until a script gives output. If the agent starts a script or a wait in the same response, the reply might never reach you as an `agent.message` event.

A message doesn't allow or deny a call. It doesn't close a call or end a script, except after some stops (see [Script and thread rules for async tools](./async-tools-rules.md)).

The API accepts a `user.message` at `requires_action`. It still rejects a message in a few cases (see [Errors in sessions with async tools](./async-tools-errors.md)).

A `system.message` that you send with a call's result can take effect before the agent reads the script's output.

## Get a report from the agent

Text that the agent writes in the same response as a script or a wait might have no `agent.message` event. To make a report more likely while scripts are open, send a message that asks for one.

A custom tool can't send progress while it runs because a call has only one result. To give the agent an update, send a message. The primary thread reads it, even if a subagent made the call.

## End a custom tool call early

Set your own time limit for each call that your code answers. The agent might call the tool again after you end a call, so make a repeated call safe. To end a call at that limit or at a user's request:

1. Stop the work in your own code.
2. Send a `user.custom_tool_result` event with `is_error` (java, php: `isError`; csharp, go: `IsError`) set to `true`. In its text, say that you stopped the call and whether you know the outcome.

The script that made the call gets the error, and the agent's other scripts continue. If the call still waits for your confirmation, deny it instead of sending a result.

## Interrupt the agent

A `user.interrupt` event ends every open script of the threads that it reaches and closes their open calls. To find which threads an interrupt reaches, see "Interrupt a session thread" in the session threads page.

## Ask the agent to end one script

To end only part of the primary thread's work, send a `user.message` that asks the agent to end it. The agent can list the thread's open scripts and end one of them. The server then closes that script's open calls. The agent might not do this, so if a script must end, interrupt the agent.

## Reconnect to a session

Follow "Reconnect without missing events" in the events and streaming page, but don't skip the calls in the history. A call can wait on you while the thread is `running`, so the latest idle event might not list it.

To find and answer the calls that still wait on you:

1. List the threads, and then list the events of each thread from the start. An event can become readable later than an event that follows it, so don't resume from the last event that you read.
2. Collect the custom tool calls and the calls whose `evaluated_permission` (java, php: `evaluatedPermission`; csharp, go: `EvaluatedPermission`) is `ask`. Keep one entry for each call because the primary thread also lists its subagents' calls.
3. Drop each call that has a result on the thread that made it. Also drop each built-in or MCP call that has a confirmation there.
4. Drop each call that a `terminated` thread made, because that thread accepts no further input.
5. Drop each call that an idle thread made if that thread's latest `session.thread_status_idle` event has `retries_exhausted`. Match the event to the thread by `session_thread_id` (java: `sessionThreadId`; php: `sessionThreadID`; csharp, go: `SessionThreadID`). The server closes those calls when the thread next runs.
6. Check the rest against your own record of the calls that you started (see [Run a session with async tools](./async-tools-run.md), "Handle failures"), and don't start a recorded call again. Send its result when you have it. If the work was lost, send an error result that says the outcome is unknown.
7. Answer the calls that are left. A custom tool call that you already allowed still shows `ask`, so run it and return a custom tool result without another confirmation.

## Notes

- Related official anchors: events-and-streaming (send system messages, return a custom tool result, interrupt the agent, reconnect without missing events), session-threads (list threads, session thread events, interrupt a session thread), session-operations (updating the agent configuration).
- Distinct from the Messages API async tools (`anthropic-api-tools-mcp` skill); these tasks are for Managed Agents sessions.
- Beta header: `managed-agents-2026-04-01`.
- Source: https://platform.claude.com/docs/en/managed-agents/async-tools-manage.md (fetched 2026-12-10)

## Related

- [Async tools in Claude Managed Agents](./async-tools.md)
- [Run a session with async tools](./async-tools-run.md)
- [Script and thread rules for async tools](./async-tools-rules.md)
- [Errors in sessions with async tools](./async-tools-errors.md)
- [Session operations](./session-operations.md)

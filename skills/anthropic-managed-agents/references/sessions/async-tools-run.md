<!-- source: https://platform.claude.com/docs/en/managed-agents/async-tools-run / last verified: 2026-12-10 -->

# Run a session with async tools

Turn on async tools when you create a session, then answer each tool call when its event arrives. Beta header: `managed-agents-2026-04-01`.

## Signature / Usage

The request sends the access token from your CLI sign-in. A workload, such as a CI job, uses a token from Workload Identity Federation instead. With a Developer API key, send the key in place of the token. The example sets no budget.

```bash
curl -sS --fail-with-body https://api.anthropic.com/v1/sessions \
  -H "Authorization: Bearer $(ant auth print-credentials --access-token)" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01" \
  -H "content-type: application/json" \
  -d '{
    "agent": "'"$AGENT_ID"'",
    "environment_id": "'"$ENVIRONMENT_ID"'",
    "async_tools": {"type": "enabled"}
  }'
```

```bash
ant beta:sessions create \
  --agent "$AGENT_ID" \
  --environment-id "$ENVIRONMENT_ID" \
  --async-tools '{type: enabled}'
```

```python
session = client.beta.sessions.create(
    agent=agent.id,
    environment_id=environment.id,
    async_tools={"type": "enabled"},
)
print(session.id, session.async_tools.type)  # sesn_01... enabled
```

```typescript
const session = await client.beta.sessions.create({
  agent: agent.id,
  environment_id: environment.id,
  async_tools: { type: "enabled" }
});
console.log(session.id, session.async_tools.type); // sesn_01... enabled
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `async_tools` (java, php: `asyncTools`; csharp, go: `AsyncTools`) | object | `{"type": "enabled"}` at session creation. Cannot be changed afterward; may add runtime and token costs. Covers the primary thread, subagents, and workflow-run threads |

### Before you begin

- A configured agent whose model supports async tools
- A supported model on each predefined agent that the agent lists for subagents or workflows
- An agent environment
- The latest version of the SDK or the CLI

To limit cost, set a session budget in the same request because you can't add one later. A 400 error on create is explained in [Errors in sessions with async tools](./async-tools-errors.md).

### Events to answer

| Event | What to do |
|-------|------------|
| `agent.custom_tool_use` | If the call is allowed, start the tool and keep reading the stream. Send a `user.custom_tool_result` event when the tool completes |
| `agent.tool_use`, `agent.mcp_tool_use`, or `agent.custom_tool_use` whose `evaluated_permission` (java, php: `evaluatedPermission`; csharp, go: `EvaluatedPermission`) is `ask` | Review the call and keep reading the stream. Send a `user.tool_confirmation` event with your decision |

## Answer tool calls as they arrive

Keep an event stream open, and act on each tool call's own event. Don't wait for `session.status_idle`. The session stays `running` while other work continues, so an idle event or a webhook for the call might never come. When an idle event does come, it can list a call that you already started, so run each call only once.

You can send these answers while the session is `running` and in any order. The exception is a custom tool call that needs confirmation: send the confirmation before the result. Otherwise, the request gets a 400 error. The server can hold back a call until you answer others, so answer each call without waiting for more calls.

A call that waits on you doesn't stop the agent's other work. If you rely on an approval to hold back an action, read "Approvals hold one call" in [Use async tools safely](./async-tools-safety.md) first.

Handle every custom tool that the agent has, and every call that can need confirmation. For a complete program, see [Build a client for async tools](./async-tools-tutorial.md).

## Check the result

Send a message while a call is open. The agent can respond to it before the call's result arrives. This is one possible order of the main events on the stream after you ask for a deploy. You send the two `user` events, and `E1` is the ID of the call's event:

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

The session goes idle with `requires_action` here because nothing else runs while your tool works. Your client can ignore both of those idle events because it already started `E1`. Other orders are also correct, so don't rely on a response coming before a call's result.

## Handle failures

- **A result that fails to send:** If the request fails with a network error, a 429, or a 5xx status, send the result again. The call keeps waiting until it has a result, and a second result has no effect on the call.
- **A stream that ends early:** A stream can drop, and the server can end it with no error after several minutes with no event. In storage that outlives your client, record each call's ID before you start it and its result before you send it. Then follow "Reconnect to a session" in [Manage a session with async tools](./async-tools-manage.md).
- **A model refusal or an error:** The agent can stop while its scripts stay open, and those scripts can keep the session `running`. See [Script and thread rules for async tools](./async-tools-rules.md).
- **A call that the server closes:** The server can close a call while your code runs it, such as at an interrupt. It ignores your result, but your code keeps running, so watch for the server's error result. A self-hosted worker can also still run the call. For a subagent's call, see where its result appears in [Async tools with other session features](./async-tools-features.md).

## Update an existing client

Check a client that you wrote for sessions without async tools against each row:

| If your client | In a session with async tools |
|----------------|-------------------------------|
| Runs the calls that an idle event lists | Act on each call's event. Several idle events can list the same call, so run each call only once |
| Waits for a webhook to find calls | Keep a stream open, or list the events of `running` sessions too |
| Expects a call's result event right after the call's event | Match each result to its call by ID because other events can come between them |
| Treats each `user.custom_tool_result` on the stream as its own | Don't assume that you sent it. The server also writes this event when it closes a call, and a script can send it (see [Use async tools safely](./async-tools-safety.md)) |
| Assumes that nothing runs at `requires_action` until every call has an answer | Expect the thread to go `running` after only some of your answers or with no input from you |
| Serves calls with `EnvironmentWorker` or the session tool runner | Update to the latest version before you use async tools. For how many calls run at the same time, see their `max_concurrent_calls` (typescript: `maxConcurrentCalls`; go: `MaxConcurrentCalls`) option in the self-hosted sandboxes reference |
| Delays messages at `requires_action` | Send the message. See [Manage a session with async tools](./async-tools-manage.md) |
| Confirms `bash` calls | Expect the shell's state to change while the call waits. See [Use async tools safely](./async-tools-safety.md) |
| Reads a refusal or a failed turn from `stop_reason` (java, php: `stopReason`; csharp, go: `StopReason`) | Also read `stop_details` (java, php: `stopDetails`; csharp, go: `StopDetails`) on idle events, and read `session.error` events |
| Expects an `agent.message` for all of the agent's text | Don't depend on that event |
| Skips earlier events when it reconnects | Answer the calls that the agent made while your client was away |

A call has at most one result event on the stream of the thread that made the call. If a custom tool call's result appears before you send yours, it isn't yours. If it appears afterward, the call ID doesn't show who wrote it.

## Cost and budgets

Session runtime accrues while the session is `running`. That includes time in which the agent only waits for a script or for a call that the server runs. A call that waits on you accrues no runtime once nothing else runs and the session is idle. After a refusal or an error stops the agent, runtime accrues for as long as open scripts work. It can also accrue while the server has paused the scripts.

The agent uses two tools that the server provides, one to start scripts and one to wait. Their definitions count toward the input tokens of each model request. Each time a script gives output, the agent can read it in a new model request.

If a session budget is set, the server checks it before each model request and when a script makes a call. Open work can continue at the cap, so the session's list cost can pass the budget. For the rules at the cap, see Session budgets in [Async tools with other session features](./async-tools-features.md).

### For agents

- When your code handles a session that it didn't create, check `async_tools` (java, php: `asyncTools`; csharp, go: `AsyncTools`) on the session response to select how it answers calls.
- Tolerate a `type` (csharp, go: `Type`) or a field in `async_tools` that your code doesn't recognize.

## Notes

- Beta header: `managed-agents-2026-04-01`. The example uses `anthropic-version: 2026-10-21` as in the official page.
- The official page also shows C#, Go, Java, PHP, and Ruby versions of the create call; they are omitted here (same request shape, SDK field `AsyncTools` / `asyncTools` / `async_tools`).
- Distinct from the Messages API async tools (`anthropic-api-tools-mcp` skill), which apply when you run your own tool loop.
- Source: https://platform.claude.com/docs/en/managed-agents/async-tools-run.md (fetched 2026-12-10)

## Related

- [Async tools in Claude Managed Agents](./async-tools.md)
- [Build a client for async tools](./async-tools-tutorial.md)
- [Use async tools safely](./async-tools-safety.md)
- [Manage a session with async tools](./async-tools-manage.md)
- [Script and thread rules for async tools](./async-tools-rules.md)
- [Session budgets](./budgets.md)
- [Permission policies](./permission-policies.md)
- [Session observability](./session-observability.md)

<!-- source: https://platform.claude.com/docs/en/managed-agents/async-tools / last verified: 2026-12-10 (supported models updated 2026-12-23) -->

# Async tools in Claude Managed Agents

Lets the agent keep working and respond to your messages while its tool calls run. Enabled per session at creation with `async_tools`; the agent then calls built-in, MCP, and custom tools only from server-run scripts. Beta header: `managed-agents-2026-04-01`.

## Signature / Usage

```json
{
  "agent": "agent_...",
  "environment_id": "env_...",
  "async_tools": {"type": "enabled"}
}
```

Set on `POST /v1/sessions` (see [Run a session with async tools](./async-tools-run.md) for the full request in cURL, CLI, and SDKs).

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `async_tools` | object | Set `{"type": "enabled"}` at session creation; `{"type": "disabled"}` (or omit) otherwise. Cannot be changed afterward; `null` is rejected |

## How async tools work

An ordinary tool call holds up the agent until the result arrives. With async tools, a script waits for the result instead, so the conversation goes on while the tool runs.

In a session with async tools, the agent can't call its built-in, MCP, and custom tools directly. It writes short **scripts** that call them, and Anthropic's servers run the scripts. A tool's result goes to the script that made the call, and the agent reads the script's output. Calls to all three kinds of tool can run while the agent continues.

The agent waits until a script gives output, a script ends, or a message arrives. It can then respond, start more scripts, or wait again. Each call keeps its time limit (see [Script and thread rules](./async-tools-rules.md)), except for calls that run as MCP Tasks (see [Async tools with other session features](./async-tools-features.md)).

A call that runs emits the same types of events as in any other session, and no event shows a script or its output. The order changes, because events from the agent's other work can come between a call and its result.

If the agent's tool calls are all short, a session without async tools is simpler. Your client has to answer each tool call that waits on you when its event arrives.

### Terms

- A call **waits on you** while it needs a confirmation or a result from your application or, in a self-hosted sandbox, from your worker.
- A call is **open** until it has a result.
- A script is **open** until the server ends it or until its code has completed and none of its calls is open.
- A **stop** halts the agent and usually leaves its scripts open. The budget, a refusal, and many errors cause a stop.

## Choose your path

| Goal | Page |
|------|------|
| Turn async tools on and answer tool calls, in a new or existing client | [Run a session with async tools](./async-tools-run.md) |
| Learn by building one complete program | [Build a client for async tools](./async-tools-tutorial.md) |
| The agent takes a risky step, or you rely on approvals | [Use async tools safely](./async-tools-safety.md) |
| Send a message while calls run, end work early, or reconnect | [Manage a session with async tools](./async-tools-manage.md) |
| Use another feature (subagents, outcomes, scheduled deployments, ...) | [Async tools with other session features](./async-tools-features.md) |
| Look up an exact rule (time limits, idle transitions, stops) | [Script and thread rules for async tools](./async-tools-rules.md) |
| A request failed or the session reported an error | [Errors in sessions with async tools](./async-tools-errors.md) |

## Notes

- Status: beta on select models. Required beta header: `managed-agents-2026-04-01`. Applicable endpoints: `/v1/agents`, `/v1/sessions`, `/v1/environments`.
- Supported models (Claude API and Claude Models on Google Cloud (Anthropic managed)): `claude-fable-5-2`, `claude-mythos-5-2`, `claude-fable-5-1`, `claude-mythos-5-1`, `claude-fable-5`, `claude-mythos-5`, `claude-opus-5-6`, `claude-opus-5-5`, `claude-opus-5`, `claude-sonnet-5-6`, `claude-sonnet-5-5`, `claude-sonnet-5`, `claude-haiku-5-5`, `claude-opus-4-8`. Claude Platform on AWS: the same list without the three Mythos models (`claude-mythos-5-2`, `claude-mythos-5-1`, `claude-mythos-5`).
- Data handling: not eligible for Zero Data Retention (except self-hosted Managed Agents under Legacy ZDR) and not eligible for HIPAA; sessions are stateful and transcripts persist until you delete them.
- Distinct from the Messages API async tools (`anthropic-api-tools-mcp` skill), which apply when you run your own tool loop; this page covers the Managed Agents session feature only.
- Source: https://platform.claude.com/docs/en/managed-agents/async-tools.md (fetched 2026-12-10)

## Related

- [Run a session with async tools](./async-tools-run.md)
- [Build a client for async tools](./async-tools-tutorial.md)
- [Use async tools safely](./async-tools-safety.md)
- [Manage a session with async tools](./async-tools-manage.md)
- [Async tools with other session features](./async-tools-features.md)
- [Script and thread rules for async tools](./async-tools-rules.md)
- [Errors in sessions with async tools](./async-tools-errors.md)
- [Start a session](./sessions.md)

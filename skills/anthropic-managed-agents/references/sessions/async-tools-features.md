<!-- source: https://platform.claude.com/docs/en/managed-agents/async-tools-features / last verified: 2026-12-10 -->

# Async tools with other session features

How other Managed Agents features work in a session with async tools, and which rules apply. Beta header: `managed-agents-2026-04-01`.

## Signature / Usage

Snippet taken from https://platform.claude.com/docs/en/managed-agents/async-tools-run (the official features page has no code); enabling async tools on a session:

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

## Options / Props

| Feature | With async tools |
|---------|------------------|
| Permission policies | Supported. See "Approvals hold one call" in [Use async tools safely](./async-tools-safety.md) |
| Session budgets | Supported. See Session budgets below |
| Subagents and advisors | Supported. See Subagents, workflow runs, and advisors below |
| Workflow runs | Supported. See Subagents, workflow runs, and advisors below |
| Defined outcomes | Supported. See Outcomes below |
| MCP servers | Supported. See the time limits in [Script and thread rules for async tools](./async-tools-rules.md) |
| Self-hosted sandboxes | Supported. First update your worker (see [Run a session with async tools](./async-tools-run.md)) |
| Session webhooks | Supported, but a call might get no webhook (see [Run a session with async tools](./async-tools-run.md)) |
| Web fetch | Supported. See Web fetch below |
| Scheduled deployments | Supported. See "Run sessions with async tools" in the scheduled deployments page |
| OpenTelemetry spans | Supported. See OpenTelemetry below |

## Session budgets

When the session reaches the cap of its session budget, these rules apply:

- New calls don't run. A script gets an error for the first one that it makes.
- Open scripts and their open calls can continue, and they add to the list cost until they end. A call that you allow at the cap still runs.
- If a script makes another call after that error, the server ends the script once its open calls have results.
- If the server has paused scripts because the agent has a lot of unread output, it ends them once none of that thread's calls runs or waits on you.
- To keep such scripts, raise or remove the budget before any of that thread's open calls gets a result. For a call that waits on you, that means before you answer it.
- If the only calls that run on a thread are MCP Tasks, the server cancels them and ends their scripts. It closes those scripts' open calls, even calls that wait on you.

## Subagents, workflow runs, and advisors

The following rules apply when a session has more than one thread:

- A subagent's call that waits on you reaches the primary thread's stream immediately. A result that the server writes for that call appears on the subagent's stream. If the server closes the call or you deny it, a copy of the error result also appears on the primary thread's stream. The copy can come before the call's event, so don't start a call that already has a result. If the subagent's thread is archived, its call might get no copy.
- A subagent can read a script's output and then wait without replying to the primary thread. The server can remind it once to reply, which adds a model request.
- A subagent's final reply to the primary thread waits until the subagent's turn ends, but the subagent can send a message sooner.
- A run's thread (workflow runs) follows the rules for a subagent's thread and two rules of its own. A stop other than the budget fails the thread, ends its scripts, and closes its open calls, even calls that wait on you. When the server accepts the thread's result, it also ends the thread's scripts and closes their calls. A result that you send for such a call can return 400 once the server has archived the thread.
- A thread stays `running` while it consults an advisor model, and a message can wait for the advice.
- Async tools don't apply to an advisor's thread or to the thread of an outcome evaluation.

## Outcomes

An outcome evaluation waits until the turn ends, and so does a `user.define_outcome` that you send while the session is `running`. At `requires_action`, that event gets a 400 error.

## MCP Tasks

An MCP server can run a call as an **MCP Task**, which can last longer than the usual time limit for an MCP tool. The agent can do other work in the meantime, and the script gets the result when the MCP Task ends.

The session must have async tools, and the MCP server must support the MCP Tasks extension (https://modelcontextprotocol.io/extensions/tasks/overview) and protocol version `2026-07-28`. The MCP server determines which calls become MCP Tasks.

- **Events:** An MCP Task has the same events as any other MCP tool call. Its `agent.mcp_tool_result` event comes when the call ends.
- **Status:** The thread stays `running` while an MCP Task runs, so runtime accrues. For what happens at a session's budget, see Session budgets above.
- **Progress:** The agent can't see the progress of a running MCP Task, even if the MCP server reports it.
- **Time limit:** A call that becomes an MCP Task can stay open for up to 24 hours.
- **Reauthentication:** If the session requires reauthentication before the MCP Task ends, the session goes idle with an error, and the script doesn't get the result. On Claude Platform on AWS, that occurs 6 hours after the last user event, so send a `user.message` before then. That message doesn't reauthenticate a subagent's thread, so run long MCP Tasks on the primary thread. On first-party Claude Managed Agents, it can occur once a session is several days old, so start long MCP Tasks in a new session.

Anthropic's server checks an MCP Task's status until the MCP Task ends. In cases such as these, the server closes the call with an error result instead. The work might still complete on the MCP server.

Whether the MCP server gets a request to cancel the MCP Task:

| Case | Cancel request |
|------|----------------|
| Anthropic's server ends the script, such as at an interrupt | Yes |
| The MCP Task asks for input, which a session can't give | Yes |
| The call reaches its time limit | No |
| The MCP server rejects a status check, or status checks keep failing | No |

## Web fetch

A URL in a custom tool's result might not count as a URL that appeared in the session (web fetch restrictions). If the agent must fetch the URL, check that it's a URL that you expect, and then send it in a `user.message`.

## OpenTelemetry

A script has no OpenTelemetry span, and neither does a call that has no event. The span of a call that the API runs is a child of the turn span in which the call runs, and it can overlap model requests. A turn span covers one period of `running`, so a turn that goes idle at `requires_action` has more than one.

## Notes

- Terms ("open", "stop", "waits on you") are defined in [Async tools in Claude Managed Agents](./async-tools.md).
- Distinct from the Messages API async tools (`anthropic-api-tools-mcp` skill); these rules are for Managed Agents sessions.
- Beta header: `managed-agents-2026-04-01`.
- Source: https://platform.claude.com/docs/en/managed-agents/async-tools-features.md (fetched 2026-12-10)

## Related

- [Async tools in Claude Managed Agents](./async-tools.md)
- [Script and thread rules for async tools](./async-tools-rules.md)
- [Use async tools safely](./async-tools-safety.md)
- [Session budgets](./budgets.md)
- [Permission policies](./permission-policies.md)
- [MCP connector](./mcp-connector.md)

<!-- source: https://platform.claude.com/docs/en/managed-agents/async-tools-errors / last verified: 2026-12-10 -->

# Errors in sessions with async tools

Errors that the API returns or reports for a session with async tools, with the fix and cause of each. Beta header: `managed-agents-2026-04-01`.

## Signature / Usage

```json
{"async_tools": {"type": "disabled"}}
```

The API rejects `"async_tools": null` at session creation; to create the session without async tools, omit the field or send `{"type": "disabled"}`. The response then has `{"type": "disabled"}`.

## Options / Props

### While you create a session

All have status 400. The first two have the error code `async_tools_unsupported`.

| Error | Fix | Cause |
|-------|-----|-------|
| `does not support async tools` | Choose a model that supports async tools, or omit `async_tools` (java, php: `asyncTools`; csharp, go: `AsyncTools`) | The model named in the message doesn't support async tools. The API checks the agent's model after any configuration overrides, and the model of each predefined agent the agent lists, even one the session never starts. It doesn't check the advisor's model |
| `is not available for this session` | Omit `async_tools`, or contact support | Anthropic doesn't offer async tools to the caller or for the session's configuration, or has stopped offering them. If Anthropic stops offering async tools for new sessions, existing sessions keep them |
| The request sets the field to `null` | Omit the field or set `{"type": "disabled"}` | The API doesn't accept `"async_tools": null` |

### While you send a message

The API can reject a `user.message` event in cases such as these:

| Cause | Status | Fix |
|-------|--------|-----|
| The request also has a `user.interrupt` or `user.define_outcome` event while the session is at `requires_action` | 400 | Send the interrupt in its own request. Answer the calls before you define an outcome |
| The session reached its budget | 400 | Raise or remove the budget (see [Session budgets](./budgets.md)) |
| The request uses a credential that Anthropic issued to the agent's environment or limited to one session | 403 or 400 | Send the message from your application instead |
| The workspace doesn't allow the session's inference geography. An answer to a call might get this error too | 400 | Allow the geography again. You can still interrupt the agent |

### While the session runs

These errors appear as events on the session's stream.

| Symptom | Fix | Cause |
|---------|-----|-------|
| The session stays `running` after a `session.error` event | Expected while scripts are open. To end them, interrupt the agent | Many errors stop the agent but leave its scripts open |
| `model_request_failed_error` | See below | Other failed model requests have this type too |
| A call has an error result that you didn't send | Stop the call's work in your own code if it must not continue | The server closed the call, such as at an interrupt. A denied call also gets an error result, and so does a built-in or MCP call that fails |

Extra causes of `model_request_failed_error` with async tools:

- **The Messages API refuses async tools for the thread's model or for your organization:** Interrupt the agent to end its open scripts. Then create a new session without async tools or, if the model is the cause, with a supported model.
- **The workspace doesn't allow the session's inference geography:** Allow the geography again, and then send a message. The error's message doesn't name the geography.

## Notes

- Fixes for open scripts after errors: see [Script and thread rules for async tools](./async-tools-rules.md) ("If a turn stops while scripts are open", "If an error ends the scripts", "If the server closes a call"); interrupting is described in [Manage a session with async tools](./async-tools-manage.md).
- Errors not specific to async tools are in the Claude API errors page (https://platform.claude.com/docs/en/api/errors).
- Distinct from the Messages API async tools (`anthropic-api-tools-mcp` skill); these errors apply to Managed Agents sessions.
- Beta header: `managed-agents-2026-04-01`.
- Source: https://platform.claude.com/docs/en/managed-agents/async-tools-errors.md (fetched 2026-12-10)

## Related

- [Async tools in Claude Managed Agents](./async-tools.md)
- [Script and thread rules for async tools](./async-tools-rules.md)
- [Manage a session with async tools](./async-tools-manage.md)
- [Session budgets](./budgets.md)

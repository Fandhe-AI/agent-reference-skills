<!-- source: https://platform.claude.com/docs/en/managed-agents/async-tools-safety / last verified: 2026-12-10 (model IDs updated 2026-12-23) -->

# Use async tools safely

How to keep a risky step from running before its approval in a session with async tools, where a call that waits on you does not stop the agent's other work. Beta header: `managed-agents-2026-04-01`.

## Signature / Usage

Snippet taken from https://platform.claude.com/docs/en/managed-agents/permission-policies ("Agent toolset permissions"; the official safety page has no code); `always_ask` set on an agent's tools so each call waits for your approval:

```bash
curl -fsSL https://api.anthropic.com/v1/agents \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01" \
  -H "content-type: application/json" \
  -d '{
    "name": "Coding Assistant",
    "model": "claude-opus-5-6",
    "tools": [
      {
        "type": "agent_toolset_20260401",
        "default_config": {
          "permission_policy": {"type": "always_ask"}
        }
      }
    ]
  }'
```

## Approvals hold one call

Permission policies apply to each call that a script makes. A call that needs confirmation doesn't start until you allow it, and only the code that needs its result has to wait. For a custom tool, hold the call in your client until you allow it. The agent, its other scripts, and the script's other calls can continue, although the server can delay a call.

While a call waits for your confirmation, plan for the following:

- **Expect any order:** A call that you allow can start while an earlier call still waits.
- **Expect files and the shell to change while a call waits:** In the meantime, other calls can change files, the shell's working directory, and its environment variables. A confirmation covers the call's input, not the files or the shell state that the call reads.
- **Expect other ways to the same goal:** Before you answer, the agent can reach the waiting call's goal in another way.

## Put an approval on the action itself

A custom tool that asks a person for approval doesn't stop the agent's other work. Set `always_ask` on the tool that performs the action, or check the approval in your code that performs it.

If a custom tool takes the risky step, fill your approval records from the approver, not from anything that the agent sends. Take the step's values from your own records too. For example, have a refund tool accept only the refund's ID and look up the payee. A sample of such a check is in "Enforce risky steps in your own code" in the Messages API docs (`handle-async-tool-output-safely`).

Don't treat a custom tool's result as proof of approval. A script can send that result itself. In any environment, it needs a call that can use a credential that the API accepts for `user.custom_tool_result`. In a self-hosted sandbox, any code that can use the worker's credential can do the same.

## Keep credentials away from scripts

A script can act with any credential that its calls can use:

- **Don't give the agent a Developer API key or a Claude API access token:** A script whose calls can use one can confirm its own call (see "Keep credentials in vaults" in the secure deployment page).
- **Keep a worker's cloud credentials out of reach of tool calls:** A script whose calls can use a self-hosted worker's AWS or Google Cloud credentials can also confirm its own call. Run tool calls where they can't reach those credentials or the cloud metadata server (see "Worker credentials on cloud platforms" in the self-hosted sandboxes security page).

## Treat tool output as untrusted

A tool's result can carry text from outside your control, such as a ticket, an email, or a fetched page, and a script can pass that text to the agent. An attacker who can influence the text might try to redirect the agent (indirect prompt injection). While a call is open, the agent might also mistake such text for that call's result.

Don't rely on the agent's reading of a result to hold back a risky step. For further hardening, see "Keep untrusted input away from powerful tools" in the secure deployment page.

## Check what you send in messages

Outside text can also reach the agent in a `user.message` event, such as a message that your application relays. When you relay such text, say where it came from. That lowers the risk but doesn't remove it, and the `auto` policy can still treat the text as your instruction (see "Approve risky actions" in the secure deployment page).

## Notes

- Concepts: a call "waits on you" when it needs a confirmation or result from your application (or your worker in a self-hosted sandbox); see [Async tools in Claude Managed Agents](./async-tools.md).
- Distinct from the Messages API async tools (`anthropic-api-tools-mcp` skill), whose safety guidance lives in its own page; this page is for Managed Agents sessions.
- Beta header: `managed-agents-2026-04-01`.
- Snippet taken from https://platform.claude.com/docs/en/managed-agents/permission-policies (fetched 2026-12-10); it matches this page's topic, an approval (`always_ask`) placed on the tool that performs the action. The same page sets `permission_policy` on a custom tool's definition. `anthropic-version: 2026-10-21` is the current API version.
- Source: https://platform.claude.com/docs/en/managed-agents/async-tools-safety.md (fetched 2026-12-10)

## Related

- [Async tools in Claude Managed Agents](./async-tools.md)
- [Permission policies](./permission-policies.md)
- [Session budgets](./budgets.md)
- [Script and thread rules for async tools](./async-tools-rules.md)
- [Run a session with async tools](./async-tools-run.md)

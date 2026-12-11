<!-- source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-async-tool-output-safely / last verified: 2026-12-10 -->

# Handle async tool output safely

Enforce risky steps in your own code and treat tool output as untrusted when tool results can arrive much later than their calls.

## Signature / Usage

```python
# Your approval system fills this store. Nothing in the conversation can write to it.
approved_refunds: set[str] = set()


def issue_refund(refund_id: str) -> dict[str, str]:
    # Runs when Claude calls the issue_refund tool.
    if refund_id not in approved_refunds:
        return {
            "status": "failed",
            "content": f"Refund {refund_id} has no approval on record. Nothing was paid.",
        }
    # Your payment code goes here. Pay each refund only once.
    # Take the amount and the payee from your own record of the refund.
    return {"status": "completed", "content": f"Refund {refund_id} is paid."}


outcome = issue_refund("refund_2abc3def")
print(f"{outcome['status']}: {outcome['content']}")
```

## Options / Props

| Practice | What to do |
| --- | --- |
| Refuse risky calls | Refuse a risky call (deploy, refund, payment) until your own records show the approval or check passed; fill those records from the approver or checking system, not from anything Claude sends or a tool passes on |
| Take values from your records | Have the tool take an ID and look up the payee, address, or URL, or check the value against a list you keep; do not use such a value straight from Claude's call |
| Untrusted output | Treat all tool output as untrusted (first results, late results, other tools' output while a call runs); keep it inside `tool_result` blocks, not `system` prompts or plain user `text` blocks |
| Say where text came from | Have your code add the origin (for example, the body of an email from an outside sender) to the result that passes on third-party text |
| Escape angle brackets | Replace `<` with `&lt;` and `>` with `&gt;` in third-party text; skip for text Claude must see exactly, such as source code it edits |

## Notes

- With async tools a result can appear much later than its call, which raises the chance that injected text looks like a call's result. While a call runs, text in another tool's output can look like that call's result and Claude sometimes treats it as real. The API cannot prevent this.
- Claude keeps working while a call runs, so it can call a risky tool before an approval or check has passed; enforce those in code, not in Claude's reading of a tool result. Your loop puts the returned `status` and `content` in the call's `tool_result` block. The official page shows the same `issue_refund` function in seven languages; the Python version is above.
- After Claude ends its turn, a `user` message that contains only late results is not written by the user: do not count it as approval of a risky call in Claude's next response.
- Outside text can also reach Claude in a `user` message (relayed messages, pasted logs); Claude sometimes treats it as a call's result. Have your code say where it came from and do not send it as a `user` message on its own.
- Further hardening: see "Mitigate jailbreaks and prompt injections" (indirect prompt injection) in the Claude API docs. For Managed Agents sessions see "Use async tools safely" (anthropic-managed-agents skill).
- Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-async-tool-output-safely (fetched 2026-12-10)

## Related

- [async-tools](./async-tools.md)
- [make-tool-calls-async](./make-tool-calls-async.md)
- [handle-tool-calls](./handle-tool-calls.md)

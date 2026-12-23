---
source: https://github.com/meta-models/legal-agent-workshop/blob/0e32178548680a2ec8c78b883c1d501afc33cdef/solutions/01_session1/agent/legal_agent/loop.py
---

# Agent loop

A client-held conversation loop with one tool per turn, from the legal agent workshop.

## Signature / Usage

```python
def tool_output(call_id: str, result: dict) -> dict:
    return {
        "type": "function_call_output",
        "call_id": call_id,
        "output": json.dumps(result),
    }
```

```python
        try:
            response = client.responses.create(  # plan: the model picks the next step
                model=settings.model(),
                instructions=instructions(),
                input=messages,
                tools=tools.definitions(root, run_id),
                parallel_tool_calls=False,
                store=False,  # the whole conversation is kept in messages and sent every turn
            )
```

```python
        messages += response.output
        calls = [item for item in response.output if item.type == "function_call"]
        if calls:
            result = tools.run(client, root, run_id, calls[0])  # act
            messages.append(tool_output(calls[0].call_id, result))  # observe
            status = result.get("status", "running")
        else:
            messages.append(user("Plain text is not accepted. Call exactly one tool."))
        if status == "running" and turn >= last_turn:
            status = "paused"
        save_progress(root, run_id, messages, response, status=status)
```

## Options / Props

Parameters shown in legal-agent-workshop at 0e32178; not an exhaustive list.

| Name | Description |
| --- | --- |
| `store` | `False`; the whole conversation is kept in `messages` and sent every turn |
| `parallel_tool_calls` | `False` |
| `instructions` | The system prompt, sent on every turn |
| `function_call_output` | `call_id` plus a JSON string in `output` |

## Notes

- `messages += response.output` replays the full output, including any reasoning items, without `include`. Other sources behave differently; see [Reasoning replay](./reasoning-replay.md).
- `drive` also stops at a turn limit, and saves progress and pauses when the API still fails after the SDK's retries.
- `tools`, `settings`, `instructions`, `user`, and `save_progress` come from the workshop; `client`, `root`, `run_id`, `messages`, `turn`, and `last_turn` are set up outside the excerpts.
- Source: https://github.com/meta-models/legal-agent-workshop/blob/0e32178548680a2ec8c78b883c1d501afc33cdef/solutions/01_session1/agent/legal_agent/loop.py (commit 0e32178; retrieved 2026-12-23)

## Related

- [Function tools](./function-tools.md)
- [List models](../getting-started/list-models.md)

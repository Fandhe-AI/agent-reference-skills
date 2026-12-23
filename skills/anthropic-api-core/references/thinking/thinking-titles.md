<!-- source: https://platform.claude.com/docs/en/build-with-claude/thinking/titles / last verified: 2026-12-23 -->

# Thinking titles (beta)

Short status lines that say what Claude is working on, streamed in place of the thinking summary. Beta header: `thinking-display-titles-2026-12-01`.

## Signature / Usage

```bash
# The token comes from ant auth login. A workload or key holder sends its own credential.
curl https://api.anthropic.com/v1/messages \
  -H "Authorization: Bearer $(ant auth print-credentials --access-token)" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: thinking-display-titles-2026-12-01" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-opus-5-6",
    "max_tokens": 16000,
    "stream": true,
    "thinking": {
      "type": "adaptive",
      "display": "titles"
    },
    "messages": [
      {
        "role": "user",
        "content": "In five steps, plan a no-downtime move of a 2 TB orders table."
      }
    ]
  }'
```

```python
client = anthropic.Anthropic()

with client.beta.messages.stream(
    model="claude-opus-5-6",
    max_tokens=16000,
    betas=["thinking-display-titles-2026-12-01"],
    thinking={"type": "adaptive", "display": "titles"},
    messages=[
        {
            "role": "user",
            "content": "In five steps, plan a no-downtime move of a 2 TB orders table.",
        }
    ],
) as stream:
    for event in stream:
        match event.type:
            case "thinking":
                print(event.thinking, end="", flush=True)
            case "text":
                print(event.text, end="", flush=True)
```

## Options / Props

| Item | Value |
|---|---|
| `thinking.display` | `"titles"` (a request gets titles or summaries, not both) |
| Requirement | Messages API, streaming request, beta header. If a request can't get titles (e.g. not streaming), `"titles"` is treated as `"omitted"` |
| Models | Claude 4 and later, with adaptive or extended thinking |
| Stream | Each title is its own `thinking_delta` event ending in a newline; skip empty `thinking` strings |

## Notes

- Without the beta header, `"titles"` returns a 400 error. Claude 4.6 and earlier models on `bedrock-runtime` might reject the header with a 400 error.
- Not available with Managed Agents (agents have no `thinking` field).
- Not eligible for HIPAA readiness: a HIPAA-enabled organization that sends the beta header gets a 400 error.
- A block can have several titles or none, so show your own indicator until one arrives. Don't parse titles. You pay for the full thinking tokens. Send the blocks back unchanged.
- Source: https://platform.claude.com/docs/en/build-with-claude/thinking/titles (retrieved 2026-12-23)

## Related

- [Thinking](./thinking.md)
- [Streaming](../messages/streaming.md)

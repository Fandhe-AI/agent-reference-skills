<!-- source: https://platform.claude.com/docs/en/build-with-claude/message-threads / last verified: 2026-12-23 -->

# Message threads (beta)

The API keeps a conversation on the server for a short time. You send the full conversation, `system`, and `tools` once; each later turn sends only the new messages and the `id` of the previous response. Smaller requests and lower, steadier time to first token in long conversations and agent loops. Beta header `message-threads-2026-08-12`. Different from session threads in Claude Managed Agents.

## Signature / Usage

```python
client = anthropic.Anthropic()

# Turn 1: send the full conversation and create a thread
first = client.beta.messages.create(
    model="claude-opus-5-6",
    max_tokens=1024,
    cache_control={"type": "ephemeral"},
    system="You are a support agent for Acme. Keep replies short.",
    messages=[{"role": "user", "content": "Hi! I have a question about an order."}],
    thread={"type": "create"},
    betas=["message-threads-2026-08-12"],
)

# Turn 2: send only the new message and the id of the turn 1 response.
# Leave out system and tools: the thread keeps them.
second = client.beta.messages.create(
    model="claude-opus-5-6",
    max_tokens=1024,
    cache_control={"type": "ephemeral"},
    messages=[
        {"role": "user", "content": "How long does standard shipping usually take?"}
    ],
    thread={"type": "continue", "previous_message_id": first.id},
    betas=["message-threads-2026-08-12"],
)

for block in second.content:
    if block.type == "text":
        print(block.text)
```

SDK helper (builds each request, adds the beta header, replays on 404, keeps the conversation in memory only): `client.beta.messages.thread(model=..., max_tokens=..., system=...)` then `thread.send({...})` per turn.

## Options / Props

| Field | Values | Rule |
|---|---|---|
| `thread.type` | `"create"` / `"continue"` | `create` stores the conversation under the response `id`; `continue` needs `previous_message_id` |
| `thread.previous_message_id` | previous response `id` | Each response `id` can be continued once; always continue from the latest id |

| Group | Fields | Rule |
|---|---|---|
| Create-only | `system`, `tools` | Send on the create request only; sending either on a continue request (even `null`) returns 400 |
| Fixed | `model`, `tool_choice`, `thinking`, `mcp_servers` (except each server's auth token), `context_management`, `output_config`, `skills` in `container`, top-level `cache_control`, the set of betas | Same values on every request; a change returns 400 `thread_fingerprint_mismatch` naming the differing fields |
| Free | `max_tokens`, `stop_sequences`, `stream`, `metadata`, `service_tier`, others | May change per turn |

## Notes

- Lifetime: plan for 5 minutes after the last stored response; the API may keep it longer but at most 1 hour, and deletes every thread no more than 1 hour after last use. A continue request that cannot proceed returns 404 `thread_not_found`: replay the full conversation (including the new messages) with `system` and `tools` in a new create request, then continue from the new id. Keep your own copy of every message; nothing tells you whether a turn was stored until the next continue.
- The API does not store MCP server URLs, MCP authorization tokens, or the container `id`; send `mcp_servers` and `container` on every request that uses them.
- To change a create-only or fixed field, start a new thread with the full conversation. On Fable 5.2, Mythos 5.2, Fable 5.1, Mythos 5.1, Opus 5.5, Sonnet 5.5, and Haiku 5.5, leave every `thinking` / `redacted_thinking` block out of the conversation in that new create request when `system` or `tools` changed (they would fail the prefix check).
- A response can stop with `schema_enforcement_failed` (a stream can end with an `error` event instead): do not run its tool calls and do not continue the thread; start a new thread with a create request that leaves that response out and ends with your last message (the SDK thread helper can keep it — remove it first).
- Send only new messages on continue; the API does not check them against stored ones. If a response ends with `stop_reason: "pause_turn"`, resume with a continue request and `"messages": []`.
- With server-side fallback, send `fallbacks` on every request of a thread or on none.
- With Resumable Messages (beta), other steps apply after `max_tokens`, `server_timeout`, or `pause_turn`; see the official page.
- Available on the Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed), and Claude in Microsoft Foundry (release notes 2026-11-02). Official page also covers prompt caching on a thread, streaming, data retention, and the SDK helper in more detail.
- Source: https://platform.claude.com/docs/en/build-with-claude/message-threads (retrieved 2026-12-23)

## Related

- [streaming.md](./streaming.md)
- [../caching-context/prompt-caching.md](../caching-context/prompt-caching.md)
- [../thinking/preserved-thinking.md](../thinking/preserved-thinking.md)

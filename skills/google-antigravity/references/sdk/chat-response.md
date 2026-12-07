---
source: https://antigravity.google/docs/sdk/streaming
---

# ChatResponse streaming

`await agent.chat(prompt)` immediately returns a lazy, buffered `types.ChatResponse`. Read the whole reply, or stream text deltas, reasoning thoughts, and tool calls in real time.

## Signature / Usage

```python
from google.antigravity import Agent, LocalAgentConfig

async with Agent(LocalAgentConfig()) as agent:
    response = await agent.chat(
        "Solve this riddle and explain your reasoning: I speak without a mouth "
        "and hear without ears. What am I?"
    )

    print("Thoughts:")
    async for thought in response.thoughts:
        print(thought, end="", flush=True)
    print("\n")

    print("Answer:")
    async for token in response:
        print(token, end="", flush=True)
    print()

    # Or collect the full reply in one call (also works after streaming because
    # all chunks are retained in the response buffer):
    full_text = await response.text()
```

### Unified chunk stream

```python
    async for chunk in response.chunks:
        if isinstance(chunk, types.Thought):
            print(f"[thought step={chunk.step_index}] {chunk.text}", end="")
        elif isinstance(chunk, types.Text):
            print(chunk.text, end="", flush=True)
        elif isinstance(chunk, types.ToolCall):
            print(f"\n[tool call] {chunk.name}({chunk.args})")
        elif isinstance(chunk, types.ToolResult):
            print(f"\n[tool result] {chunk.name}: error={chunk.error}")
```

### Concurrent cursors

```python
async with Agent(LocalAgentConfig()) as agent:
    response = await agent.chat("Read pyproject.toml and list the dependencies.")
    thoughts, tools_used, answer = await asyncio.gather(
        consume_thoughts(response),
        consume_tools(response),
        consume_text(response),
    )
    print(f"\nCalled tools: {tools_used} ({len(thoughts)} thought chars)")
```

### Turn usage and stop reason

```python
    if response.stop_reason != types.StopReason.UNSPECIFIED:
        print(f"Turn halted early: {response.stop_reason.value}")

    if usage := response.usage_metadata:
        print(
            f"Prompt: {usage.prompt_token_count} "
            f"(cached: {usage.cached_content_token_count}), "
            f"Candidates: {usage.candidates_token_count}, "
            f"Thoughts: {usage.thoughts_token_count}, "
            f"Total: {usage.total_token_count}"
        )
```

## Options / Props

| Member | Return type | Description |
| --- | --- | --- |
| `async for token in response` | `AsyncIterator[str]` | Streams incremental conversational text deltas (`types.Text.text`). |
| `await response.text()` | `str` | Drains the turn and returns the concatenated response text. |
| `response.thoughts` | `AsyncIterator[str]` | Streams incremental model reasoning deltas (`types.Thought.text`). |
| `response.tool_calls` | `AsyncIterator[types.ToolCall]` | Streams deduplicated `ToolCall` objects (`name`, `args`, `id`, `step_id`, `canonical_path`, `server_name`) as tools are dispatched. |
| `response.chunks` | `AsyncIterator[StreamChunk \| ToolCall \| ToolResult]` | Streams all semantic events in arrival order, including `types.Text`, `types.Thought`, `types.ToolCall`, and `types.ToolResult`. |
| `await response.resolve()` | `list[StreamChunk \| ToolCall \| ToolResult]` | Drains the stream and returns every chunk yielded during the turn as a list. |
| `await response.structured_output()` | `Any \| None` | Drains the stream and returns the parsed payload when `response_schema` is set. |
| `await response.cancel()` | `None` | Aborts the active turn on the backend (safe no-op if already finished). |
| `response.usage_metadata` | `UsageMetadata \| None` | Accumulated token usage across all model calls in the turn, snapshotted when the stream finishes. |
| `response.stop_reason` | `types.StopReason` | Terminal stop reason for the turn (`StopReason.UNSPECIFIED` on normal completion). |

## Notes

- `ChatResponse` maintains a shared internal chunk buffer; every iterator creates an independent cursor over it, so streams can be consumed sequentially or concurrently with `asyncio.gather`. An internal lock serializes upstream pulls, and any stream error is recorded and re-raised to each cursor reaching the end of the buffer.
- `ChatResponse` is lazy: execution advances as you consume an iterator or await `text()`, `resolve()`, or `structured_output()`. Starting a new turn before draining the previous response makes `Conversation.send()` drain the prior turn into history first.
- Iterating `response.thoughts` to completion first drains the full turn and then replays buffered answer tokens immediately. To show live thought and text deltas, iterate `response.chunks` or use `asyncio.gather`.
- `types.Text` and `types.Thought` inherit from `types.StreamChunk` (frozen Pydantic models with `step_index: int` and `text: str`; `Thought` also has `signature: bytes | None = None`). In the built-in `Conversation.chat()` pipeline, `response.chunks` yields `Thought`, `Text`, and deduplicated `ToolCall`; to inspect every tool result in `Agent` sessions use `@hooks.post_tool_call`.
- `usage_metadata` and `stop_reason` are snapshotted to that `ChatResponse`, so later turns do not overwrite them.
- Samples: `streaming.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/streaming (retrieved 2026-12-07)

## Related

- [multimodal-inputs.md](./multimodal-inputs.md)
- [cancellation.md](./cancellation.md)
- [token-usage.md](./token-usage.md)
- [reference-responses-conversation.md](./reference-responses-conversation.md)

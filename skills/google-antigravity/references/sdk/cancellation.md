---
source: https://antigravity.google/docs/sdk/streaming
---

# Cancelling in-flight turns

Call `await response.cancel()` (or `await agent.conversation.cancel()`) from another coroutine to abort an active turn on the backend.

## Signature / Usage

```python
async def stream_turn(response: types.ChatResponse) -> None:
    async for thought in response.thoughts:
        print(thought, end="", flush=True)
    async for token in response:
        print(token, end="", flush=True)


async with Agent(LocalAgentConfig()) as agent:
    response = await agent.chat(
        "Write an exhaustive guide to distributed consensus protocols."
    )
    render_task = asyncio.create_task(stream_turn(response))

    # Let streaming start, then abort the turn programmatically
    await asyncio.sleep(2.0)
    if not render_task.done():
        await response.cancel()

    try:
        await render_task
    except types.AntigravityCancelledError as err:
        print(f"\nTurn cancelled by client: {err}")
    except asyncio.CancelledError:
        print("\nPython consumer task cancelled via task.cancel()")

    # The session remains usable for subsequent turns
    follow_up = await agent.chat("Give a one-sentence summary of Raft instead.")
    print(await follow_up.text())
```

## Notes

- If the turn has already finished, `response.cancel()` is a safe no-op.
- When a turn is aborted programmatically, active consumers raise `types.AntigravityCancelledError`, which subclasses `asyncio.CancelledError`. Always catch `types.AntigravityCancelledError` before `asyncio.CancelledError` to distinguish an SDK turn abort (the session stays open for new turns) from native `task.cancel()`.
- Sample: `cancellation.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/streaming (retrieved 2026-12-07)

## Related

- [chat-response.md](https://antigravity.google/docs/sdk/streaming)
- [error-handling.md](https://antigravity.google/docs/sdk/observability)
- [conversation.md](https://antigravity.google/docs/sdk/sessions)

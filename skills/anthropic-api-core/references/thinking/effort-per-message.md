<!-- source: https://platform.claude.com/docs/en/build-with-claude/effort-per-message / last verified: 2026-12-23 -->

# Per-message effort (beta)

Set a new effort level for later turns of a conversation without changing the request's top-level `output_config.effort`, so the cached prefix still matches. Beta header `mid-conversation-output-config-2026-07-01`.

## Signature / Usage

```python
client = anthropic.Anthropic()

response = client.beta.messages.create(
    model="claude-opus-5-6",
    max_tokens=4096,
    output_config={"effort": "high"},
    messages=[
        {
            "role": "user",
            "content": "Plan a migration from SQLite to PostgreSQL in three short steps.",
        },
        {
            "role": "assistant",
            "content": "1. Export the SQLite data. 2. Create the PostgreSQL schema. 3. Import the data and verify row counts.",
        },
        # Effort-only system message: the new level takes effect from the next user turn.
        {"role": "system", "content": [], "output_config": {"effort": "low"}},
        {"role": "user", "content": "Summarize the plan in one sentence."},
    ],
    betas=["mid-conversation-output-config-2026-07-01"],
)

for block in response.content:
    if block.type == "text":
        print(block.text)
```

## Options / Props

| Position of the `role: "system"` message | When the new level starts |
|---|---|
| Directly after a `user` turn with new input | Claude's reply to that turn |
| Anywhere else (e.g. between `assistant` and the next `user`) | The next `user` turn with new input |

A `user` turn holding only `tool_result` blocks is not new input. The level stays until a later message changes it.

| Error | Cause |
|---|---|
| 400 `messages.N.output_config: Extra inputs are not permitted` | Per-message `output_config` without the beta header |
| 400 `output_config.effort requires a model that supports per-turn effort; this model does not` | Model without per-message effort (e.g. Claude Fable 5); on Amazon Bedrock those models and Claude Opus 5 return `Extra inputs are not permitted` instead |
| 400 | Changing the level with thinking off: Claude Opus 5 or Haiku 5.5 with `thinking: {"type": "disabled"}`, or Claude Sonnet 5.5 with `thinking: {"type": "between_tools"}`; use adaptive thinking to vary effort per turn |

## Notes

- Put the message after everything already sent and keep it in place on later requests; inserting it earlier, moving, or removing it invalidates thinking blocks in later `assistant` turns on models with preserved thinking.
- Prefer per-message effort over changing the top-level value between requests: a top-level change can invalidate part or all of the cache (and steers Fable 5.1 less reliably).
- Beta on the Claude API, Claude Models on Google Cloud, and Microsoft Foundry (hosted on Anthropic): the supported list includes Fable 5.2 / 5.1, Mythos 5.2 / 5.1, Opus 5.6 / 5.5 / 5, Sonnet 5.6 / 5.5, and Haiku 5.5. Other platforms list fewer models (e.g. Amazon Bedrock: Fable 5.1, Mythos 5.1, Opus 5.5); on Bedrock `bedrock-runtime` send the beta value in the `anthropic_beta` body array. Check the official Availability tables.
- Source: https://platform.claude.com/docs/en/build-with-claude/effort-per-message (retrieved 2026-12-23)

## Related

- [effort.md](./effort.md)
- [thinking-steering-and-cost.md](./thinking-steering-and-cost.md)
- [../messages/mid-conversation-system-messages.md](../messages/mid-conversation-system-messages.md)

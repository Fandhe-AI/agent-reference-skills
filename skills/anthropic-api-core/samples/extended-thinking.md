<!-- source: https://platform.claude.com/docs/en/build-with-claude/thinking / last verified: 2026-12-23 -->

# Adaptive Thinking

Enable adaptive thinking so Claude decides when and how deeply to reason before answering, and read the resulting `thinking` and `text` content blocks.

```python
client = anthropic.Anthropic()

prompt = (
    "A $120 jacket is 25% off, and I have a $15 coupon. Sales "
    "tax is 8%. Which should the store apply first for the "
    "lowest total, and what do I pay?"
)

response = client.messages.create(
    model="claude-opus-5-6",
    max_tokens=16000,
    thinking={"type": "adaptive", "display": "summarized"},
    messages=[{"role": "user", "content": prompt}],
)

for block in response.content:
    match block.type:
        case "thinking":
            print(f"Thinking: {block.thinking}\n")
        case "text":
            print(f"Answer: {block.text}")
```

```typescript
const client = new Anthropic();

const prompt =
  "A $120 jacket is 25% off, and I have a $15 coupon. Sales " +
  "tax is 8%. Which should the store apply first for the " +
  "lowest total, and what do I pay?";

const response = await client.messages.create({
  model: "claude-opus-5-6",
  max_tokens: 16000,
  thinking: { type: "adaptive", display: "summarized" },
  messages: [{ role: "user", content: prompt }]
});

for (const block of response.content) {
  switch (block.type) {
    case "thinking":
      console.log(`Thinking: ${block.thinking}\n`);
      break;
    case "text":
      console.log(`Answer: ${block.text}`);
      break;
  }
}
```

## Notes

- Thinking is on by default on the current Claude 5 family (always on for Opus 5.6 and Sonnet 5.6) with `display` defaulting to `"omitted"`; pass `display: "summarized"` to see the summary. On Claude Opus 4.8 / 4.7 / 4.6 and Sonnet 4.6, thinking is off until you set `thinking: {type: "adaptive"}`. On Opus 5.6 and Sonnet 5.6 the summary arrives after the reasoning ends.
- Control reasoning depth with `output_config: {"effort": ...}` rather than a token budget; do not pass `"adaptive"` as an `effort` value — `effort` and `thinking` are separate parameters.
- Manual extended thinking (`thinking: {"type": "enabled", "budget_tokens": N}`) is deprecated on Claude 4.6 models and rejected with a 400 error on Claude 4.7 and later — use adaptive thinking (this sample) on any current model instead.
- Streaming adaptive thinking emits `thinking_delta` events followed by a `signature_delta` just before `content_block_stop`; see the streaming sample in this skill for the event shapes.
- Example adapted from the Claude API (platform.claude.com) `build-with-claude/thinking` page.

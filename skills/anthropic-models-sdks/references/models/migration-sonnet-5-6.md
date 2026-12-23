<!-- source: https://platform.claude.com/docs/en/models/sonnet-5-6/migration-guide / last verified: 2026-12-23 -->

# Claude Sonnet 5.6 migration guide

Code changes for moving to Claude Sonnet 5.6 from Claude Sonnet 5.5, Sonnet 5, Sonnet 4.6, Sonnet 4.5, Sonnet 4, Claude Haiku 5.5, or Haiku 4.5.

## Signature / Usage

A request that follows the request requirements:

```python
client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-sonnet-5-6",
    max_tokens=4096,
    messages=[
        {
            "role": "user",
            "content": "Analyze the trade-offs between microservices and monolithic architectures",
        }
    ],
    output_config={"effort": "medium"},
)

print(f"Stop reason: {response.stop_reason}")
for block in response.content:
    if block.type == "text":
        print(block.text)
```

The error returned by Claude Sonnet 5.5's `between_tools` setting:

```text
"thinking.type.between_tools" is not supported for this model. Use "thinking.type.adaptive" and to minimize thinking, set "output_config.effort" to "low".
```

## Options / Props

Request requirements (every starting model):

| Requirement | Rule |
| --- | --- |
| Thinking | Omit `thinking` or send `{"type": "adaptive"}`. Thinking can't be turned off and no budget can be set. |
| Earlier turns | When you send thinking blocks back, keep everything before them unchanged. |
| Tool choice | `auto` or `none`. |
| Sampling parameters | Omit `temperature`, `top_p`, and `top_k`. |
| Prefill | Don't end `messages` with a prefilled assistant turn. |

Breaking changes by starting model:

| Change | Applies when migrating from |
| --- | --- |
| Thinking can't be disabled (`between_tools` or `disabled` returns 400) | All |
| Responses can start with thinking blocks | All |
| Editing earlier turns returns an error by default | All |
| New `schema_enforcement_failed` stop reason (Amazon Bedrock returns an error) | All |
| Most nonstandard schema keywords return 400 | All |
| Computer use requires `computer_toolset_20260801` (affects Amazon Bedrock code from Sonnet 5.5 and Haiku 5.5) | All |
| Some MCP server names return 400 | All |
| `thinking: {"type": "enabled", "budget_tokens": N}` returns 400 | Sonnet 4.6, 4.5, 4, Haiku 4.5 |
| `tool_choice` `any` / `tool` returns 400 | Sonnet 5, 4.6, 4.5, 4, Haiku 5.5, 4.5 |
| `temperature` / `top_p` / `top_k` return 400, even at default values | Sonnet 4.6, 4.5, 4, Haiku 4.5 |
| Prefill returns 400 | Sonnet 4.5, 4, Haiku 4.5 |
| `output_format` returns 400 without `structured-outputs-2025-11-13` | Sonnet 4.5, Haiku 4.5 |
| Only `text_editor_20250728` is accepted | Sonnet 4 |
| The advisor tool (beta) accepts fewer advisors | Sonnet 5.5, 5, 4.6, Haiku 5.5, 4.5 |
| Batch `max_tokens` above 128,000 gets an `errored` result, even with `output-300k-2026-03-24` | Sonnet 5.5, 5, 4.6, Haiku 5.5 |
| Handle the `model_context_window_exceeded` stop reason | Sonnet 4 |
| Google Cloud (Google managed) regional endpoints don't serve the model | Sonnet 4.6, 4.5, 4, Haiku 4.5 |

Supported advisors: Claude Mythos 5.2 / 5.1 / 5, Claude Fable 5.2 / 5.1 / 5, Claude Opus 5.6 / 5.5 / 5, and Claude Sonnet 5.6. The advice comes back encrypted.

Default fallback by refusal category:

| Category | Default fallback |
| --- | --- |
| `cyber` | Claude Sonnet 5 |
| `cryptanalysis` | Claude Sonnet 5.5 |
| `bio` | Claude Sonnet 5.5 |
| `frontier_llm` | Claude Sonnet 5 |
| `reasoning_extraction` | None |
| `general_harms` | None |

## Notes

- **Model ID:** `claude-sonnet-5-6` (no date suffix, no alias). Amazon Bedrock `bedrock-runtime` uses `global.anthropic.claude-sonnet-5-6`. In Microsoft Foundry, choose the hosting option; the default, Hosted on Azure, lacks some features.
- **Default effort (from Sonnet 5.5, 5, 4.6):** a request that sets no effort level runs at `medium`, down from `high`.
- **Thinking summaries** arrive only after the reasoning ends.
- **Thinking block carry-over:** to Sonnet 5.6, reasoning carries over from Sonnet 5.5 or earlier, Opus 5.5 or earlier, and Haiku 5.5 or earlier; from Sonnet 5.6 only to Opus 5.6. Blocks work only in the account that produced them or a linked one.
- **Context editing:** no warning before `clear_tool_uses_20250919` clears old tool results.
- **Removed tools:** dropping a tool mid-conversation counts as an edit; use a `tool_removal` block (beta).
- **Rate limits:** shared with Claude Sonnet 5.5 on the Claude API; the model has its own ramp limit.
- **Fallback models:** if you name your own or redeem a fallback credit, the permitted models are `claude-sonnet-5-5` and `claude-sonnet-5`. Server-side fallback uses `fallbacks: "default"` with the `server-side-fallback-2026-07-01` beta header.
- **From Sonnet 4.6, 4.5, 4, or Haiku 4.5:** about 30% more tokens (new tokenizer), larger per-image limits (2,576px long edge, 4,784 visual tokens), no Priority Tier.
- **From Sonnet 5, 4.6, 4.5, 4, or Haiku 4.5:** the minimum cacheable prompt drops to 512 tokens.
- **Recommended:** start effort at `medium` (`low` if your code ran without thinking); remove `context-1m-2025-08-07` and `interleaved-thinking-2025-05-14`; replace `fine-grained-tool-streaming-2025-05-14` with `eager_input_streaming: true`.
- Claude Code: `/claude-api list what breaks moving to claude-sonnet-5-6. Don’t edit code.` checks what would break.
- Source: https://platform.claude.com/docs/en/models/sonnet-5-6/migration-guide (retrieved 2026-12-23).

## Related

- [What's new in Claude Sonnet 5.6](./whats-new-sonnet-5-6.md)
- [Migration guide](./migration-guide.md)
- [Models overview](./overview.md)

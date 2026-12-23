<!-- source: https://platform.claude.com/docs/en/models/opus-5-6/migration-guide / last verified: 2026-12-23 -->

# Claude Opus 5.6 migration guide

Code changes for moving to Claude Opus 5.6 from Claude Opus 5.5, Opus 5, Opus 4.8, Opus 4.7, Opus 4.6, Opus 4.5, Opus 4.1, Claude Sonnet 5.5, Sonnet 5, or Sonnet 5.6.

## Signature / Usage

A request that meets every request requirement:

```python
client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-opus-5-6",
    max_tokens=4096,
    messages=[
        {
            "role": "user",
            "content": "Analyze the trade-offs between microservices and monolithic architectures",
        }
    ],
    output_config={"effort": "medium"},
)

for block in response.content:
    if block.type == "text":
        print(block.text)
```

Forced tool use returns a 400 error (change for Claude Opus 5, Claude Sonnet 5, and earlier; Claude Opus 5.5 already rejects it):

```python
client.messages.create(
    model="claude-opus-5-6",
    max_tokens=1024,
    # turn on strict tool use
    tools=[{**tool, "strict": True} for tool in tools],
    tool_choice={"type": "auto"},
    messages=[
        {
            "role": "user",
            "content": "What is the weather in Paris? Use the get_weather tool.",
        }
    ],
)
```

## Options / Props

Request requirements (every starting model):

| Requirement | Rule |
| --- | --- |
| Data retention | Meet the 30-day data retention requirement, or be eligible to use the model with ZDR. |
| Thinking | Omit `thinking` or send `{"type": "adaptive"}`. |
| History | When you send thinking blocks back, keep earlier turns unchanged. |
| Tool choice | `auto` (default) or `none`. |
| Sampling parameters | Omit `temperature`, `top_p`, and `top_k`. |
| Prefill | Don't end `messages` with a prefilled assistant turn. |
| Computer use | Declare the `computer_toolset_20260801` toolset, not an earlier tool version. |
| Advisor tool (beta) | Use a supported advisor. The API rejects Sonnet models, Haiku models, and Opus models before Claude Opus 5. |
| Fallback models (beta) | Name only permitted fallback models: `claude-opus-5-5`, `claude-opus-5`, `claude-opus-4-8`. |

Breaking changes by starting model:

| Change | Applies when migrating from |
| --- | --- |
| 30-day data retention is required, except for eligible organizations (400 on the Claude API; 403 on Google managed Google Cloud) | All |
| Editing earlier turns returns an error by default | All |
| `thinking: {"type": "disabled"}` returns 400 | Opus 5, 4.8, 4.7, 4.6, 4.5, 4.1, Sonnet 5 |
| `thinking: {"type": "between_tools"}` returns 400 | Sonnet 5.5 |
| `thinking: {"type": "enabled", "budget_tokens": N}` returns 400 | Opus 4.6, 4.5, 4.1 |
| Responses can start with thinking blocks | Opus 5, 4.8, 4.7, 4.6, 4.5, 4.1, Sonnet 5.5, 5 |
| `tool_choice` `any` / `tool` returns 400 | Opus 5, 4.8, 4.7, 4.6, 4.5, 4.1, Sonnet 5 |
| `temperature` / `top_p` / `top_k` can return 400 | Opus 4.6, 4.5, 4.1 |
| Prefill returns 400 | Opus 4.5, 4.1 |
| New `schema_enforcement_failed` stop reason (Amazon Bedrock returns an error) | Opus 5.5, 5, 4.8, 4.7, 4.6, 4.5, 4.1, Sonnet 5.5, 5 |
| Most nonstandard schema keywords (such as `nullable`) return 400 | Opus 5.5, 5, 4.8, 4.7, 4.6, 4.5, 4.1, Sonnet 5.5, 5 |
| `output_format` can return an error; use `output_config.format` | Opus 4.5, 4.1 |
| Computer use requires the toolset | Opus 5, 4.8, 4.7, 4.6, 4.5, 4.1, Sonnet 5 |
| Computer use on Amazon Bedrock: `computer_20251124` returns 400 | Opus 5.5, Sonnet 5.5 |
| Only `text_editor_20250728` is accepted | Opus 4.1 |
| Some MCP server names (such as `localhost:8080`) return 400 | Opus 5.5, 5, 4.8, 4.7, 4.6, 4.5, 4.1, Sonnet 5.5, 5 |
| `speed: "fast"` returns an error where fast mode isn't available (including on the Claude API; see Notes) | Opus 5.5, 5, 4.6 |
| Batch `max_tokens` above 128,000 returns an error, even with `output-300k-2026-03-24` | Opus 5.5, 5, 4.8, 4.7, 4.6, Sonnet 5.5, 5 |
| Handle the `model_context_window_exceeded` stop reason | Opus 4.1 |

If you can't avoid editing earlier turns, send the header `anthropic-beta: thinking-binding-controls-2026-08-01` and add `block_binding` to `thinking`:

```json
{
  "thinking": {
    "type": "adaptive",
    "block_binding": { "prefix_mismatch_behavior": "drop_block" }
  }
}
```

## Notes

- **Model ID:** `claude-opus-5-6` (no date suffix, no alias). Amazon Bedrock `bedrock-runtime` uses `global.anthropic.claude-opus-5-6`; if `bedrock-mantle` doesn't list the model, call `bedrock-runtime`. In Microsoft Foundry the model is hosted only on Anthropic.
- **Data retention:** Enterprise Frontier Safeguards ZDR can use the model; with Legacy ZDR, check eligibility before moving traffic. Enabling 30-day retention for a workspace applies to the whole workspace.
- **Other changes (from Opus 5, 4.8, 4.7, 4.6, 4.5, Sonnet 5.5, 5):** default effort drops from `high` to `medium`. Claude Opus 5.5 already defaults to `medium`.
- **Thinking summaries** arrive only after the reasoning ends.
- **Thinking block carry-over:** to Opus 5.6, reasoning carries over from Opus 5.5, Sonnet 5.6, Haiku 5.5, and earlier models in those classes, and, among Claude Fable and Claude Mythos models, only from Fable 5.2 and Mythos 5.2. From Opus 5.6 it carries over to no other model.
- **Account binding:** replay stored conversations through the account that produced them.
- **Compaction (beta):** set `max_tokens` to at least 16,000 on requests that can compact (at least 64,000 at `xhigh` / `max`).
- **Context editing (beta):** there's no warning before tool results are cleared.
- **System messages / responses:** open a system message that follows tool results with an introductory line; handle responses with no `text` block.
- **Fast mode:** Claude Opus 5.6 has it only on Claude Models on Google Cloud (Anthropic managed) and Claude Models on Google Cloud (Google managed). It isn't available on the Claude API, so code that sends `speed: "fast"` to Claude Opus 5.5 there fails after a switch to Claude Opus 5.6. Stay on Claude Opus 5.5, or remove `speed` (and the `fast-mode-2026-02-01` beta header, if sent) to run at standard speed; for Claude Managed Agents, remove `speed` from the agent's `model` object. On Microsoft Foundry, keep the `claude-opus-5-5-fast` deployment for fast mode.
- **Rate limits:** shared with Claude Opus 5.5 on the Claude API; the model has its own ramp limit.
- **Refusals:** check `stop_reason: "refusal"` and `stop_details.category`. Categories include `bio`, `frontier_llm`, `cryptanalysis`, `cyber`. Server-side fallback needs the `server-side-fallback-2026-07-01` beta header; `general_harms` and `reasoning_extraction` refusals stand even with named fallback models.
- **Recommended:** test several effort levels; at `xhigh` / `max` start `max_tokens` at 128,000 for agentic coding or 64,000 for other work and stream; reply to mixed server / client tool turns with only `tool_result` blocks; review prompts.
- Claude Code: `/claude-api list what breaks moving to claude-opus-5-6. Don’t edit code.` checks what would break.
- Source: https://platform.claude.com/docs/en/models/opus-5-6/migration-guide (retrieved 2026-12-23).
- Source: https://platform.claude.com/docs/en/build-with-claude/fast-mode (platforms with fast mode, retrieved 2026-12-23).

## Related

- [What's new in Claude Opus 5.6](./whats-new-opus-5-6.md)
- [Migration guide](./migration-guide.md)
- [Models overview](./overview.md)

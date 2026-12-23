<!-- source: https://platform.claude.com/docs/en/models/fable-5-2/migration-guide / last verified: 2026-12-23 -->

# Claude Fable 5.2 and Claude Mythos 5.2 migration guide

Migrating Messages API code to `claude-fable-5-2` / `claude-mythos-5-2` from Claude Fable 5.1, Claude Mythos 5.1, Claude Opus 5.6, Claude Opus 5.5, or an earlier Claude Fable, Mythos, or Opus model. Claude Managed Agents users usually change only the agent's `model` field (and the advisor's `model`, and remove `speed: "fast"` if set).

## Signature / Usage

```python
model = "claude-fable-5-1"  # Before
model = "claude-fable-5-2"  # After
```

```python
model = "claude-mythos-5-1"  # Before
model = "claude-mythos-5-2"  # After
```

```python
model = "claude-opus-5-5"  # Before
model = "claude-fable-5-2"  # After
```

Error returned when a request fails the prefix check:

```text
messages.5.content.0: Invalid `signature` in `thinking` block. The block is bound to a different conversation. Remove the block, or set `thinking.block_binding.prefix_mismatch_behavior` to "drop_block". That setting requires the `thinking-binding-controls-2026-08-01` value in the `anthropic-beta` header.
```

## Notes

- Source: https://platform.claude.com/docs/en/models/fable-5-2/migration-guide (retrieved 2026-12-23). The same URL pattern under `fable-5-1/migration-guide` now serves this guide; the earlier 5.1 guide is kept in `migration-fable-5-1.md`.
- **Baseline (both models):** adaptive thinking always on (`disabled` and `budget_tokens` return 400); all five effort levels, default `high`; prefill returns 400; omit `temperature` / `top_p` / `top_k`; forced `tool_choice` (`any` / `tool`) returns 400 (`auto` and `none` are supported); structured outputs unavailable in CMEK organizations; 1M context, up to 128k output; $8 / $40 per MTok with cache reads $0.20 (Fable 5.1 / Mythos 5.1: $10 / $50, cache reads $0.25); 30-day data retention required (not under Legacy ZDR unless expressly authorized; a request from an organization or workspace without it returns 400 `invalid_request_error`); not supported on Priority Tier; fast mode supported by both models (platforms differ; see the fast mode guide). Claude Fable 5.2 has its own rate limit (separate from the one Fable 5.1 and Fable 5 share); Mythos 5.2 shares one limit with Mythos 5.1 and Mythos 5.
- **From Fable 5.1 (mostly drop-in), four breaking changes:** (1) failed prefix checks return 400; (2) Fable 5.1 cannot read Fable 5.2 thinking blocks (Fable 5.2 reads Fable 5.1's; Claude Opus 5.6 can read Fable 5.2's), so a router or fallback moving a conversation from Fable 5.2 to Fable 5.1 runs without that reasoning (`reason: "model_binding_mismatch"` with the `thinking-binding-controls-2026-08-01` header); (3) `computer_20251124` returns 400 except on Amazon Bedrock (declare `computer_toolset_20260801`, drop the beta header, send the entry with no `name` or display dimensions; on Bedrock InvokeModel send `computer-use-2025-11-24` in `anthropic_beta`); (4) the advisor must be `claude-fable-5-2` or `claude-mythos-5-2` (changing it is an edit to `tools`, so do it in new conversations; a Fable 5.2 advisor returns its advice encrypted; setting the advisor's `model` to `claude-fable-5-2` works with every executor model).
- **Prefix check test:** run a session with the `thinking-binding-controls-2026-08-01` beta header and `prefix_mismatch_behavior: "drop_block"`, log `input_transformations`, and fix every `prefix_binding_mismatch` entry; then choose a production setting (`"error"` default, or `"drop_block"` as a stopgap because dropping blocks can raise output tokens). An unpinned MCP connector tool list changing between requests counts as an edit for Fable 5.2 blocks (not for Fable 5.1 / Opus 5.5 blocks).
- **Fable 5.1 behavior changes:** prompt lines asking for less thinking do not stop thinking at `medium` and above (lower the effort instead); at `xhigh` / `max` the model can start subagents to review its own work (cost); a small `max_tokens` can end with `stop_reason: "max_tokens"` after a `thinking` block and before any text. Fable 5.2 can also return the `"cryptanalysis"` refusal category.
- **Mythos 5.2 from Mythos 5.1:** confirm organization access first; failed prefix checks return 400 (a breaking change on Amazon Bedrock); Mythos 5.2 reads Mythos 5.1's blocks but not the reverse; a Mythos 5.2 executor accepts only a Mythos 5.2 or Fable 5.2 advisor; same `computer_20251124` change; $8 / $40 per MTok.
- **From Claude Opus 5.6:** most of the Opus 5.5 steps apply (same prices, rate limits, and default effort), with `claude-opus-5-6` as the ID you replace. Fable 5.2 can't read Opus 5.6 thinking blocks, so the API drops them without an error (finish such a conversation on Opus 5.6 if it needs them); a switch from Fable 5.2 to Opus 5.6 keeps the reasoning. Code that passes the prefix check on Opus 5.6 doesn't need to test it again. If you use fast mode, check its availability for each model's platforms.
- **Amazon Bedrock:** the model ID is `global.anthropic.claude-fable-5-2` or `us.anthropic.claude-fable-5-2`, served only by the `bedrock-runtime` endpoint.
- **From Opus 5.5:** Opus 5.5 and Fable 5.2 share always-on adaptive thinking and the 400 on forced tool choice. Changes: 30-day retention required (otherwise every request returns 400 on the Claude API); prefix check; Opus 5.5 cannot read Fable 5.2 blocks (Fable 5.2 reads Opus 5.5's); Fable 5.2 runs safety classifiers, so handle every `stop_details.category` (including `cryptanalysis`) (`fallbacks: "default"` in beta needs the `server-side-fallback-2026-07-01` header); $8 / $40 vs $4 / $20 per MTok (cache reads $0.20 on both); fast mode $16 / $80 vs $8 / $40 (remove `speed: "fast"` on platforms where fast mode is not listed, and in Managed Agents; on Microsoft Foundry use a `claude-fable-5-2-fast` deployment); structured outputs unavailable in CMEK organizations; default effort `high` vs `medium` (set `effort` explicitly); stricter advisor pairing; Fable 5.2's rate limit is separate with lower token limits at each tier.
- **From Fable 5 / Mythos 5:** forced tool choice now returns 400 (also on token counting; keep `auto` plus `strict: true`, use JSON outputs, or append a mid-conversation system message naming the tool after the latest user turn); the prefix check; Fable 5 cannot read Fable 5.2 blocks; `computer_20251124`; advisor pairing; Fable 5.2 is not on Priority Tier (Fable 5 is); price $8 / $40 vs $10 / $50 with cache reads $0.20 vs $1; per-message effort (beta) via a `role: "system"` message avoids cache loss.
- **From Opus 5 / Opus 4.8 or earlier:** thinking cannot be disabled (400 at any effort); forced tool choice returns 400; the prefix check applies; Opus 5 cannot read Fable 5.2 blocks; text between tool calls arrives as progress-update `thinking` blocks (set `thinking.display` to `"updates"`, beta, to receive it as text); from Opus 4.8 or earlier thinking runs on requests that omit it (select content blocks by `type`, not `content[0].text`), the minimum cacheable prompt is 512 tokens (1,024 on Opus 4.8), and Priority Tier is not supported. Step-by-step lists for these paths are on the official page and are not transcribed here.
- Claude Code: `/claude-api migrate this project to claude-fable-5-2` applies model ID swaps and parameter changes.

## Related

- [What's new in Claude Fable 5.2](./whats-new-fable-5-2.md)
- [Claude Fable 5.1 and Claude Mythos 5.1 migration guide](./migration-fable-5-1.md)
- [Migration guides](./migration-guide.md)
- [Models overview](./overview.md)

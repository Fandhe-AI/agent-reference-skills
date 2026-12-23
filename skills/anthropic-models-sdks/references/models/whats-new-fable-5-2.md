<!-- source: https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2 / last verified: 2026-12-23 -->

# What's new in Claude Fable 5.2

Breaking changes, feature support, pricing, and availability for Claude Fable 5.2 and Claude Mythos 5.2, compared with Claude Fable 5.1 and Claude Mythos 5.1. For most workloads start with the latest Claude Opus model, and move to Claude Fable 5.2 when evals on a Claude Opus model at higher effort still do not meet requirements.

## Signature / Usage

| Model | Claude API ID | Description | Availability |
| --- | --- | --- | --- |
| Claude Fable 5.2 | `claude-fable-5-2` | For demanding reasoning and long-horizon agentic work | All customers on the Claude API (other platforms: see Notes) |
| Claude Mythos 5.2 | `claude-mythos-5-2` | Same capabilities as Claude Fable 5.2 | Organizations verified through Anthropic's verification programs, such as the Cyber Verification Program |

Shared specs: 1M token context window (default and maximum), 128k max output tokens, adaptive thinking always on (control depth with `effort`), the tokenizer introduced with Claude Opus 4.7.

```python
model = "claude-fable-5-1"  # Before
model = "claude-fable-5-2"  # After
```

## Options / Props

| Base input | 5m cache writes | 1h cache writes | Cache reads | Output |
| --- | --- | --- | --- | --- |
| $8 / MTok | $10 / MTok | $16 / MTok | $0.20 / MTok | $40 / MTok |

Prices are shared by Claude Fable 5.2 and Claude Mythos 5.2 (Claude Fable 5.1 / Mythos 5.1: $10 / $50 per MTok). Cache reads are 0.025x the base input price. Batch processing is $4 input / $20 output per MTok; fast mode is $16 input / $80 output per MTok.

## Notes

- Source: https://platform.claude.com/docs/en/models/fable-5-2/whats-new-fable-5-2 (retrieved 2026-12-23).
- **Four changes from Claude Fable 5.1 can break code:** (1) a request that fails the prefix check returns a 400 error (message contains `The block is bound to a different conversation`); (2) most models can't read Claude Fable 5.2 thinking blocks (besides Fable 5.2 and Mythos 5.2, only Claude Opus 5.6 can), so a switch back to Fable 5.1 drops them without an error; (3) the earlier `computer_20251124` tool returns a 400 `invalid_request_error` on every platform except Amazon Bedrock (use the `computer_toolset_20260801` toolset); (4) with the advisor tool (beta), a Fable 5.2 or Mythos 5.2 executor accepts only a Fable 5.2 or Mythos 5.2 advisor (any other advisor, including Fable 5.1 / Mythos 5.1, returns a 400).
- **Prefix check:** it tests whether anything before a thinking block (`system`, `tools`, every earlier message) changed since the model produced it. Nothing changes for Claude Code, claude.ai, Claude Managed Agents, or the Claude Agent SDK. For your own code, keep `system` and `tools` constant, only append to `messages`, and send each assistant turn back exactly as returned. To drop affected blocks instead of failing, send the `thinking-binding-controls-2026-08-01` beta header and set `thinking.block_binding.prefix_mismatch_behavior` to `"drop_block"` (each dropped block is listed in a top-level `input_transformations` array); treat it as a stopgap because dropping blocks can raise output tokens.
- **Thinking-block readers:** on the Claude API and Claude Models on Google Cloud (Google managed), Fable 5.2 / Mythos 5.2 read each other's blocks and blocks from Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.1, Mythos 5.1, Opus 5, Fable 5, Mythos 5 and earlier Opus / Sonnet / Haiku models; a switch from Claude Opus 5.6 or Claude Sonnet 5.6 drops the reasoning. From Fable 5.2 / Mythos 5.2, only Claude Opus 5.6 and each other can read their blocks; blocks a model cannot read are dropped before the model receives them (request succeeds, dropped blocks are not billed). Blocks also work only in the account that produced them or a linked account (`reason: "organization_binding_mismatch"`).
- **Thinking and tool choice:** `thinking: {"type": "enabled"}` with `budget_tokens` and `thinking: {"type": "disabled"}` return a 400; forced tool use (`tool_choice` `any` / `tool`) returns a 400 `invalid_request_error`. Keep `tool_choice: {"type": "auto"}` with `strict: true`, or use JSON outputs. In a CMEK organization structured outputs (strict tool use and JSON outputs) are not available for these models.
- **Feature support:** all five effort levels (`low` / `medium` / `high` / `xhigh` / `max`, default `high`); compaction on demand (beta, header `compact-2026-09-04`); mid-conversation tool changes (beta, header `inline-tools-2026-09-15`, or `mid-conversation-tool-changes-2026-07-01` for changes that name a tool by reference); computer use via `computer_toolset_20260801`; fast mode for Fable 5.2 on the Claude API, Claude Models on Google Cloud (Anthropic managed and Google managed) and Claude in Microsoft Foundry (deployments hosted on Anthropic, model ID `claude-fable-5-2-fast`). Claude Mythos 5.2 also has fast mode in Messages API requests; see the fast mode guide for its platforms.
- **Behavior differences:** prompt lines asking for less thinking do not stop thinking at `medium` effort and above (use a lower effort); a turn can end before long multistep work is done (more often at `low` / `medium`); a prompt that does not say who owns the code tends to add to existing structure and report nearby problems; long runs of tool calls can pass with little user-facing text; subagent delegation depends on the harness and can account for a large part of session cost; style rules are followed closely.
- **Refusals and fallback:** declined requests return HTTP 200 with `stop_reason: "refusal"` and a `stop_details` object; server-side fallback (`fallbacks: "default"`) is in beta on the Claude API and Claude Models on Google Cloud (Anthropic managed); no recommended fallback exists for categories such as `reasoning_extraction`, so the refusal stands.
- **Availability:** Fable 5.2 is `claude-fable-5-2` on the Claude API, Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed and Google managed) and Claude in Microsoft Foundry (Anthropic infrastructure), and `global.anthropic.claude-fable-5-2` / `us.anthropic.claude-fable-5-2` on Amazon Bedrock (`bedrock-runtime` endpoint only). Mythos 5.2 uses `claude-mythos-5-2` / `global.anthropic.claude-mythos-5-2` on the same platforms except Claude Platform on AWS. Both require 30-day data retention, are not available under Legacy ZDR unless expressly authorized, and are Covered Models.
- Model-specific prompting patterns are on the official page "Prompting Claude Fable 5.2" (not transcribed in this skill).

## Related

- [Claude Fable 5.2 and Claude Mythos 5.2 migration guide](./migration-fable-5-2.md)
- [What's new in Claude Fable 5.1](./whats-new-fable-5-1.md)
- [Models overview](./overview.md)
- [Pricing](../pricing-lifecycle/pricing.md)

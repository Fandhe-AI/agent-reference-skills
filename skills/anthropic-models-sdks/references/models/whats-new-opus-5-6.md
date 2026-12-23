<!-- source: https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6 / last verified: 2026-12-23 -->

# What's new in Claude Opus 5.6

Breaking changes, behavior differences, new capabilities, feature support, and refusals when moving from Claude Opus 5.5 to Claude Opus 5.6, built for long-running agentic coding and knowledge work.

## Signature / Usage

| Model | Claude API ID | Pricing (input / output) | Default effort | Retirement |
| --- | --- | --- | --- | --- |
| Claude Opus 5.6 | `claude-opus-5-6` | $4 / $20 per MTok | `medium` | Not sooner than December 21, 2027 |

Claude Opus 5.6 accepts the same thinking, effort, and tool choice settings as Claude Opus 5.5. Let Claude check what would break:

```text
/claude-api list what breaks moving to claude-opus-5-6. Don’t edit code.
```

## Options / Props

Breaking changes for code written for Claude Opus 5.5:

| Change | Behavior |
| --- | --- |
| 30-day data retention is required, except for eligible organizations | A request that doesn't meet the requirement returns a 400 error on the Claude API, and a 403 error on Claude Models on Google Cloud (Google managed) until data sharing is turned on. Claude Opus 5.5 has no such requirement. |
| Editing earlier turns returns an error by default | A Messages API request that fails the prefix check returns a "bound to a different conversation" 400 error. |
| New stop reason for rare schema mismatches | A response can have `stop_reason: "schema_enforcement_failed"` (structured outputs and strict tool use). Amazon Bedrock returns an error instead. |
| Most nonstandard schema keywords return an error | Keywords that aren't part of JSON Schema, such as `nullable`, return a 400 error. |
| Computer use on Amazon Bedrock requires the toolset | `computer_20251124` returns a 400 error; use `computer_toolset_20260801`. |
| Some MCP server names return an error | For example, `localhost:8080` fails because it contains a colon. |
| Fast mode requests can return an error | Setting `speed: "fast"` returns an error when fast mode isn't available for the request, which includes every request on the Claude API (see Notes). |
| Extended batch output isn't available | The `output-300k-2026-03-24` beta header has no effect; `max_tokens` over the standard limit returns an error. |

| Platform | Model ID |
| --- | --- |
| Claude API | `claude-opus-5-6` |
| Amazon Bedrock (`bedrock-runtime`) | `global.anthropic.claude-opus-5-6` |
| Claude Platform on AWS | `claude-opus-5-6` |
| Claude Models on Google Cloud (Anthropic managed) | `claude-opus-5-6` |
| Claude Models on Google Cloud (Google managed) | `claude-opus-5-6` |
| Microsoft Foundry | `claude-opus-5-6` |

## Notes

- **Effort:** same five levels as Claude Opus 5.5, but a level doesn't mean the same amount of thinking on each. Start at `medium`, the default on both.
- **Thinking summaries:** with `display: "summarized"`, each summary is returned after the reasoning ends (Claude Opus 5.5 streams it during the reasoning). The API sends an empty `thinking_delta` event about once a second while the model thinks.
- **Model switches:** Claude Opus 5.6's thinking blocks don't carry over to other models; the API drops them. It reads thinking blocks from Claude Opus 5.5, Claude Sonnet 5.6, Claude Fable 5.2, and Claude Mythos 5.2.
- **Accounts:** Claude Opus 5.6's thinking blocks work only in the account that produced them or a linked one.
- **Compaction (beta):** summaries are longer than Claude Opus 5.5's, so leave room in `max_tokens`.
- **Context editing (beta):** Claude Opus 5.6 gets no warning before old tool results are cleared.
- **Tool calls:** server and client tools are called in the same response more often than on Claude Opus 5.5.
- **Working style:** research can read more than the task needs, writing is more concise, and tool calls can start before the plan is stated.
- **Speed note:** the API adds a short note to the system prompt telling the model its approximate writing speed. No request parameter turns it off; it isn't billed, but counts toward the context window and any task budget.
- **New capabilities:** builds 3D scenes, simulations, and animated explainers by writing code; reasons about how physical parts fit and work together.
- **Feature support:** higher schema complexity limits (256 strict tools per request, compared with 20 on Claude Opus 5.5); thinking titles with `display: "titles"` (beta on Claude 4 and later).
- **Fast mode:** Claude Opus 5.6 has it only on Claude Models on Google Cloud (Anthropic managed) and Claude Models on Google Cloud (Google managed). It isn't available on the Claude API. Claude Opus 5.5 has it on the Claude API.
- **Refusals:** more refusals than Claude Opus 5.5 are possible in `"bio"`, `"frontier_llm"`, and `"cryptanalysis"` categories. If your application tells the model about a refusal and continues, it might say the refusal looks mistaken.
- **Fallback:** server-side fallback (beta) can retry on Claude Opus 5.5, in addition to Claude Opus 5 and Claude Opus 4.8. `"general_harms"` and `"reasoning_extraction"` refusals are never retried.
- Source: https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6 (retrieved 2026-12-23).
- Source: https://platform.claude.com/docs/en/build-with-claude/fast-mode (platforms with fast mode, retrieved 2026-12-23).

## Related

- [Claude Opus 5.6 migration guide](./migration-opus-5-6.md)
- [Models overview](./overview.md)
- [What's new in Claude Sonnet 5.6](./whats-new-sonnet-5-6.md)
- [What's new in Claude Opus 5.5](./whats-new-opus-5-5.md)

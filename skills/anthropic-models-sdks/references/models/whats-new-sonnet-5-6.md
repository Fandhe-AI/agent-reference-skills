<!-- source: https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6 / last verified: 2026-12-23 -->

# What's new in Claude Sonnet 5.6

Breaking changes, behavior differences, feature support, and refusals when moving from Claude Sonnet 5.5 to Claude Sonnet 5.6, the best combination of speed and intelligence for well-scoped coding, agent, and enterprise workloads.

## Signature / Usage

| Model | Claude API ID | Pricing (input / output) | Default effort | Retirement |
| --- | --- | --- | --- | --- |
| Claude Sonnet 5.6 | `claude-sonnet-5-6` | $2 / $10 per MTok | `medium` | Not sooner than December 21, 2027 |

Let Claude check what would break:

```text
/claude-api list what breaks moving to claude-sonnet-5-6. Don’t edit code.
```

The setting that turns thinking off on Claude Sonnet 5.5, `thinking: {"type": "between_tools"}`, returns a 400 error. The message starts with this sentence:

```text
"thinking.type.between_tools" is not supported for this model.
```

## Options / Props

Breaking changes for code written for Claude Sonnet 5.5:

| Change | Behavior |
| --- | --- |
| Thinking can't be disabled | `between_tools` returns a 400 error. Omit `thinking` or send `{"type": "adaptive"}`. |
| Responses can start with thinking blocks | No API error, but thinking counts toward `max_tokens`, and progress updates between tool calls come back empty by default. |
| Editing earlier turns returns an error by default | A Messages API request that fails the prefix check returns a "bound to a different conversation" 400 error. |
| New stop reason for rare schema mismatches | A response can have `stop_reason: "schema_enforcement_failed"`. Amazon Bedrock returns an error instead. |
| Most nonstandard schema keywords return an error | Keywords such as `nullable` return a 400 error. |
| Computer use requires the toolset | `computer_20251124`, which Claude Sonnet 5.5 accepts on Amazon Bedrock, returns a 400 error; use `computer_toolset_20260801`. |
| The advisor tool (beta) accepts fewer advisors | A Claude Sonnet 5.5 advisor returns a 400 error. |
| Some MCP server names return an error | For example, `localhost:8080` fails because it contains a colon. |
| Extended batch output isn't available | The `output-300k-2026-03-24` beta header has no effect. |

| Platform | Model ID |
| --- | --- |
| Claude API | `claude-sonnet-5-6` |
| Amazon Bedrock (`bedrock-runtime`) | `global.anthropic.claude-sonnet-5-6` |
| Claude Platform on AWS | `claude-sonnet-5-6` |
| Claude Models on Google Cloud (Anthropic managed) | `claude-sonnet-5-6` |
| Claude Models on Google Cloud (Google managed) | `claude-sonnet-5-6` |
| Microsoft Foundry | `claude-sonnet-5-6` |

## Notes

- **Effort:** the default is `high` on Claude Sonnet 5.5 and `medium` on Claude Sonnet 5.6. To stay at `high`, set it explicitly.
- **Thinking summaries:** with `display: "summarized"`, each summary is returned after the reasoning ends.
- **Model switches:** Claude Sonnet 5.6's thinking blocks carry over only to Claude Opus 5.6. It reads thinking blocks from Claude Opus 5.5 and Claude Opus 5; a conversation that moves from Claude Opus 5.6 doesn't keep its reasoning.
- **Context editing (beta):** Claude Sonnet 5.6 gets no warning before old tool results are cleared.
- **Speed note:** the API adds a short note to the system prompt telling the model its approximate writing speed. No request parameter turns it off; it isn't billed, but counts toward the context window and any task budget.
- **Feature support:** 256 strict tools per request (20 on Claude Sonnet 5.5); thinking titles with `display: "titles"` (beta on Claude 4 and later).
- **Refusals:** more `"bio"` refusals are possible than on Claude Sonnet 5.5, and research that might help break deployed cryptography can be refused with `"cryptanalysis"`, a category Claude Sonnet 5.5 doesn't return.
- **Fallback:** server-side fallback (beta) can retry on Claude Sonnet 5.5, in addition to Claude Sonnet 5. With `fallbacks: "default"`, `"bio"` and `"cryptanalysis"` refusals go to Claude Sonnet 5.5. `"general_harms"` and `"reasoning_extraction"` refusals are never retried.
- Source: https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6 (retrieved 2026-12-23).

## Related

- [Claude Sonnet 5.6 migration guide](./migration-sonnet-5-6.md)
- [Models overview](./overview.md)
- [What's new in Claude Opus 5.6](./whats-new-opus-5-6.md)
- [What's new in Claude Sonnet 5.5](./whats-new-sonnet-5-5.md)

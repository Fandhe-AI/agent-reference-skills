<!-- source: https://platform.claude.com/docs/en/release-notes/system-prompts/overview / last verified: 2026-12-23 -->

# System prompts (claude.ai release notes)

Release notes for the core system prompts used by [claude.ai](https://claude.ai) and the Claude iOS/Android apps. These updates apply only to Claude's consumer surfaces and do **not** apply to the Claude API.

## Signature / Usage

Excerpt from the Claude Opus 5.6 page (entry December 21, 2026):

```text
Claude is accessible via an API and Claude Platform. The most recent publicly available models are Claude Fable 5.2, Claude Opus 5.6 (the currently selected model), Claude Sonnet 5.6, and Claude Haiku 5.5. They use the API model strings 'claude-fable-5-2', 'claude-opus-5-6', 'claude-sonnet-5-6', and 'claude-haiku-5-5'.
```

Per-model pages: `https://platform.claude.com/docs/en/release-notes/system-prompts/claude-<model>` (for example `claude-opus-5-6`, `claude-sonnet-5-6`, `claude-fable-5-2`).

The published prompts cover product information, refusal handling, child safety instructions, tone and formatting guidelines, user wellbeing considerations, and the model's knowledge cutoff.

## Notes

- The web interface (claude.ai), desktop apps, and mobile apps use a system prompt at the start of every conversation. It provides up-to-date information, such as Anthropic's current models and products, and encourages behaviors such as discussing topics factually and objectively. Anthropic updates it periodically.
- For current models, these pages publish one version of the core system prompt, used in some chats with web search turned off. Other chats, including those with web search turned on, use other versions, which the pages don't publish.
- The release notes are split into one page per model (the overview page is a card index). Some models have multiple dated entries on their pages.
- Entries by model, in the order of the overview cards (dates are the entry headings on each per-model page):
  - Claude Opus 5.6 — December 21, 2026 (knowledge cutoff: end of Oct 2026)
  - Claude Sonnet 5.6 — December 21, 2026 (knowledge cutoff: end of Oct 2026)
  - Claude Fable 5.2 — November 9, 2026 (knowledge cutoff: end of June 2026)
  - Claude Haiku 5.5 — November 9, 2026, October 26, 2026 and October 7, 2026
  - Claude Sonnet 5.5 — November 9, 2026, October 27, 2026, October 7, 2026 and September 28, 2026
  - Claude Opus 5.5 — November 9, 2026, October 27, 2026 and September 22, 2026
  - Claude Fable 5.1 — November 13, 2026, October 30, 2026 and September 1, 2026 (knowledge cutoff: end of Jun 2026)
  - Claude Opus 5 — November 9, 2026, October 30, 2026 and July 24, 2026 (knowledge cutoff: end of May 2026)
  - Claude Sonnet 5 — November 9, 2026, October 30, 2026 and June 30, 2026 (knowledge cutoff: end of Jan 2026)
  - Claude Fable 5 — November 9, 2026, October 30, 2026 and June 9, 2026 (knowledge cutoff: end of Jan 2026)
  - Claude Opus 4.8 — November 9, 2026, October 30, 2026 and May 28, 2026 (knowledge cutoff: end of Jan 2026)
  - Claude Opus 4.7 — November 9, 2026, October 30, 2026 and April 16, 2026
  - Claude Sonnet 4.6 — November 9, 2026, October 14, 2026, October 7, 2026 and February 17, 2026
  - Claude Opus 4.6 — November 9, 2026, October 30, 2026 and February 5, 2026
  - Claude Opus 4.5 — November 9, 2026, January 18, 2026 and November 24, 2025
  - Claude Haiku 4.5 — November 9, 2026, October 23, 2026, October 7, 2026, January 18, 2026, November 19, 2025, and October 15, 2025
  - Claude Sonnet 4.5 — January 18, 2026, November 19, 2025, and September 29, 2025
  - Claude Opus 3 — May 29, 2026 and July 12, 2024
  - Older cards on the overview: Claude Opus 4.1, Claude Opus 4, Claude Sonnet 4, Claude Sonnet 3.7, Claude Sonnet 3.5, Claude Haiku 3.5, Claude Haiku 3.
- Knowledge cutoffs are not listed on the overview; the values here come from each per-model page's `<knowledge_cutoff>` block: end of Oct 2026 for Opus 5.6 / Sonnet 5.6, end of June 2026 for Haiku 5.5 / Sonnet 5.5 / Opus 5.5 / Fable 5.1 / Fable 5.2, end of May 2026 for Opus 5, and end of Jan 2026 for Sonnet 5 / Fable 5 / Opus 4.8 / Opus 4.7.
- Source: <https://platform.claude.com/docs/en/release-notes/system-prompts/overview> and each per-model page's `## <date>` headings and `<knowledge_cutoff>` block (retrieved 2026-12-23).
- Full verbatim system prompt text is not reproduced in this reference (the per-model pages are long). For the exact wording of an entry, read the per-model page directly at the URL pattern above.

## Related

- [Overview](./overview.md)

<!-- source: https://platform.claude.com/docs/en/release-notes/system-prompts/overview / last verified: 2026-12-10 -->

# System prompts (claude.ai release notes)

Release notes for the core system prompts used by [claude.ai](https://claude.ai) and the Claude iOS/Android apps. These updates apply only to Claude's consumer surfaces and do **not** apply to the Claude API.

## Signature / Usage

```text
Latest entries:
  Claude Fable 5.1  — November 13, 2026
  Claude Fable 5.2  — November 9, 2026 (cutoff: end of June 2026)
  Claude Haiku 5.5 / Sonnet 5.5 / Opus 5.5 / Fable 5 / Opus 5 / Sonnet 5 / Opus 4.8 / 4.7 / 4.6 / 4.5 / Sonnet 4.6 / Haiku 4.5 — November 9, 2026
  Claude Fable 5.1  — October 30, 2026 (also Opus 5, Sonnet 5, Fable 5, Opus 4.8 / 4.7 / 4.6 on this date)
  Claude Sonnet 5.5 — October 27, 2026 (also Opus 5.5)
  Claude Haiku 5.5  — October 26, 2026

Per-model pages: https://platform.claude.com/docs/en/release-notes/system-prompts/claude-<model>
  e.g. /claude-haiku-5-5, /claude-sonnet-5-5, /claude-opus-5-5, /claude-fable-5-1, /claude-fable-5-2

Covers: product information, refusal handling, child safety instructions,
tone and formatting guidelines, user wellbeing considerations, and the
model's knowledge cutoff.
```

## Notes

- The system prompt is periodically updated to improve Claude's responses; it injects context such as the current date at the start of every conversation and encourages behaviors like formatting code snippets in Markdown.
- The release notes are split into one page per model (the overview page is a card index). Some models have multiple dated entries on their pages.
- Entries by model, in the order of the overview cards (dates are the entry headings on each per-model page):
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
- Knowledge cutoffs are not listed in the overview's entry list; the per-model pages' `<knowledge_cutoff>` blocks (re-read 2026-12-10) give the values quoted in the Source line below, including end of Jan 2026 for Claude Opus 4.7.
- Source: https://platform.claude.com/docs/en/release-notes/system-prompts/overview and each per-model page's `## <date>` headings (retrieved 2026-12-10; entry dates re-read from the `## <date>` headings of every per-model page). The Fable 5.2 knowledge-cutoff statement is from `claude-fable-5-2`; the per-model pages' `<knowledge_cutoff>` blocks (re-read 2026-12-10) give end of Jun 2026 for Haiku 5.5 / Sonnet 5.5 / Opus 5.5 / Fable 5.1, end of May 2026 for Opus 5, and end of Jan 2026 for Sonnet 5 / Fable 5 / Opus 4.8 / Opus 4.7.
- Full verbatim system prompt text is not reproduced in this reference (the per-model pages are long). For the exact wording of an entry, read the per-model page directly at the URL pattern above.

## Related

- [Overview](./overview.md)

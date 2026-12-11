---
source: https://docs.grok.com/build/agents-window/security-review
---

# Security review in your agent

Use the `/review-security` or `/review` skills to run Security Review from your agent before you push the code.

## Signature / Usage

```text
/review-security
/review
```

## Notes

- What diff is reviewed: by default, `/review-security` reviews your branch changes, every change relative to the base branch, including committed and uncommitted changes. Ask it to review only your uncommitted changes when you want narrower feedback.
- Against which branch: `/review-security` compares against your default base branch. When your base branch isn't the default (such as `main`), tell the agent which branch to compare against or let it infer from the context.
- `/review` and `/review-security` are available in Grok Build 3.7+, at cursor.com/agents, and in the legacy CLI (`cursor-agent`).
- These are Grok Build / Cursor-side skills, distinct from Claude Code and OpenAI Codex features (see the anthropic-claude-code* and openai-codex skills).
- Source: https://docs.grok.com/build/agents-window/security-review (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [security-review.md](./security-review.md)
- [bugbot-review-options.md](./bugbot-review-options.md)

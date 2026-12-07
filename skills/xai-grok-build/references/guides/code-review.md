---
source: https://docs.grok.com/build/agents-window/guides/code-review
---

# Reviewing code with Grok Build

Self-review before PRs, automated review with Bugbot, reviewing others' PRs, and encoding review standards in rules files.

## Signature / Usage

Bugbot rules live in `.cursor/BUGBOT.md` (not at the repository root):

```text
# Review Standards

## Test coverage
If the PR modifies files in {server/**, api/**} and there are no changes
in {**/*.test.*, tests/**}, flag as needing tests.

## Security-sensitive areas
If the PR modifies files in {auth/**, payments/**, security/**},
add a comment requesting security review.

## Common patterns to enforce
- Flag .Result or .Wait() in async code (use await instead)
- Flag TODO comments without linked issues
- Flag new dependencies without justification in PR description
```

Agents Window review context in `.cursor/rules/review.mdc`:

```text
# Review Context

## Patterns to check
- Error handling: All async operations should use try/catch or the Result pattern
- Validation: Public API endpoints must validate input before processing
- Logging: Operations that can fail should log before and after with correlation IDs

## Files to reference
- src/utils/errors.ts shows our error handling pattern
- src/middleware/validation.ts shows our validation approach

## Known areas of risk
- The legacy UserService has implicit null returns; always check for null
- Payment operations must be idempotent; check for duplicate handling
```

## Notes

- Self-review: ask the agent to review changes for bugs, edge cases, and surprises; compare against patterns elsewhere in the codebase. Prompts that work well can become custom commands (for example a `/review` command).
- Bugbot reviews PRs automatically on push and looks for logic errors (null references, race conditions, missing error handling, security issues), unlike linters.
- Reviewing others' PRs: use Ask mode (`Shift+Tab`, then select Ask) to understand a PR, trace connections, check edge cases, and check against `@.cursor/rules/`.
- MCP integrations can pull linked issues and related PRs into a review.
- The source keeps `.cursor/` paths and cursor.com Marketplace links verbatim; the relationship to Grok Build is not stated.
- Distinct from Claude Code, OpenAI Codex, and OpenCode review features; this page describes Grok Build and its Bugbot only.
- Source: https://docs.grok.com/build/agents-window/guides/code-review (retrieved 2026-12-07)

## Related

- [Understanding unfamiliar code](./code-understanding.md)
- [Debugging](./debugging.md)
- [Generating tests](./test-generation.md)

---
source: https://docs.grok.com/build/agents-window/learn/creating-features
---

# Developing features

Plan first, use test-driven development with agents, convert designs to code, and always give the agent ways to verify its work.

## Signature / Usage

An editable plan produced by Plan Mode:

```markdown
# Notification preferences

## Overview
Add a notification preferences page to user settings. Users can toggle email, push, and in-app notifications per category (marketing, product updates, security alerts). Preferences stored in the database with optimistic UI updates.

## Approach
- Follow the existing settings page layout in src/pages/Settings.tsx
- Use the UserPreferences table with a JSONB column for notification config
- Reuse our existing Toggle component from the UI library

## Tasks
- [x] Add notification_preferences column to UserPreferences table
- [ ] Create NotificationPreferences component following Settings.tsx patterns
- [ ] Add API route at app/api/user/notifications/route.ts
- [ ] Wire up optimistic updates using our existing useOptimistic hook
- [ ] Add tests for preference toggling and API validation
```

## Notes

- Plan Mode researches the codebase, asks clarifying questions, and produces an editable step-by-step plan. If the result misses the mark, revert and refine the plan instead of patching with follow-ups.
- TDD with agents: write tests first (be explicit about TDD), confirm they fail, commit the tests, ask the agent to make them pass without modifying the tests, commit the code.
- Design to code: paste screenshots or mockups; connect the Figma MCP server; the integrated browser lets the agent verify visual output.
- Verification signals: tests, type checking, linters, and browser tools or MCP servers. Without verification you spend more time on corrections.
- The TDD prompt bodies are empty in the retrieved source text.
- Distinct from Claude Code, OpenAI Codex, and OpenCode plan modes; Plan Mode here is a Grok Build feature.
- Source: https://docs.grok.com/build/agents-window/learn/creating-features (retrieved 2026-12-07)

## Related

- [Finding and fixing bugs](./finding-fixing-bugs.md)
- [Reviewing and testing code](./reviewing-testing.md)

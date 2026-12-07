---
source: https://docs.grok.com/build/agents-window/guides/test-generation
---

# Generating tests with Grok Build

Generate tests that match existing patterns, run-and-fix loops, tests from requirements, E2E and QA automation, and Bugbot rules that require tests.

## Signature / Usage

Testing conventions in `.cursor/rules/testing.mdc`:

```text
# Testing Conventions

## Framework
- Use Jest with React Testing Library for frontend
- Use pytest with fixtures for backend
- Mock external services, never make real API calls in tests

## Structure
- One test file per source file, named *.test.ts or *_test.py
- Group tests with describe blocks by method or behavior
- Use arrange-act-assert pattern

## Examples to follow
- src/services/__tests__/AuthService.test.ts (good example of service tests)
- src/components/__tests__/Button.test.tsx (good example of component tests)
```

Bugbot rule requiring tests:

```text
If the PR modifies files in {server/**, api/**, backend/**} and there are no changes in {**/*.test.*, **/__tests__/**, tests/**}, then:
- Add a blocking Bug titled "Missing tests for backend changes"
- Body: "This PR modifies backend code but includes no accompanying tests."
- Apply label "quality"
```

## Notes

- Enable Auto-run so Grok Build executes tests and fixes failures in a loop.
- Tests as a safety net: generate tests that lock in current behavior before refactoring; generate tests for unfamiliar code to learn what it does.
- Tests from requirements: generate tests from acceptance criteria or tickets (MCP can pull requirements from Jira).
- E2E: Playwright, Cypress, Selenium, pytest, Jest; specify the framework in rules. QA teams can automate manual test cases and build regression suites.
- Fixing failing tests in CI: the Grok Build TUI (`grok`) can fix CI failures from a headless run; see the source's link to headless scripting.
- Getting started: start with one file, create a testing rules file, use the run-and-fix loop, review generated tests, add Bugbot rules.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; rules, Auto-run, and Bugbot here are Grok Build features.
- Source: https://docs.grok.com/build/agents-window/guides/test-generation (retrieved 2026-12-07)

## Related

- [Reviewing code](./code-review.md)
- [Reviewing and testing code (Learn)](../learn/reviewing-testing.md)

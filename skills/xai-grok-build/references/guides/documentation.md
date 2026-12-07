---
source: https://docs.grok.com/build/agents-window/guides/documentation
---

# Generating documentation with Grok Build

Generate READMEs, onboarding docs, design documents, PRDs, OpenAPI specs, and compliance documentation from code, and keep docs current through review rules.

## Signature / Usage

Documentation checks as Bugbot rules:

```text
# Documentation checks

When reviewing PRs:
- If public API changes, require API docs update
- If new features are added, require README updates
- Flag outdated code comments that reference changed behavior
- Require JSDoc on new exported functions
```

Documentation conventions in `.cursor/rules/documentation.mdc`:

```text
# Documentation Conventions

## READMEs
- Use sentence case for headings
- Include a "Quick Start" section that gets someone running in 5 minutes
- Code examples should be complete and runnable

## Code comments
- Use JSDoc for all exported functions
- Document "why" not "what" in inline comments
- Don't comment obvious code

## API documentation
- Use OpenAPI 3.0 format
- Include example requests and responses
- Document error responses, not just success cases
```

## Notes

- Sections: READMEs and project docs; onboarding docs; design documents reverse-engineered from code; PRDs and specs for handoffs; API documentation (compare docs against route handlers); keeping documentation current; compliance and audit documentation.
- MCP integrations connect external documentation systems (Confluence, Jira, Notion).
- Getting started: start with what is missing, generate then edit, set documentation rules, connect external systems, make docs part of code review with Bugbot rules.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; MCP and Bugbot here are Grok Build features.
- Source: https://docs.grok.com/build/agents-window/guides/documentation (retrieved 2026-12-07)

## Related

- [Understanding unfamiliar code](./code-understanding.md)
- [Reviewing code](./code-review.md)

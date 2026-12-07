---
source: https://docs.grok.com/build/agents-window/guides/code-understanding
---

# Understanding unfamiliar code with Grok Build

Ask questions about a codebase, trace flows, generate Mermaid diagrams, use git history for intent, and onboard to a new project.

## Signature / Usage

Capture what you learn in a rules file such as `.cursor/rules/codebase-context.mdc`:

```text
# Codebase Context

## Architecture
- This is a monorepo with three main packages: api, web, and shared
- The API uses Express with TypeORM
- The web client is Next.js

## Common patterns
- To add a new API endpoint, see src/api/routes/users.ts as an example
- Database migrations are in src/api/migrations
- Services handle business logic, repositories handle data access

## Gotchas
- The legacy auth system is in src/api/auth/legacy. Don't modify it.
- Some older services use callbacks instead of async/await
- The UserDAO exists for backwards compatibility; prefer UserRepository
```

## Notes

- Use Ask mode (press `Shift+Tab` and select Ask) to explore without editing files. Reference files directly, for example `@src/services/PaymentProcessor.ts`.
- Mermaid diagrams (sequence diagrams, flowcharts) render directly in Grok Build.
- For microservices, open multiple repositories in the same workspace so Grok Build can search across them.
- Web search is automatic when external documentation is needed; MCP integrations (for example a database or Figma MCP) add external context.
- Git history and git blame can explain why code is the way it is.
- Cloud Agents can run extended investigations (for example mapping an entire authentication system) while you do other work.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; MCP and rules here are Grok Build features.
- Source: https://docs.grok.com/build/agents-window/guides/code-understanding (retrieved 2026-12-07)

## Related

- [Reviewing code](./code-review.md)
- [Debugging](./debugging.md)
- [Understanding your codebase (Learn)](../learn/understanding-your-codebase.md)

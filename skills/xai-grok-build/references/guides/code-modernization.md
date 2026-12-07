---
source: https://docs.grok.com/build/agents-window/guides/code-modernization
---

# Modernizing legacy code with Grok Build

Using Grok Build for framework upgrades, bulk file transformations, language/platform migrations (JSP to React, COBOL, .NET Framework to .NET Core), and refactoring at scale.

## Signature / Usage

Start with Plan Mode (`Shift+Tab`, then select Plan), and capture target patterns in a rules file such as `.cursor/rules/migration.mdc`:

```text
# Angular 16 Migration

When updating Angular code:
- Use standalone components, not NgModules
- Use the new inject() function instead of constructor injection
- Use signals for reactive state where possible
- Keep existing naming conventions for components and services

When updating RxJS:
- Import operators from 'rxjs' not 'rxjs/operators'
- Replace deprecated operators (switchMap stays, but pluck becomes map)
```

A COBOL-oriented rules file from the same guide:

```text
# COBOL Migration Rules

## Data type mappings
- PIC 9(n) -> number (or BigInt for n > 15)
- PIC X(n) -> string
- PIC S9(n)V9(m) COMP-3 -> Decimal (use decimal.js library)

## Common patterns
- PERFORM VARYING -> for loop
- EVALUATE TRUE -> switch statement or if-else chain
- 88-level conditions -> enum or boolean properties

## Business rules to preserve
- Account numbers are always validated with check digit (see validateAccountNumber)
- Date fields use YYYYMMDD format internally, convert to ISO 8601 for APIs
- Negative amounts use trailing sign convention in files
```

A .NET Core migration rules file:

```text
# .NET Core Migration Rules

## Patterns to follow
- Use dependency injection via IServiceCollection
- Replace HttpContext.Current with IHttpContextAccessor
- Use async/await throughout, no .Result or .Wait()
- Configuration via IOptions<T> pattern

## Files to reference
- src/Services/UserService.cs (already migrated, good example)
- src/Controllers/BaseController.cs (shows new controller pattern)

## Common gotchas
- Session state works differently. See SessionHelper.cs for our approach
- Our custom auth filter needs the new middleware pattern
```

## Notes

- Execute in phases so a break can be traced to one change. Plans can be saved to `.cursor/plans/` to share with a team.
- Bulk changes combine codebase search, file editing, terminal access (run build/tests), and web search. Be specific about scope: which files, what condition triggers a change, what the change is, and what else needs updating.
- Language migrations: work module by module; test each converted module against the original output; the first few converted-and-committed files act as reference implementations.
- Refactoring at scale: extract shared code (ask for the patterns first), apply patterns retroactively, and use Ask mode to understand code before changing it.
- Getting started: start with Plan Mode, pick a contained migration first, create a rules file, commit hand-converted examples.
- Example prompts in the source include "Upgrade from Angular 12 to Angular 16. Identify all breaking changes we need to address." and "Convert this COBOL copybook to TypeScript interfaces."
- The source uses `.cursor/` paths verbatim; the relationship between Cursor and Grok Build is not stated in the source.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; rules files here are Grok Build rules, not CLAUDE.md or AGENTS.md.
- Source: https://docs.grok.com/build/agents-window/guides/code-modernization (retrieved 2026-12-07)

## Related

- [Understanding unfamiliar code](./code-understanding.md)
- [Generating tests](./test-generation.md)

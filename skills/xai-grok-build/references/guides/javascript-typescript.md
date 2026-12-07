---
source: https://docs.grok.com/build/agents-window/guides/javascript-typescript
---

# JavaScript & TypeScript

Recommended extensions, Grok Build features for JS/TS (Tab, automatic imports, lint fixing, integrated browser), and framework support.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/guides/web-development

```text
---
description: Implementing designs and building UI
---
- reuse existing UI components from `/src/components/ui`. these are the primitives we can build with
- create new components by orchestrating ui components if you can't find any existing that solves the problem
- ask the human how they want to proceed when there are missing components and designs
```

## Notes

- Essential extensions: ESLint (required for AI-powered lint fixing), JavaScript and TypeScript Language Features, Path Intellisense.
- Features: context-aware Tab completions, automatic imports, Composer guidance across multiple files.
- Automatic linting resolution: after the agent makes changes it reads linter output (ESLint, Biome, others) and tries to fix lint errors.
- Integrated browser: opens the local dev server, reads console logs, inspects network traffic, and uses screenshots and accessibility snapshots.
- Framework support with recommended extensions: React and Next.js (React Developer Tools), Vue.js (Vue Language Features), Angular (Angular Language Service), Svelte (Svelte for VS Code), backend frameworks Express and NestJS.
- Extension links use `cursor:extension/...` URIs in the source.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/guides/javascript-typescript (retrieved 2026-12-07)

## Related

- [Web development](./web-development.md)
- [Python](./python.md)

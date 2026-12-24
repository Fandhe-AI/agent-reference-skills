---
source: https://docs.grok.com/build/agents-window/rules
---

# Rules

Rules provide system-level instructions to Agent. They bundle prompts, scripts, and more together, making it easy to manage and share workflows across your team. This page covers the Agents Window; for the Terminal UI see AGENTS.md and rules in the Terminal UI (https://docs.grok.com/build/features/project-rules).

## Signature / Usage

Project rules live in `.cursor/rules` as `.mdc` files:

```bash
.cursor/rules/
  react-patterns.mdc       # Recognized as a project rule
  api-guidelines.md        # Ignored (wrong extension)
  frontend/                # Organize rules in folders
    components.mdc
```

Rule file format (frontmatter plus content):

```text
---
description: "This rule provides standards for frontend components and API validation"
alwaysApply: false
---

...rest of the rule content
```

Always applied:

```text
---
alwaysApply: true
---

- All source files must include the company copyright header
- When you are unsure about implementation details, read the relevant
  source files before proposing changes
- Never modify generated files in the `dist/` or `build/` directories
```

Auto-attached by file pattern:

```text
---
globs: src/components/**/*.tsx
alwaysApply: false
---

- Use named exports, not default exports
- Co-locate styles in a module CSS file next to the component
- Keep components under 200 lines. Extract subcomponents into the same
  directory when a file grows beyond that
- Prefer composition over prop drilling. Pass children or render props
  instead of threading data through multiple layers
```

Agent-selected based on description:

```text
---
description: RPC service conventions and patterns for the backend
alwaysApply: false
---

- Define each service in its own file under `src/services/`
- Always validate inputs at the service boundary before passing data
  to internal functions
- Return structured error objects with a `code` and `message` field,
  never throw raw strings
- Read `@service-template.ts` for the standard boilerplate before
  creating a new service
```

Manual, only via @-mention:

```text
---
alwaysApply: false
---

- Every database migration must have both `up` and `down` functions
  so it can be fully reversed
- Never alter a column type in-place. Add a new column, backfill,
  then drop the old one in a separate migration
- Read `@migration-template.sql` for the expected file structure
  before writing a migration
```

Nested `AGENTS.md`:

```bash
project/
  AGENTS.md              # Global instructions
  frontend/
    AGENTS.md            # Frontend-specific instructions
    components/
      AGENTS.md          # Component-specific instructions
  backend/
    AGENTS.md            # Backend-specific instructions
```

`AGENTS.md` content:

```text
# Project Instructions

## Code Style

- Use TypeScript for all new files
- Prefer functional components in React
- Use snake_case for database columns

## Architecture

- Follow the repository pattern
- Keep business logic in service layers
```

User rule example:

```text
Please reply in a concise style. Avoid unnecessary repetition or filler language.
```

## Options / Props

### Rule types

| Rule Type | Description |
| :--- | :--- |
| `Always Apply` | Apply to every chat session |
| `Apply Intelligently` | When Agent decides it's relevant based on description |
| `Apply to Specific Files` | When file matches a specified pattern |
| `Apply Manually` | When @-mentioned in chat (e.g., `@my-rule`) |

### Frontmatter interaction

| `alwaysApply` | `description` | `globs` | Behavior |
| :------------ | :------------ | :------- | :------- |
| `true` | — | — | Always included. Globs and description are ignored. |
| `false` | — | provided | Auto-attached when a matching file is in context. |
| `false` | provided | omitted | Agent reads the description and pulls the rule in when relevant. |
| `false` | omitted | omitted | Included only when you `@`-mention the rule in chat. |

### Glob pattern examples

| Pattern | Matches |
| :------ | :------ |
| `*` | Any single file name segment |
| `**` | Any number of directories (recursive) |
| `*.ts` | All `.ts` files in the root |
| `**/*.ts` | All `.ts` files in any directory |
| `src/**` | All files anywhere under `src/` |
| `src/**/*.tsx` | All `.tsx` files anywhere under `src/` |
| `docs/**/*.md, docs/**/*.mdx` | `.md` and `.mdx` files under `docs/` (comma-separated) |
| `tailwind.config.*` | `tailwind.config` with any extension |

Separate multiple patterns in `globs` with commas.

### Differences between surfaces

| | Agents Window | Terminal UI |
|---|---|---|
| Files read | `.mdc` files in `.cursor/rules` | `*.md` files in `.grok/rules/`, plus `*.md` and `.mdc` files in `.cursor/rules/` and `*.md` files in `.claude/rules/` for compatibility |
| Plain `.md` in `.cursor/rules` | Ignored: no frontmatter to carry `description`, `globs`, or `alwaysApply` | Read |
| `.mdc` in `.cursor/rules` | Read | Read, except in subfolders |
| Activation | Four rule types: always, auto-attached by `globs`, agent-requested by `description`, or manual | `.md` and always-apply `.mdc` rules load every session, in full. `.mdc` rules with `globs` or a `description` load as a pointer to the file; manual ones don't load |

## Notes

- Four rule types: Project Rules (`.cursor/rules`, version-controlled), User Rules (global to your Grok Build environment, used by Agent (Chat); defined in **Customize → Rules**), Team Rules (managed from the dashboard; Team and Enterprise plans), and `AGENTS.md`.
- Rule contents are included at the start of the model context. Project rules must use the `.mdc` extension. The Terminal UI also reads the `.mdc` rules in `.cursor/rules`, except those in subfolders.
- File mentions in a rule (for example `@migration-template.sql`) tell Agent where to look; the file's contents are not inlined into the prompt. Put anything that must always be in context directly in the rule body.
- Create a rule with `/create-rule` in chat, or from **Customize** > **Rules** > **New** next to your project.
- Best practices: keep rules under 500 lines; split large rules; provide concrete examples or referenced files; avoid vague guidance; reuse rules; reference files instead of copying contents. Avoid copying entire style guides, documenting every command, edge-case instructions, and duplicating the codebase. You can tag `@cursor` on a GitHub issue or PR to have Agent update a rule.
- Source examples (prose): frontend components (Tailwind, Framer Motion, component naming conventions) and API validation (zod, return types with zod schemas, export types generated from schemas); Express service template (`@express-service-template.ts`) and React component template (`@component-template.tsx`); automating app analysis (`npm run dev`, console logs, performance suggestions) and documentation generation; adding a new setting in Grok Build (property in `@reactiveStorageTypes.ts`, default in `INIT_APPLICATION_USER_PERSISTENT_STORAGE` in `@reactiveStorageService.tsx`, toggle in `@settingsBetaTab.tsx` or `@settingsGeneralTab.tsx`).
- Team rules: created and enforced from the Grok Dashboard (https://grok.com/dashboard/rules). **Enable this rule immediately** (unchecked saves a draft). **Enforce this rule** makes it required and not disableable in Customize; otherwise members can toggle it off under **Team Rules**. Team Rules are free-form text (no folder structure), support glob patterns (rules without a glob apply to every conversation), apply to Agent (Chat) across all repositories. Precedence: Team Rules, then Project Rules, then User Rules; all applicable rules are merged and earlier sources win on conflict. AI guidance should not be your only security control.
- Importing rules from a repository: package them in a plugin and publish through a marketplace (**From GitHub Repository** in Customize; the repository needs a `.cursor-plugin/marketplace.json`), or add it as a team marketplace.
- `AGENTS.md` is a plain markdown file in the project root (and subdirectories) without metadata. Nested `AGENTS.md` files apply when working with files in that directory or its children; instructions combine with parent directories, with more specific ones taking precedence.
- FAQ: if a rule isn't applied, check the rule type (`Apply Intelligently` needs a description; `Apply to Specific Files` needs a matching pattern). Rules do not impact Tab or other AI features. You can ask the agent to create a rule.
- The source text still contains Cursor names and paths (`.cursor/rules`, `.cursor-plugin/marketplace.json`, `@cursor`).
- Distinct from Claude Code (CLAUDE.md and rules), OpenAI Codex, and OpenCode rules; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/rules (retrieved 2026-12-24)

## Related

- [Skills](./skills.md)
- [Plugins](./plugins.md)
- [Customize](./customize.md)

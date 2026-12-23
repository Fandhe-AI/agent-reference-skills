---
source: https://antigravity.google/docs/rules
---

# Rules

Persistent instructions, coding standards, and architectural constraints that Antigravity discovers from the filesystem and injects into the agent's context.

## Signature / Usage

```markdown
---
trigger: model_decision
description: "Apply these guidelines whenever writing or reviewing database migrations or SQL schema changes."
---

# Database Migration Rules

1. Never drop or rename a column in a single deployment; use an expand-and-contract migration.
2. Always add `CONCURRENTLY` when creating indexes on existing tables in PostgreSQL.
```

```markdown
---
trigger: glob
globs: "*.proto, **/*.pb.go"
description: "Protobuf schema design and backward-compatibility rules."
---

# Protobuf Conventions

* Never reuse a deleted field number; always mark both the field number and name as `reserved`.
```

## Options / Props

Frontmatter keys for rules in `.agents/rules/`:

```yaml
---
trigger: model_decision       # Required: always_on | model_decision | glob | manual
description: "..."            # Required for model_decision; recommended for all rules
globs: "*.ts, *.tsx"          # Required for glob (singular `glob:` is also accepted)
---
```

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `trigger` | `string` | **Yes** | Controls how and when the rule activates: `model_decision`, `always_on`, `glob`, or `manual`. |
| `description` | `string` | **Required** for `model_decision` | Concise summary of when the rule applies. Antigravity injects this summary into the prompt index for `model_decision` rules, and uses it as fallback context if an `always_on` rule exceeds the token budget. |
| `globs` _(or `glob`)_ | `string` | **Required** for `glob` | Comma-separated file glob patterns (for example, `"*.py, *_test.py"`). Wrap patterns starting with `*` in quotes so YAML does not treat `*` as an alias anchor. |

### Activation modes

| `trigger` | Behavior |
| --- | --- |
| `model_decision` | Best for detailed domain guides. Antigravity injects only the rule's path and `description` upfront (progressive disclosure). The agent reads the full rule on demand when your task matches the description. |
| `always_on` | Always active in scope. Antigravity injects the full content into the system prompt on every turn. Prefer placing `always_on` rules directly in `AGENTS.md` when you do not need frontmatter. |
| `glob` | File-pattern scoped. Automatically activates when the agent interacts with files matching any comma-separated pattern in `globs`. |
| `manual` | Explicit `@` mention only. Antigravity never loads these rules automatically; it adds the rule to your message only when you `@`-mention it. The Antigravity CLI doesn't support rule mentions. |

## Notes

- Available on: Antigravity App, Antigravity CLI, Web, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- Rule vs. skill: write a rule for constraints and invariants (for example, "Always use `zod` for validation"); write a skill for multi-step workflows.
- Rules are cumulative: Antigravity discovers rules in your workspace (including parent folders up to the repository root) and your global configuration, and combines all of them into the prompt.
- Directory-scoped locations loaded at each level: `<dir>/AGENTS.md` or `<dir>/GEMINI.md`; `<dir>/.agents/AGENTS.md` or `<dir>/.agents/GEMINI.md`; `<dir>/.agents/rules/*.md` (and legacy `<dir>/.agent/rules/*.md`). Antigravity doesn't load rules from subfolders below the workspace folder, even when the agent reads or edits files there.
- Global rules: standalone files (no frontmatter needed, always active) `~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md`, `~/.gemini/config/AGENTS.md`, or `~/.gemini/config/GEMINI.md`; modular global rules (YAML frontmatter required) `~/.gemini/config/rules/*.md`.
- Flat directory scanning: only immediate `.md` children of `.agents/rules/` are scanned; files in subdirectories (such as `.agents/rules/frontend/react.md`) are ignored unless registered in `.agents/rules.json`.
- `AGENTS.md` and `GEMINI.md` don't require frontmatter and are kept continuously active (`always_on`). An optional leading YAML block with a `description` (or `summary` as a fallback) gives Antigravity a summary to use if the rule is demoted under the 20,000-token rules budget. Every `.md` file inside `rules/` must start with YAML frontmatter declaring a valid `trigger`. A file that omits frontmatter or uses an unrecognized `trigger` (such as camelCase `alwaysOn` or `modelDecision`) is silently discarded.
- Remote Agents load `AGENTS.md` and `GEMINI.md` in attached GitHub repositories and in the persistent remote `~/.gemini` directory automatically.
- Distinct from rules/instructions in Claude Code (anthropic-claude-code* skills; `CLAUDE.md`), OpenAI Codex (openai-codex), OpenCode (opencode-usage), and Gemini CLI (google-gemini-cli). Antigravity reads `AGENTS.md` and `GEMINI.md` but adds its own `trigger` frontmatter and `.agents/rules/` directory.
- Source: https://antigravity.google/docs/rules (retrieved 2026-12-23)

### Rules by surface

- Antigravity App: workspace rules in `AGENTS.md`, `GEMINI.md`, or `.agents/rules/*.md` in a project folder or any parent up to the repository root; global rules in `~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md`, `~/.gemini/config/AGENTS.md`, `~/.gemini/config/GEMINI.md`, or `~/.gemini/config/rules/*.md`. To inspect: **Plugins** (left sidebar) > **Installed** > expand **Skills & Rules** > filter to **Rules**; project-scoped rules under **Settings** > **Projects** > **Customizations**.
- Antigravity CLI: workspace and directory rules in the folder where you start `agy` or any parent up to the repository root; global rules as above (`~/.gemini/config/rules/*.md`); plugin rules automatically activated from `~/.gemini/config/plugins/<plugin-folder>/rules/`.
- Antigravity IDE and extensions: **…** menu in the agent side panel > **Customizations** > **Rules** tab > **+ Global** or **+ Workspace**; workspace rules as above; global rules in `~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md`, or `~/.gemini/config/rules/*.md`.

## Related

- [rule-includes-and-limits.md](./rule-includes-and-limits.md)
- [agent-skills.md](./agent-skills.md)
- [customization-discovery.md](./customization-discovery.md)

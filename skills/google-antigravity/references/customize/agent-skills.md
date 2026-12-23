---
source: https://antigravity.google/docs/skills
---

# Agent skills

Skills are an open-standard way to extend the agent: a folder containing a `SKILL.md` file with instructions the agent follows for specific tasks.

## Signature / Usage

```text
my-skill/
├── SKILL.md       # Required skill instructions and metadata
├── references/    # Optional detailed docs loaded on demand
├── scripts/       # Optional executable scripts
├── examples/      # Optional reference implementations
└── resources/     # Optional templates, schemas, or data files
```

```yaml
---
name: code-review
description: Reviews code changes for bugs, style issues, and best practices. Use when reviewing pull requests or checking code quality.
---

# Code Review Skill

When reviewing code, follow these steps:

## Review checklist

1. **Correctness**: Verify that the code satisfies specifications.
2. **Edge cases**: Ensure error conditions and boundaries are handled.
3. **Style**: Follow project naming and architectural patterns.
4. **Performance**: Identify potential bottlenecks or inefficiencies.
```

## Options / Props

Frontmatter fields:

| Field | Required | Description |
| --- | --- | --- |
| `name` | No | A unique identifier for the skill (lowercase, hyphens for spaces). Defaults to the folder name if not provided. |
| `description` | Yes | A clear description of what the skill does and when to use it. This is what the agent sees when deciding whether to apply the skill. |
| `disable-slash-command` | No | Boolean (default `false`). When set to `true`, hides the skill from the `/` slash command menu and disables `/<skill-name>` invocation while keeping the skill discoverable and usable by the agent automatically. |

Size limits and token budgets:

| Limit | Threshold | Behavior |
| --- | --- | --- |
| **Per-read file ceiling** | 800 lines or 45 KiB (`46,080` bytes) | When the agent activates a skill on demand (autonomously or via `/<skill-name>`), each file read returns at most 800 lines or 46,080 bytes. Content past that threshold requires extra read calls and risks being missed. |
| **Preloaded body limit** | 24 KB (`24,000` bytes) | When Antigravity parses and inlines a skill body directly (for example, for preloaded skills), it truncates the Markdown body after YAML frontmatter at 24,000 bytes from the bottom, keeping the top of the file. Plugin validation also warns when a `SKILL.md` body exceeds 24,000 bytes. |
| **Aggregate customization budget** | 20,000 tokens | All active user skills share a 20,000-token customization budget with custom subagents, workflows, and MCP tools (separate from the 20,000-token rules budget). Built-in skills don't count against this budget. Each user skill counts its name, path, and `description` toward this budget. When exceeded, Antigravity evicts the largest items first, reducing evicted skills to name-only entries without descriptions. |
| **Recommended standard bounds** | `name`: 64 chars, `description`: 1,024 chars, body: under 500 lines | Recommended by the Agent Skills open standard for cross-tool portability and reliable single-read loading. |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web, IDE extensions (VS Code, Visual Studio, Eclipse, JetBrains, Android Studio, Zed, Xcode), Antigravity IDE.
- Progressive disclosure: (1) Discovery: on every turn the agent sees a list of available skills with names and descriptions; (2) Activation: if a skill looks relevant, the agent reads the full `SKILL.md`; (3) Execution: the agent follows the instructions. You can mention a skill by name to ensure it's used.
- Antigravity defaults to `.agents/skills` but keeps backward compatibility for `.agent/skills`.
- Remote Agents load repository skills committed under `.agents/skills` in attached GitHub repositories and personal skills uploaded in **Customizations** > **Skills**, alongside the built-in `/env-setup` skill. Skills installed only on your local machine aren't available in remote sessions.
- Source contradiction (kept verbatim on both pages): this page lists `name` as optional (defaults to the folder name), while the plugin authoring guide lists `name` as required and says it must match the parent directory name. See plugin-component-skills-and-mcp.md.
- How to fit within limits: offload deep content to `references/` (one level deep, linked from `SKILL.md` with a note on when to read each file); extract repeatable logic into `scripts/`; split broad skills into focused ones; trim boilerplate; keep `description` concise because every description counts toward the shared 20,000-token budget on every turn.
- Best practices: keep skills focused; write clear descriptions (third person, with keywords); add negative triggers ("Don't use for...", "Don't trigger when...") naming the right alternative in parentheses, in a single sentence at the end of `description`; encourage running scripts with `--help` first rather than reading source; include decision trees for complex skills.
- Negative-trigger example from the source:

```yaml
---
name: database-migrations
description: >-
  Creates, validates, and applies PostgreSQL schema migrations using Prisma.
  Use when adding tables, altering columns, or writing migration scripts.
  Don't use for ad-hoc read queries, seed data, or ORM query debugging
  (use the database-query skill instead).
---
```

- Antigravity's skills follow the Agent Skills open standard but are a separate product from Claude Code Agent Skills (anthropic-claude-code-extend), OpenAI Codex skills (openai-codex), OpenCode skills (opencode-usage), and Gemini CLI skills (google-gemini-cli); locations, limits, and frontmatter handling differ.
- Source: https://antigravity.google/docs/skills (retrieved 2026-12-23)

## Related

- [skill-locations.md](./skill-locations.md)
- [rules.md](./rules.md)
- [plugin-component-skills-and-mcp.md](./plugin-component-skills-and-mcp.md)
- [customization-discovery.md](./customization-discovery.md)

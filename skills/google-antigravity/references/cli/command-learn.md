---
source: https://antigravity.google/docs/commands/learn
---

# /learn

Capture what the agent learned in this session (a correction, a missed constraint, a working setup) and persist it as a rule or skill through a reviewable proposal.

## Signature / Usage

```text
/learn
```

```prompt
/learn always run vitest with --pool=forks in this repo
```

```prompt
/learn save the database transaction retry pattern we just used as a project rule
```

## Options / Props

Where `/learn` saves knowledge:

| Type | Workspace scope | Global scope |
| --- | --- | --- |
| **Rule** | `AGENTS.md` or `GEMINI.md` in the workspace folder or `.agents/`, or `.agents/rules/<name>.md` | `~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md`, `~/.gemini/config/AGENTS.md`, `~/.gemini/config/GEMINI.md`, or `~/.gemini/config/rules/<name>.md` |
| **Skill** | `.agents/skills/<name>/SKILL.md` | `~/.gemini/config/skills/<name>/SKILL.md` |

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- The agent finds the lesson (explicit corrections, failed attempts versus the eventual fix), classifies it as a **rule** (guardrail, constraint, formatting invariant) or **skill** (reusable multi-step procedure, flag combination, cheat sheet), prefers updating an existing rule or skill over creating a duplicate, and never edits configuration files immediately. If nothing reusable was revealed it says so and exits.
- Mandatory proposal workflow: schema check of existing rules and skills (or the built-in customizations guide); a `learning_proposal.md` artifact stating classification, rationale, and exact additions or diffs; your review (inline comments); apply only after explicit approval. The agent chooses workspace or global scope and confirms the location in the proposal.
- Files inside a `rules/` directory require YAML frontmatter with a valid `trigger`; `AGENTS.md` and `GEMINI.md` don't use frontmatter and are always active (see https://antigravity.google/docs/rules).
- Skills are procedures loaded on demand that can run as `/<skill-name>` slash commands.
- These are Antigravity rules and skills; they are separate from Claude Code Agent Skills (SKILL.md, anthropic-claude-code-extend), OpenAI Codex skills (openai-codex), and OpenCode skills (opencode-usage). The workspace path `.agents/skills/` is also the directory this repository's distribution tooling installs skills into for Codex and OpenCode.
- Source: https://antigravity.google/docs/commands/learn (retrieved 2026-12-07)

## Related

- [command-agy-customizations.md](./command-agy-customizations.md)
- [reference-slash-commands.md](./reference-slash-commands.md)

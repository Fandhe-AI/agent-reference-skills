---
source: https://geminicli.com/docs/cli/skills
---

# Agent Skills overview

Agent Skills extend Gemini CLI with on-demand expertise, procedural workflows, and task-specific resources, based on the Agent Skills open standard (https://agentskills.io).

## Signature / Usage

Adapted (not in the official docs): the fence language is changed from bash to text because these lines are typed into the interactive Gemini CLI session, not a shell.

```text
/skills list
```

```bash
gemini skills list --all
```

## Options / Props

Discovery tiers (lowest to highest precedence):

| Tier | Location |
| --- | --- |
| 1. Built-in skills | Standard skills included with Gemini CLI that provide foundational capabilities. |
| 2. Extension skills | Skills bundled within installed extensions. |
| 3. User skills | `~/.gemini/skills/` or the `~/.agents/skills/` alias. |
| 4. Workspace skills | `.gemini/skills/` or the `.agents/skills/` alias. Shared with your team via version control. |

## Notes

- Unlike general context files (GEMINI.md), which provide persistent workspace-wide background, skills are on-demand expertise.
- Lifecycle: (1) Discovery: at session start Gemini CLI scans the discovery tiers and injects the name and description of all enabled skills into the system prompt. (2) Activation: when Gemini identifies a task matching a skill's description, it calls the `activate_skill` tool. (3) Consent: a confirmation prompt shows the skill's name, purpose, and the directory path it will gain access to. (4) Injection: on approval, the `SKILL.md` body and folder structure are added to the conversation history and the skill's directory is added to the agent's allowed file paths. (5) Execution: the model proceeds with the expertise active, instructed to prioritize the skill's procedural guidance within reason.
- If multiple skills share the same name, the higher-precedence location wins. Within the same tier, the `.agents/skills/` alias takes precedence over `.gemini/skills/`.
- The `.agents/skills/` alias provides an interoperable path compatible across different AI tools.
- Benefits: shared expertise, repeatable workflows, resource bundling, progressive disclosure (only name and description are loaded initially).
- `/skills disable` and `/skills enable` default to the `user` scope. Use `--scope workspace` for workspace-specific settings.
- Gemini CLI's Agent Skills are a separate implementation from Claude Code Agent Skills (anthropic-claude-code-extend), OpenAI Codex skills (openai-codex), OpenCode skills (opencode-usage), and Google Antigravity skills.
- Adapted from the official docs: the fence language of the in-session slash command / `@` prompt examples on this page is changed from `bash` to `text` because they are typed into the interactive Gemini CLI session, not a shell.
- Source: https://geminicli.com/docs/cli/skills (v0.72.1, retrieved 2026-12-07)

## Related

- [agent-skills-management.md](./agent-skills-management.md)
- [creating-agent-skills.md](./creating-agent-skills.md)
- [agent-skills-best-practices.md](./agent-skills-best-practices.md)
- [activate-skill-tool.md](./activate-skill-tool.md)

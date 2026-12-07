---
source: https://geminicli.com/docs/cli/using-agent-skills
---

# Managing Agent Skills

Manage skills in an interactive session with `/skills`, or from the terminal with `gemini skills`.

## Signature / Usage

```bash
# List all discovered skills. Use --all to include built-in skills.
gemini skills list --all

# Install a skill from a Git repository or local directory.
# Use --consent to skip the security confirmation prompt.
gemini skills install https://github.com/user/repo.git --consent

# Uninstall a skill.
gemini skills uninstall my-skill --scope workspace
```

```bash
gemini skills install https://github.com/user/my-awesome-skill
```

```bash
gemini skills link ./path/to/my-skill
```

```bash
gemini skills uninstall <name>
```

## Options / Props

In-session `/skills` commands:

| Command | Description |
| --- | --- |
| `/skills list [all] [nodesc]` | Shows discovered skills. `all` includes built-in skills, `nodesc` hides descriptions. |
| `/skills link <path> [--scope user\|workspace]` | Links skills from a local directory. |
| `/skills disable <name>` | Prevents a specific skill from being used. |
| `/skills enable <name>` | Re-enables a disabled skill. |
| `/skills reload` (or `/skills refresh`) | Refreshes the list of discovered skills from all tiers, without restarting the CLI. |

Terminal options:

| Option | Description |
| --- | --- |
| `--scope` | Either `user` (global, default) or `workspace` (local to the project). |
| `--path` | The sub-directory within a Git repository containing the skill. |
| `--consent` | Acknowledge security risks and skip the interactive confirmation during installation. |

## Notes

- Install accepts a remote repository or a local `.skill` package. By default it installs to your user profile; use `--scope workspace` for the current project only.
- `link` creates a reference to your local directory for development. `uninstall` completely removes an installed or linked skill.
- Security and consent: Agent Skills can execute scripts and access your files. Installing from a remote URL asks you to confirm the source. Every time a skill is triggered during a session, the agent must ask permission to activate it and gain access to its resources.
- If multiple skills share the same name, the version from the higher-precedence location is used (Built-in, Extension, User, Workspace in ascending order).
- Gemini CLI's Agent Skills are a separate implementation from Claude Code Agent Skills (anthropic-claude-code-extend), OpenAI Codex skills (openai-codex), OpenCode skills (opencode-usage), and Google Antigravity skills.
- Source: https://geminicli.com/docs/cli/using-agent-skills and https://geminicli.com/docs/cli/skills (v0.72.1, retrieved 2026-12-07)

## Related

- [agent-skills-overview.md](./agent-skills-overview.md)
- [creating-agent-skills.md](./creating-agent-skills.md)

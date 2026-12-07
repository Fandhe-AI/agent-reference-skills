---
source: https://geminicli.com/docs/cli/skills/
---

# Agent Skills

Commands for listing, installing, linking, enabling, and uninstalling Agent Skills with `gemini skills`.

## Signature / Usage

### Manage skills from the terminal

> **Warning**: Skills can bundle scripts and instructions. Install only from sources you trust; `--consent` skips the security confirmation prompt.

```bash
# List all discovered skills. Use --all to include built-in skills.
gemini skills list --all

# Install a skill from a Git repository or local directory.
# Use --consent to skip the security confirmation prompt.
gemini skills install https://github.com/user/repo.git --consent

# Uninstall a skill.
gemini skills uninstall my-skill --scope workspace
```

### Install, link, and uninstall

```bash
gemini skills install https://github.com/user/my-awesome-skill
```

```bash
gemini skills link ./path/to/my-skill
```

```bash
gemini skills link .
```

```bash
gemini skills uninstall <name>
```

### Enable and disable

- `gemini skills enable my-skill`
- `gemini skills disable my-skill`
- `gemini skills enable --all`
- `gemini skills disable --all`

### In an interactive session

- `/skills list [all] [nodesc]`
- `/skills link <path> [--scope user|workspace]`
- `/skills disable <name>`
- `/skills enable <name>`
- `/skills reload`

## Notes

- Options: `--scope` (`user` default, or `workspace`), `--path` (sub-directory in a Git repository), `--consent`.
- Skills are discovered from `~/.gemini/skills/` or `~/.agents/skills/` (user) and `.gemini/skills/` or `.agents/skills/` (workspace).
- These are Gemini CLI Agent Skills, managed by `gemini skills`; do not confuse them with Claude Code skills (`npx skills add`), OpenAI Codex skills, or OpenCode skills.
- Source: https://geminicli.com/docs/cli/skills/ (v0.72.1); https://geminicli.com/docs/cli/using-agent-skills/ (v0.72.1); https://geminicli.com/docs/cli/creating-skills/ (v0.72.1); https://geminicli.com/docs/cli/cli-reference/ (v0.72.1)

## Related

- [extensions.md](./extensions.md)
- [cli-flags.md](./cli-flags.md)

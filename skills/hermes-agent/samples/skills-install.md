# Skills Install

Browse, install, and invoke community or official skills to extend agent capabilities without writing code.

```bash
# Browse official skills
hermes skills browse --source official

# Search the community registry
hermes skills search kubernetes

# Install a skill from a known repo
hermes skills install openai/skills/k8s

# List installed skills
hermes skills list

# Check for hub skill updates
hermes skills check

# Update all changed hub skills
hermes skills update
```

```yaml
# ~/.hermes/config.yaml — add external skill directories
skills:
  external_dirs:
    - ~/.agents/skills
    - /home/shared/team-skills
```

```bash
# Invoke an installed skill inside a session
/k8s

# Ask the agent which skills are available
/skills
```

## Notes

- Skills live in `~/.hermes/skills/` and are loaded progressively — only metadata is consumed until a skill is actually needed.
- The agent autonomously creates and updates skills after a multi-step workflow worth repeating, errors it worked around, or user corrections via `skill_manage`.
- Local skills take precedence over external directory versions when names conflict.
- All hub skills are scanned for exfiltration, injection, and supply-chain threats before installation.
- If the destination contains a skill the Hub does not manage, installation fails even with `--yes`: move the directory first, or use `--force` to replace it and all its files.
- v1.0.0: skill cards on the Hermes Marketplace have an Install in Hermes button that opens Hermes Desktop with a source-qualified target (`official/...`, or a repository path for bundled skills); the same target works with `hermes skills install <identifier>`. The reload command is `/reload skills` (v0.23: `/reload-skills`). The `skill_manage` write-approval gate does not cover edits to skill files by the generic file tools or the terminal.
- Source: https://hermesagent.com/docs/user-guide/features/skills (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

---
source: https://antigravity.google/docs/skills
---

# Skill locations and invocation by surface

Where the Antigravity App, CLI, and IDE discover skills, how to invoke them, and how the CLI manages skills with plugins.

## Signature / Usage

```bash
# List installed plugins (pass --json to include bundled skill names and paths)
agy plugin list
agy plugin list --json

# Install a plugin from the official marketplace (defaults to @antigravity-plugins-official)
agy plugin install <plugin-name>

# Install a skill bundle from a GitHub URL or local plugin path
agy plugin install https://github.com/<owner>/<repo>
agy plugin install ./my-skills-plugin
```

## Options / Props

Antigravity App:

| Location | Scope |
| --- | --- |
| `<workspace-root>/.agents/skills/<skill-folder>/` | Workspace-specific |
| `~/.gemini/config/skills/<skill-folder>/` | Global (all workspaces; takes precedence over `~/.agents/skills/`) |
| `~/.agents/skills/<skill-folder>/` | Global (cross-tool Agent Skills location; all workspaces) |

Antigravity CLI:

| Location | Scope |
| --- | --- |
| `<workspace-root>/.agents/skills/<skill-folder>/` | Workspace-specific |
| `~/.gemini/config/skills/<skill-folder>/` | Global (all workspaces, shared with the Antigravity App; takes precedence over `~/.agents/skills/`) |
| `~/.agents/skills/<skill-folder>/` | Global (cross-tool Agent Skills location; all workspaces) |
| `~/.gemini/config/plugins/<plugin-folder>/skills/` | Plugin-provided skills |

Antigravity IDE:

| Location | Scope |
| --- | --- |
| `<workspace-root>/.agents/skills/<skill-folder>/` | Workspace-specific |
| `~/.gemini/config/skills/<skill-folder>/` | Global (all workspaces; legacy `~/.gemini/antigravity/skills/` is also supported) |

## Notes

- Workspace skills are scoped to a project and can be committed to version control. Antigravity also reads `.agents/skills/` in each parent folder up to the repository root (including `.git` and non-colocated `.jj` repositories).
- The CLI also loads skills from `~/.gemini/antigravity-cli/skills/` and `~/.gemini/skills/`, which the Antigravity App doesn't read.
- `<workspace-root>/.agents/skills/` is the same directory that `npx skills add` uses for Codex / OpenCode installs; skills installed there for other agents are also visible to Antigravity. Antigravity's own global skills path is `~/.gemini/config/skills/`; the App and CLI also read the cross-tool `~/.agents/skills/`.
- Invoking in the App: autonomous invocation (the agent reads relevant skills based on your prompt) or manual `/<skill-name>` in the message box.
- Slash command conversion (CLI): every defined skill (unless it sets `disable-slash-command: true`) is automatically converted into a slash command in the TUI (a skill named `deploy-staging` makes `/deploy-staging` available). If you add, edit, or remove skills while the CLI is running, run `/skills reload` or start a new conversation.
- The IDE skill-location table on the official page lists no `~/.agents/skills/` row, unlike the App and CLI tables.
- Antigravity Mobile and Antigravity Web: skills configured in your Cloud environment (repository `.agents/skills/`, uploaded personal skills, and connected plugins) or on a paired Remote Control computer load automatically, and you can invoke them by typing `/` in the composer. Author or edit `SKILL.md` files on the desktop App, CLI, or your IDE.
- IDE: inspect all active skills from the **Customizations** menu in the agent side panel.
- Distinct from Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), OpenCode (opencode-usage), and Gemini CLI (google-gemini-cli) skills, even though the `SKILL.md` format and the `.agents/skills/` path overlap.
- Source: https://antigravity.google/docs/skills (retrieved 2026-12-26; parent-folder loading re-checked 2026-12-26)
- Tables with added or changed rows re-synced with https://antigravity.google/docs/skills (retrieved 2026-12-26).

## Related

- [agent-skills.md](./agent-skills.md)
- [customization-discovery.md](./customization-discovery.md)
- [plugin-cli.md](./plugin-cli.md)

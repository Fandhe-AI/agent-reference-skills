---
source: https://antigravity.google/docs/customization-discovery
---

# Customization discovery

Where Antigravity loads rules, skills, custom agents, plugins, hooks, and MCP servers from, how deep it scans, which one wins on name conflicts, and how to check what loaded.

## Signature / Usage

```text
bookmarks-api/
├── AGENTS.md
├── .agents/
│   ├── agents/
│   │   └── api-reviewer.md
│   ├── rules/
│   │   ├── api-conventions.md
│   │   └── security/
│   │       └── api-keys.md
│   ├── rules.json
│   ├── skills/
│   │   ├── add-endpoint/
│   │   │   └── SKILL.md
│   │   └── database/
│   │       └── migrate-schema/
│   │           └── SKILL.md
│   └── skills.json
└── tools/
    └── agent-skills/
        ├── load-test/
        │   └── SKILL.md
        └── seed-data/
            └── SKILL.md
```

```text
/skills reload
```

## Options / Props

Layout inside `.agents/` (workspace) or `~/.gemini/config/` (personal):

| Customization | Path inside `.agents/` or `~/.gemini/config/` |
| --- | --- |
| Rules | `rules/*.md`, `AGENTS.md`, `GEMINI.md` |
| Skills | `skills/<name>/SKILL.md` or `skills/<package>/<version>/SKILL.md` |
| Custom agents | `agents/<name>.md` or `agents/<name>/agent.md` |
| Plugins | `plugins/<plugin-folder>/` |
| Hooks | `hooks.json` |
| MCP servers | `mcp_config.json` |

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- Two scopes: **Workspace** (the `.agents/` folder in your project plus `AGENTS.md` and `GEMINI.md`; commit to share with your team) and **Personal** (the `~/.gemini/config/` folder plus `~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md`, and `~/.agents/skills/` for cross-tool Agent Skills; applies to every project in both the App and the CLI). Plugins can bundle their own skills, rules, custom agents, hooks, and MCP servers, which load while the plugin is enabled. The CLI also loads skills from `~/.gemini/antigravity-cli/skills/` and `~/.gemini/skills/`, which the App doesn't read.
- Antigravity also recognizes folders named `.agent/`, `_agents/`, and `_agent/`; use `.agents/` for new projects.
- Workspace folders and parent directories: the workspace folder is each folder you add to a project (App) or the folder where you start `agy` plus any folder added with `--add-dir` or `/add-dir` (CLI). Antigravity checks the workspace folder and each parent folder up to the root of its repository (such as the folder that contains `.git` or a non-colocated Jujutsu `.jj` directory, including secondary workspaces created with `jj workspace add` without a `.git` folder), reading `AGENTS.md`, `GEMINI.md`, and `.agents/` at each level. It stops at the repository root (if the workspace isn't in a repository it checks only the workspace folder) and doesn't search subfolders below the workspace folder (for example, `src/routes/AGENTS.md` isn't loaded when you open the repository root).
- Scan depth: each customization folder is scanned one level deep. A skill folder must sit directly inside `skills/`, and a rule file directly inside `rules/`; in the example the scan skips `rules/security/api-keys.md` and `skills/database/migrate-schema/`. Custom agents follow the same rule (`agents/<name>.md` and `agents/<name>/agent.md`, not deeper). For versioned skill packages (`<version>` is a SemVer directory name), Antigravity loads the `stable` channel when defined, or the highest version otherwise. To load a nested item, move it up one level or name it in a discovery manifest.
- Which customization wins (same-named skills or custom agents), in priority order: (1) your personal folder inside the repository, if configured; (2) the workspace, including the manifests in its `.agents/` folders; (3) your personal `~/.gemini/config/` folder, including personal manifests; (4) your personal `~/.agents/skills/` folder (skills only); (5) built-in skills and agents. In the CLI, skills in `~/.gemini/antigravity-cli/skills/` and `~/.gemini/skills/` take priority over all of these, and manifest `exclude` lists don't hide them. Rules don't replace each other: Antigravity loads every rule it finds. Skills from a plugin are named `<plugin>:<skill>`, so they don't conflict with your other skills.
- Check what loaded, App: **Settings** > **Projects** > select the project (**Show All** if not listed) > **Customizations**, which shows token use and lists of **Skills**, **Rules**, **Plugins**, and **Custom Agents** (built-in skills, personal skills and agents, and your personal `AGENTS.md` and `GEMINI.md`, listed as **user\_global**, have a **Global** badge; plugins always show **Global** or **Workspace**). To see where a personal customization came from: **Plugins** (left sidebar) > **Installed** > hover the **Global** badge in the **Skills & Rules** list (the tooltip shows **Installed in** or **Included by**); filter by **Type** (**Skills** or **Rules**) or **Source** (**Built In** or **Global**).
- Check what loaded, CLI: `/skills` lists available skills grouped by source, including built-in skills that don't run as slash commands in the CLI (such as `migrate-workflows`, which runs only in the App); press ↑/↓ then Enter to view description, path, and instructions. Under **Create new skills** the panel lists a **Workspace** path for each workspace folder, plus `~/.gemini/antigravity-cli/skills/` (**Global**) and `~/.gemini/skills/` (**Shared**); to use a personal skill in both the App and the CLI, put it in `~/.gemini/config/skills/`. Other commands: `/agents`, `/hooks`, `/mcp`, `/plugin`.
- When changes take effect: Antigravity rereads rules and skills before each turn, so edits apply to your next message without a restart. The App refreshes the lists in **Settings** and on the **Plugins** page when you open them. In the CLI, start a new conversation or run `/skills reload` to update the `/skills` list and slash commands; the CLI summarizes changes (for example, `Reloaded 12 skills: 1 added, 0 updated, 0 removed.`).
- If a customization doesn't load, check: location (a listed folder, in the workspace folder or a parent up to the repository root); depth (one level inside its folder, or named by a manifest); file name (skills use `SKILL.md`, rules and custom agents end in `.md`, MCP configs use `mcp_config.json`, each plugin has a `plugin.json` in its folder or its `.antigravity-plugin/` or `.gemini-plugin/` subfolder); frontmatter (`SKILL.md` and each rule start with YAML frontmatter and each rule sets a valid `trigger`); manifest (valid JSON, correct paths, no matching `exclude`); name conflicts.
- The `.agents/skills/` workspace directory is the same directory that `npx skills add` uses for Codex / OpenCode installs; skills installed there for other agents are also visible to Antigravity. Antigravity's discovery is its own mechanism and differs from Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), OpenCode (opencode-usage), and Gemini CLI (google-gemini-cli).
- Source: https://antigravity.google/docs/customization-discovery (retrieved 2026-12-23; repository-root detection re-checked 2026-12-26)

## Related

- [discovery-manifests.md](./discovery-manifests.md)
- [rules.md](./rules.md)
- [agent-skills.md](./agent-skills.md)
- [skill-locations.md](./skill-locations.md)

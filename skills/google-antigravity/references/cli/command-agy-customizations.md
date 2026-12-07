---
source: https://antigravity.google/docs/commands/agy-customizations
---

# /agy-customizations

Load the Antigravity customization reference into the agent's context before asking it to create, change, or explain a rule, skill, plugin, hook, or MCP server configuration.

## Signature / Usage

```prompt
/agy-customizations create a PreToolUse hook that blocks git push --force
```

```prompt
/agy-customizations my deploy skill never shows up as /deploy, figure out why
```

```prompt
/agy-customizations should this be a rule or a skill?
```

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions, Antigravity IDE.
- `/agy-customizations` is a built-in skill. Running it gives the agent the **Antigravity Customization System Guide** for the rest of the conversation; the agent can also load it on its own when a request is about customizations. Run it with no request to load the reference only.
- The guide covers: customization types (which file or folder defines each); discovery and precedence (such as the `.agents/` folder in your project and `~/.gemini/config/`, and which wins on a name clash; see https://antigravity.google/docs/customization-discovery); how customizations are applied (progressive disclosure for skills and `model_decision` rules, rule file deduplication); discovery manifests (`skills.json`, `plugins.json`).
- Antigravity rules, skills, plugins, hooks, and MCP servers are Antigravity-specific formats; they are separate from Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage). Antigravity's `.agents/skills/` path coincides with the directory this repository's distribution tooling installs into for Codex and OpenCode.
- Source: https://antigravity.google/docs/commands/agy-customizations (retrieved 2026-12-07)

## Related

- [command-antigravity-guide.md](./command-antigravity-guide.md)
- [command-learn.md](./command-learn.md)

---
source: https://docs.grok.com/build/agents-window/origin/agents
---

# Agents and automations on Origin

Origin works with Grok Build Automations and cloud agents so agents can review, change, and push code on your Origin repos.

## Signature / Usage

Coding agents outside Grok Build, such as Claude Code and Codex, work with Origin through git and the Origin CLI. Install the CLI, then sign in:

```bash
origin auth login
```

Then install the Origin skill for your agent:

```bash
origin agent setup --harness claude-code
```

Pass `--harness codex` for Codex. For any other agent, `origin agent setup --print` prints the skill so you can add it wherever that agent reads skills. The skill tells the agent to run `origin agent prompt` before its first `origin` command.

### Automations

Automations run cloud agents on a schedule or when source-control events fire. Common triggers for Origin repos: **New push to branch** (for example `main` or `master`); **Pull request opened**, **Pull request pushed**, and related PR events; **Label change** on a pull request. Create automations from cursor.com/automations, the Agents Window, or the `/automate` skill.

### Cloud agents

Cloud agents can clone, branch, commit, and push on Origin repositories. On a repository created on Origin, agents open Origin pull requests; on a mirrored repository, GitHub pull requests. Agents use your Grok Build account's Origin access. A local agent in the Agents Window can also create Origin repositories with the Origin CLI.

## Notes

- The Origin MCP server is available only in the Agents Window and Grok Bot for now.
- `origin agent setup` installs an Origin-specific skill into Claude Code / Codex / Cursor harness locations; these are separate products (anthropic-claude-code-extend, openai-codex skills), not Grok Build's.
- Source: https://docs.grok.com/build/agents-window/origin/agents (retrieved 2026-12-07)

## Related

- [Origin MCP](./api-mcp.md)
- [Create a repository](./create-repository.md)
- [Commands](./cli-commands.md)

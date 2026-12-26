# migration

| Name | Description | Path |
| --- | --- | --- |
| Migrate from Claude Code | Import Claude Code MCP servers, skills, commands, subagents, and CLAUDE.md into the App | [import-from-claude-code.md](./import-from-claude-code.md) |
| Import Claude Code plugins via CLI | Optional CLI step to import Claude Code plugins with `agy plugin import` | [claude-code-plugin-import.md](./claude-code-plugin-import.md) |
| Claude Code items that do not migrate | Claude Code settings intentionally skipped because they differ from Antigravity's model; reported in the summary | [claude-code-not-migrated.md](./claude-code-not-migrated.md) |
| Migrate from Codex | Import Codex config.toml MCP servers, skills, prompts, and AGENTS.md into the App | [import-from-codex.md](./import-from-codex.md) |
| Codex config.toml MCP server conversion | How Codex `[mcp_servers]` tables convert into `mcp_config.json` | [codex-mcp-conversion.md](./codex-mcp-conversion.md) |
| Migrate from Cursor | Import Cursor MCP servers and `.mdc` rules, or install the extension in Cursor | [import-from-cursor.md](./import-from-cursor.md) |
| Cursor .mdc rules to Antigravity rules | Maps `.mdc` frontmatter to Antigravity rule triggers | [cursor-mdc-rules-mapping.md](./cursor-mdc-rules-mapping.md) |
| Migrate from workflows to skills | Migrate legacy workflows to Agent skills with `/migrate-workflows` or by hand | [workflows-to-skills.md](./workflows-to-skills.md) |
| Migrating from Gemini CLI | Convert Gemini CLI configs, import extensions as plugins, adapt skill paths, and reformat MCP config | [gemini-cli-migration.md](./gemini-cli-migration.md) |
| Migrate from Jules | Move Jules repositories, setup scripts, memories, environment variables, and scheduled tasks to Antigravity | [jules.md](./jules.md) |

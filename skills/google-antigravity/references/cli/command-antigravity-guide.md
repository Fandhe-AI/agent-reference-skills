---
source: https://antigravity.google/docs/commands/antigravity-guide
---

# /antigravity-guide

Ask the agent how to use Antigravity; it answers from the official product documentation.

## Signature / Usage

```prompt
/antigravity-guide how do I run the CLI in headless mode in GitHub Actions with a JSON schema?
```

```prompt
/antigravity-guide where do I change the permission preset for this project?
```

```prompt
/antigravity-guide what's the keyboard shortcut for the inline command in the IDE?
```

## Notes

- Available on: Antigravity App, Antigravity CLI.
- Built-in skill. Gives the agent a quick-reference guide for each surface (Antigravity CLI: slash commands, flags, settings, best practices; IDE: Tab completion, inline commands, chat panel, editor integrations; App: sidebar, chat canvas, agent settings and permissions; SDK: installing the Python SDK, quickstart with the `Agent` class, streaming responses and tool calls, interactive chat loop) and a sitemap of the docs. The agent can load it without the slash command.
- For questions beyond the quick references it fetches pages from antigravity.google/docs. That is a web read, so depending on your permission preset the agent may ask for approval to read `antigravity.google`.
- It answers questions about using Antigravity. To create or debug a rule, skill, hook, plugin, or MCP server, use `/agy-customizations` instead.
- Source: https://antigravity.google/docs/commands/antigravity-guide (retrieved 2026-12-07)

## Related

- [command-agy-customizations.md](./command-agy-customizations.md)
- [reference-slash-commands.md](./reference-slash-commands.md)

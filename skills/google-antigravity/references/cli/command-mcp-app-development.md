---
source: https://antigravity.google/docs/commands/mcp-app-development
---

# /mcp-app-development

Load the built-in MCP Apps development guide into the agent's context before asking it to build, theme, package, or debug an interactive MCP App plugin.

## Signature / Usage

```prompt
/mcp-app-development Build an MCP App plugin for Antigravity that tracks release checklist items inline in chat and in a side panel board using @modelcontextprotocol/ext-apps.
```

```prompt
/mcp-app-development Add a full-page global entrypoint and host theme CSS variables to my existing MCP App plugin.
```

```prompt
/mcp-app-development Debug why my inline MCP App step renders blank and check my CSP resourceDomains and resources/read MIME type.
```

## Notes

- Available on: Antigravity App only. The Antigravity CLI and Antigravity IDE do not render interactive `ui://` MCP App views.
- Runs a built-in skill that gives the agent the Antigravity MCP Apps reference: single-file `ui://` HTML resources (`text/html;profile=mcp-app`), default-deny CSP allowlisting, `@modelcontextprotocol/ext-apps` bridge wiring; entrypoints (inline chat cards, side panel `aux_pane`, full-page `global`) under `_meta["com.google.antigravity/ui"]`; host CSS variables and host actions (`tools/call`, `ui/message`, `ui/update-model-context`, `com.google.antigravity/toggle-aux-pane`); plugin packaging (`mcp_config.json` with `${PLUGIN_ROOT}` and `${PLUGIN_DATA}`, `plugin.json`) and debugging blank frames or CSP blocks.
- The agent can load the skill automatically; prefixing the prompt ensures it loads on the first turn. You can also type `/` and select **mcp-app-development**.
- This concerns MCP Apps hosted in Antigravity. The MCP protocol itself is covered by mcp-spec; MCP server setup in other products is covered by anthropic-claude-code-extend, openai-codex, openai-apps-sdk (ChatGPT apps, a different host), and opencode-usage.
- Further reading: https://antigravity.google/docs/mcp-apps, https://modelcontextprotocol.io/extensions/apps/overview, https://apps.extensions.modelcontextprotocol.io/api/.
- Source: https://antigravity.google/docs/commands/mcp-app-development (retrieved 2026-12-07)

## Related

- [command-generative-ui.md](./command-generative-ui.md)
- [command-agy-customizations.md](./command-agy-customizations.md)

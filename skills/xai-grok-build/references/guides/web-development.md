---
source: https://docs.grok.com/build/agents-window/guides/web-development
---

# Web development

Tight feedback loops with Figma, Linear (MCP), consistent scaffolding via rules, and the integrated browser.

## Signature / Usage

Add the Linear MCP server to `mcp.json`:

```json
{
  "mcpServers": {
    "Linear": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://mcp.linear.app/mcp"
      ]
    }
  }
}
```

Add the Figma MCP server to `mcp.json`:

```json
{
  "mcpServers": {
    "Figma": {
      "url": "http://127.0.0.1:3845/sse"
    }
  }
}
```

A `ui-components.mdc` rule asking the agent to reuse existing components:

```text
---
description: Implementing designs and building UI
---
- reuse existing UI components from `/src/components/ui`. these are the primitives we can build with
- create new components by orchestrating ui components if you can't find any existing that solves the problem
- ask the human how they want to proceed when there are missing components and designs
```

## Notes

- Chat bootstraps changes; then switch to Tab and send selected code to Agent with `Cmd L` / `Ctrl L` or `Cmd K` / `Ctrl K`.
- After adding the Linear server, enable it in MCP settings and authorize in the browser; verify with the prompt `list all issues related to this project`.
- Figma uses the Figma Dev Mode MCP Server; follow Figma's setup guide linked in the source.
- The integrated browser lets the agent navigate pages, fill forms, click elements, inspect console logs, and monitor network requests.
- Takeaways: tight loops, MCP reduces context switching, reuse components, scope tasks clearly, add runtime info, fall back to surgical edits with Tab when complexity grows, treat Grok Build as a co-pilot.
- Distinct from Claude Code, OpenAI Codex, and OpenCode MCP configuration; `mcp.json` here is Grok Build's.
- Source: https://docs.grok.com/build/agents-window/guides/web-development (retrieved 2026-12-07)

## Related

- [JavaScript & TypeScript](./javascript-typescript.md)
- [Linear integration](../integrations/linear.md)

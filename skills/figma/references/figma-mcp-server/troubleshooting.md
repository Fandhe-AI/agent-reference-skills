# Troubleshooting

Common Figma MCP server problems from the official Q&A pages: errors, slow or incomplete results, missing tools, and unexpected output.

## Signature / Usage

Claude Code token limit error:

```text
Error: MCP tool "get_design_context" response (351378 tokens) exceeds maximum allowed tokens (25000).
Please use pagination, filtering, or limit parameters to reduce the response size.
```

Select a smaller part of the design, or raise the limit before starting Claude Code:

```bash
export MAX_MCP_OUTPUT_TOKENS=50000
```

## Options / Props

| Symptom | Cause | Fix |
| --- | --- | --- |
| 500 error | Usually the MCP client: a temporary problem with the request to the AI model, or a client bug | Retry with a smaller selection or simpler prompt; restart the client or its plugin; check client logs; report to the client's support. If it keeps happening, contact Figma support with a screenshot or the error message |
| Images stopped loading | Image links hosted by the MCP server expire | Ask the agent for the code again to get new links, or download the images into the codebase. Images made with `generate_image` are saved in the Figma file; use `download_assets` with the returned file key and node ID (URLs returned by asset tools can still expire) |
| `get_design_context` response exceeds maximum allowed tokens (Claude Code) | The response is larger than Claude Code accepts by default | Select a smaller part of the design or set `MAX_MCP_OUTPUT_TOKENS` |
| Tool calls fail in Cursor | Often expired or corrupted sign-in tokens | Command Palette → Clear All MCP Tokens → sign in again; restart Cursor if it still fails |
| Figma plugin or tools missing in Codex | Third-party plugins or Figma tools may not be allowed | Ask the Codex administrator to check both |
| Client cannot connect | Only clients in the Figma MCP catalog can connect | See the [supported clients list](./overview.md#client-support-summary) |
| Request hangs, is slow, or returns incomplete results | The selection is usually too large | Select a smaller section or single component |
| "lost connection to MCP server" | Comes from the agent: usually a timeout or misread context | Retry with a smaller selection or clearer prompt |
| Tools not loading (desktop server) | App, file, or server not ready | Open the Figma desktop app with a Design file; in Dev Mode click Enable desktop MCP server; restart the app and client |
| Tools not loading (remote server) | Configuration or sign-in | Check the client uses `https://mcp.figma.com/mcp`; sign in again or reinstall the server; restart the client |
| `use_figma` or `generate_figma_design` missing | The client may be using the desktop server | Fix the conflicting server setup (see [Code to Canvas](./code-to-canvas.md)) |
| "We're having trouble connecting to the model provider" | Comes from the MCP client: it cannot reach its AI model or timed out | Try again later |
| Keeps returning React code | `get_design_context` describes the design in a React and Tailwind-like format | State the framework or components to use, such as "Generate this in SwiftUI". With Code Connect for several frameworks, choose one; Professional plans have one active framework, changed by a team admin in Admin → Settings → Resources → Code Connect |
| Asked for variables, got code | The agent picked the wrong tool | Say exactly what you want: "Get the variable names and values for this selection." |
| Unsure what the server does versus the agent | The server provides design context; the agent writes the final code | Share conventions through Code Connect, variables, rules, or prompts |

## Notes

- The MCP server is not a one-click way to turn designs into finished code
- Source: https://developers.figma.com/docs/figma-mcp-server/getting-500-error/ (fetched 2026-12-24)
- Source: https://developers.figma.com/docs/figma-mcp-server/images-stopped-loading/ (fetched 2026-12-24)
- Source: https://developers.figma.com/docs/figma-mcp-server/mcp-clients-issues/ (fetched 2026-12-24)
- Source: https://developers.figma.com/docs/figma-mcp-server/mcp-vs-agent/ (fetched 2026-12-24)
- Source: https://developers.figma.com/docs/figma-mcp-server/server-returning-web-code/ (fetched 2026-12-24)
- Source: https://developers.figma.com/docs/figma-mcp-server/stuck-or-slow/ (fetched 2026-12-24)
- Source: https://developers.figma.com/docs/figma-mcp-server/tools-not-loading/ (fetched 2026-12-24)
- Source: https://developers.figma.com/docs/figma-mcp-server/variables-vs-code/ (fetched 2026-12-24)

## Related

- [Remote Server Installation](./remote-server-installation.md)
- [Trigger Specific Tools](./trigger-specific-tools.md)
- [Avoid Large Frames](./avoid-large-frames.md)

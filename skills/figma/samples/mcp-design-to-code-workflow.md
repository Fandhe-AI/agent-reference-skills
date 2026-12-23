# MCP Server — Design to Code Workflow

Connect the Figma MCP server to Claude Code, select a frame, and generate implementation code with full design context.

```bash
# Step 1: Install Figma MCP server in Claude Code (plugin method — recommended)
claude plugin install figma@claude-plugins-official

# Or add manually
claude mcp add --transport http figma https://mcp.figma.com/mcp
```

Authenticate via Figma OAuth. After a plugin install, use `/plugin` (Installed tab, `figma`); after a manual add, use `/mcp`.

```
# Step 2: Open target Figma file and select a frame

# Step 3: Prompt Claude Code — examples

"Generate my Figma selection in React with Tailwind CSS"

"Implement the selected frame using Chakra UI components"

"Get the variable names and values used in this frame"

"Search for a Button component in my design system"

"Export these icons from my Figma file as SVGs."   # download_assets

# If the design is animated, call get_motion_context after get_design_context with the same node ID
```

```json
// What the MCP server injects when Code Connect is configured:
// <CodeConnectSnippet>
// {
//   "imports": ["import { Button } from '@/components/Button'"],
//   "snippet": "<Button variant=\"primary\" disabled={false}>Label</Button>",
//   "designProperties": { "Type": "Primary", "Disabled": false }
// }
// </CodeConnectSnippet>
```

## Notes

- The remote server (`https://mcp.figma.com/mcp`) supports all tools including `use_figma`, `generate_diagram`, and `create_new_file`; the desktop server (`http://127.0.0.1:3845/mcp`) omits remote-only tools.
- `get_design_context` outputs React + Tailwind by default; specify a framework in the prompt to override.
- Write-to-canvas operations (e.g., `use_figma`) require the remote server, and a Full seat to write outside your drafts. `generate_figma_design` also requires the remote server; your seat type determines what you can create or edit.
- `download_assets` exports up to 20 nodes per call (PNG / JPG / SVG / PDF plus original source images); `get_motion_context` returns keyframe tracks with CSS `@keyframes` and Motion snippets (`recursive: true` covers all animated layers).
- Adding Code Connect mappings before prompting significantly improves generated code accuracy.

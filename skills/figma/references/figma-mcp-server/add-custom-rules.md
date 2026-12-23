# Add Custom Rules

Store project-level rules in your MCP client's configuration to guide AI output, reduce repetitive prompting, and ensure consistency across team workflows.

## Signature / Usage

For Claude Code, add rules to `CLAUDE.md`. The official asset rules example (for the desktop server set to serve images from a local server, which returns localhost links):

```markdown
# MCP Servers
## Figma MCP server rules
  - The Figma MCP server provides an assets endpoint which can serve image and SVG assets
  - IMPORTANT: If the Figma MCP server returns a localhost source for an image or an SVG, use that image or SVG source directly
  - IMPORTANT: DO NOT import/add new icon packages, all the assets should be in the Figma payload
  - IMPORTANT: do NOT use or create placeholders if a localhost source is provided
```

Check your specific client's documentation for the correct configuration file and formatting.

## Options / Props

Recommended rule categories:

| Category | Example rule |
|----------|--------------|
| Component library path | "Always use components from `/path/to/design-system` when possible" |
| Design tokens | "Use Figma variables for spacing, color, and typography" |
| Asset handling | "Use localhost image/SVG sources directly from the Figma payload" (desktop server set to serve images from a local server) |
| Accessibility | "Follow WCAG accessibility standards" |
| Workflow | "Fetch design context first, then screenshots, then translate" |

## Notes

- The MCP server includes a `create_design_system_rules` prompt that drafts a rules file based on your codebase
- Rules act as documented best practices that persist across sessions
- To generate tailored rules automatically: prompt the agent to analyze your codebase and produce documentation covering design systems, component libraries, frameworks, and styling approaches
- When the desktop server is set to serve images from a local server, tell the agent to use the localhost links instead of placeholders or new icon packages
- A structured workflow rule ensures quality: (1) fetch design context → (2) get screenshots → (3) download assets → (4) translate with project conventions → (5) reuse existing components → (6) validate against Figma
- Source: https://developers.figma.com/docs/figma-mcp-server/add-custom-rules/ (fetched 2026-12-24)

## Related

- [Write Effective Prompts](./write-effective-prompts.md)
- [Trigger Specific Tools](./trigger-specific-tools.md)
- [Code Connect Integration](./code-connect-integration.md)

# Code Connect Integration

Enhances Figma MCP server output with real implementation details from your codebase. When components are connected via Code Connect, the server wraps each connected component in a `<CodeConnectSnippet>` marker in the context it sends your agent. Each marker can include design properties, import statements, a component snippet, and custom instructions.

## Signature / Usage

Remote server: parameters the agent is asked to set to pick the Code Connect connection:

```text
clientFrameworks: "React"
clientLanguages: (optional)
```

Two implementation approaches:

### Code Connect CLI

Provides the richest output:

- Import statements from explicit `imports` fields or auto-populated `source` fields
- Full user-defined code snippets showing direct implementation
- Detailed prop mappings and component source paths

### Code Connect UI

Auto-generates content without a CLI:

- Import statements based on mapped component paths and names
- Snippets automatically created from design component names and current property values
- Custom instructions added through **Add instructions for MCP** in the UI

## Options / Props

Context injected into `<CodeConnectSnippet>` by the MCP server:

| Field | Description |
|-------|-------------|
| Design properties | Current variant values, boolean props, text content from Figma components |
| Import statements | How to import components from your library |
| Usage examples | Actual component implementation patterns from your codebase |
| Custom guidance | Team-specific conventions and best practices |

### Choosing the framework

If a component is connected to more than one framework (for example React and SwiftUI), control which connection the agent receives:

| Server | How |
| --- | --- |
| Desktop | Uses the Code Connect connection selected in Dev Mode |
| Remote | Ask the agent to set `clientFrameworks` (and optionally `clientLanguages`) to your Code Connect label, such as `React` or `SwiftUI` |

## Notes

- Available on Professional, Organization, Government, and Enterprise plans with a Full or Dev seat, for components connected with Code Connect
- On Professional plans only one framework is active, so the MCP server returns connections for the active library and framework only; connections for a non-active framework are not returned (shown as Deactivated in Code Connect UI)
- Prioritize connecting frequently-used design system components first
- Document component-specific patterns using custom instructions in Code Connect UI
- Keep mappings synchronized with codebase changes to prevent stale suggestions
- Test and refine instructions using the Code Connect UI preview before rolling out
- With write to canvas, components must be published manually before Code Connect mappings can be completed
- Source: https://developers.figma.com/docs/figma-mcp-server/code-connect-integration/ (fetched 2026-12-24)
- Source: https://developers.figma.com/docs/figma-mcp-server/write-to-canvas/ (fetched 2026-12-24)
- Source: https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/ (fetched 2026-12-24)

## Related

- [Tools and Prompts](./tools-and-prompts.md)
- [Write to Canvas](./write-to-canvas.md)
- [Desktop Server Installation](./desktop-server-installation.md)
- [Structure Figma File](./structure-figma-file.md)

# Structure Figma File

Best practices for organizing Figma files to maximize code generation quality when using the MCP server.

## Options / Props

| Practice | Detail |
|----------|--------|
| Use components | Buttons, cards, inputs, nav items — anything repeated should be a component |
| Connect via Code Connect | The most effective way to get your agent to reuse your real components |
| Apply Figma Variables | Use variables consistently for spacing, color, radius, and typography |
| Semantic layer naming | Replace `Frame1268` with descriptive names like `CardContainer` or `CTA_Button` |
| Auto Layout | Makes designs more responsive and communicates layout intent clearly |
| Add Annotations | Convey design behaviors and intent that visuals alone cannot communicate |
| Include Dev Resources | Attach developer resource links to layers in Dev Mode for added context |

## Notes

- Clear layer names help your agent understand what each layer is and how it should work
- Auto layout avoids absolute positioning, which usually leads to cleaner, more predictable code; resize the frame before generating code to check that it behaves the way you expect
- Without Code Connect, your agent has to guess which code component matches
- Source: https://developers.figma.com/docs/figma-mcp-server/structure-figma-file/ (fetched 2026-12-24)

## Related

- [Code Connect Integration](./code-connect-integration.md)
- [Write Effective Prompts](./write-effective-prompts.md)
- [Avoid Large Frames](./avoid-large-frames.md)

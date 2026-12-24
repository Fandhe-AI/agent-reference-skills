# Avoid Large Frames

Large selections can slow down the tools, cause errors, or return incomplete results when there is too much context for your agent to process.

## Signature / Usage

Adapted (not in the official docs): example prompts that apply the advice on this page.

```text
# Preferred: work at the component level
"Generate code for the Card component in this frame"
"Implement the Header section"
"Build the Sidebar component"

# Avoid: entire screen in one call
"Generate code for this full dashboard screen"
```

## Notes

- Break down selections to individual components or smaller sections (e.g., `Card`, `Header`, `Sidebar`)
- If a request feels slow or stuck, reduce your selection size and retry
- For a large design, the agent can call `get_metadata` for a lightweight outline first, then get design context for only the parts it needs
- When troubleshooting quality issues, revisit three fundamentals: (1) how the Figma file is organized, (2) how prompts are written, (3) what context your agent is getting
- The official page has no example prompts; the ones above are written for this reference
- Source: https://developers.figma.com/docs/figma-mcp-server/avoid-large-frames/ (fetched 2026-12-24)

## Related

- [Structure Figma File](./structure-figma-file.md)
- [Write Effective Prompts](./write-effective-prompts.md)
- [Trigger Specific Tools](./trigger-specific-tools.md)

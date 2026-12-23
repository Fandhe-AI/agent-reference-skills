# Trigger Specific Tools

AI assistants don't always select the right MCP tool automatically. Explicitly naming the desired tool or describing its output in your prompt forces correct tool selection.

## Signature / Usage

```text
"Get the variable names and values used in this frame"
"Summarize the unread comments in this Figma file: [file link]."
"Create a branch named 'Homepage exploration' from this file: <main file URL>."
"Save a new version of this file titled 'Updated checkout flow' summarizing the changes we made."
"Resolve the comment thread about button spacing in <Figma file URL>."
"Tell Figma that get_design_context didn't return the image on this layer."
```

## Options / Props

Key tools to trigger explicitly:

| Tool | When to trigger explicitly |
|------|---------------------------|
| `get_design_context` | When you want structured React + Tailwind representation; adapt with framework instructions |
| `get_variable_defs` | When you want design tokens (colors, spacing, typography) rather than generated code |
| `get_screenshot` | When you need a visual reference rather than structured data |
| `get_metadata` | When you want a sparse XML representation of the selection structure |
| `get_comments` | When you want comment threads summarized or used during implementation |
| `create_branch` | When you want a branch of an existing Figma Design file (Organization or Enterprise plan) |
| `save_file_version` | After edits, when you want a named version in the file's version history |
| `set_comment_resolved_state` | When the feedback in a comment has been addressed and you want the thread resolved or reopened |
| `send_feedback` | When you want to report a problem with the MCP server to Figma (the agent may also send a report on its own) |

## Notes

- If output seems incomplete or inaccurate, rephrasing to name the tool explicitly is the first troubleshooting step
- `get_design_context` serves as a foundation for any framework — pair it with framework instructions in your prompt
- As the MCP server adds more tools, explicit tool references in prompts become increasingly important
- The `get_comments` prompt is taken from the Tools and prompts page
- Source: https://developers.figma.com/docs/figma-mcp-server/trigger-specific-tools/ (fetched 2026-12-24)
- Source: https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/ (fetched 2026-12-24)

## Related

- [Tools and Prompts](./tools-and-prompts.md)
- [Write Effective Prompts](./write-effective-prompts.md)
- [Add Custom Rules](./add-custom-rules.md)

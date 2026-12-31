---
source: https://docs.slack.dev/reference/block-kit/blocks/markdown-block
---

# Markdown block

Renders standard Markdown (not Slack `mrkdwn`), aimed at LLM output from [apps using AI features](../ai-agents/agent-overview.md).

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "markdown",
            "text": "**Lots of information here!!**"
        }
    ]
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages, Home tabs |
| Compatible elements | — |

### Fields

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Always `markdown` |
| `text` | string | Yes | Standard Markdown; 12,000 characters total across all markdown blocks in one payload |
| `block_id` | string | No | Ignored and not retained |

### Supported Markdown

| Syntax | Result |
| --- | --- |
| `**bold**`, `__bold__` | Bold |
| `*italic*`, `_italic_` | Italic (can nest inside bold) |
| `***both***` | Bold italic |
| `[my text](https://example.com)` | Link; a Slack channel link renders as a channel element |
| `- item`, `1. item` | Unordered and ordered lists |
| `~~text~~` | Strikethrough |
| `# Header 1`, `## Header 2` | Header; every level has the same size |
| `` `code` `` | Inline code |
| `> quote` | Block quote |
| Triple backtick fence, with optional language | Code block, highlighted when a language is given |
| `---` | Divider line |
| Pipe table | Formatted table |
| `- [ ]`, `- [x]` | Task list with checkboxes |
| `![Logo](https://example.com/logo.png)` | Becomes a text hyperlink, not an image |
| Backslash escape | Works for backslash, backtick, `*`, `_`, `{}`, `[]`, `()`, `#`, `+`, `-`, `.`, `!`, `&` |

## Notes

- Slack translates the Markdown, so one markdown block may turn into several blocks.
- Not allowed as a child of a [layout block](./layout-block.md).

## Related

- [Rich text block](./rich-text-block.md)
- [Section block](./section-block.md)

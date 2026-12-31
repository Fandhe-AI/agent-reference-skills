---
source: https://docs.slack.dev/surfaces/canvases
---

# Canvases

Documents in Slack, attached to a channel or standalone, created and edited with markdown (Block Kit is not supported).

## Signature / Usage

`canvases.create` takes a `document_content` object; the only `type` is `markdown`:

```json
{
    "title": "The Best Canvas",
    "document_content": {
        "type": "markdown",
        "markdown": "|Header|Header2|\n|--|--|\n|content1|content2|"
    }
}
```

Mentions in canvas markdown:

```markdown
Why not join ![](#C123ABC456)
```

```markdown
![](@U123ABCDEFG)
```

```markdown
Why not join <#C123ABC456> and say hi to <@U123ABCDEFG>
```

Edit with `canvases.edit` (`canvas_id` plus `changes`):

```json
{
 "canvas_id": "F072RA30WRL",
 "changes": [{
 "operation": "insert_after",
 "document_content": {
 "type":"markdown",
 "markdown":"![graph](https://your_workspace_URL.slack.com/files/U071SRU8BA7/F073FVDABQS/image.png)"
 },
 "section_id": "temp:C:YKV9b3fab0f992e4080ae952deca"
 }]}
```

## Options / Props

| Item | Value |
| --- | --- |
| Markdown size | 1 MiB (1,048,576 characters) per `document_content`; applies to each change in `changes` |
| Table cells | 300 per table |
| Headings | h1–h3 |
| Elements | Blockquote, callout, bold, italic, strikethrough, lists, checklist, code block and span, column layout, divider, tables, links, emoji, mentions, file, message, user, canvas and website unfurls |
| Table cell content | Canvas links, checkboxes, links, lists, mentions, text styles, unfurls |
| Channel canvas | `conversations.canvases.create` with `channel_id` |
| Listing canvases | `files.list?types=canvas` |

## Notes

- Code blocks work in blockquotes, callouts and column layouts, but not in list items (`canvas_creation_failed` / `canvas_editing_failed`); in table cells use a code span. Find them with the `code_block` section type of `canvases.sections.lookup`.
- Labels on mentions (`<@U123ABCDEFG|Jane>`) are ignored, mentions inside code stay plain text, and special mentions such as `<!here>` are unsupported. Members without access see a `private channel` label.
- A reference unfurls as a card only when it is its own block (for example separated by blank lines); inside another element it shows as a title.
- Images take a public URL or a Slack file permalink (upload first, then `files.info`).
- Deno Slack SDK built-in canvas functions take `content` as [`expanded_rich_text`](https://docs.slack.dev/reference/types/expanded_rich_text-type) instead of markdown.

## Related

- [Choosing a surface](./surfaces.md)
- [`canvases.create`](https://docs.slack.dev/reference/methods/canvases.create)
- [`canvases.edit`](https://docs.slack.dev/reference/methods/canvases.edit)

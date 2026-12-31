---
source:
  - https://docs.slack.dev/reference/block-kit/block-elements/text-element
  - https://docs.slack.dev/reference/block-kit/block-elements/link-element
  - https://docs.slack.dev/reference/block-kit/block-elements/emoji-element
  - https://docs.slack.dev/reference/block-kit/block-elements/color-element
  - https://docs.slack.dev/reference/block-kit/block-elements/date-element
  - https://docs.slack.dev/reference/block-kit/block-elements/file-element
  - https://docs.slack.dev/reference/block-kit/block-elements/canvas-element
  - https://docs.slack.dev/reference/block-kit/block-elements/canvas-message-unfurl-element
  - https://docs.slack.dev/reference/block-kit/block-elements/list-record-element
  - https://docs.slack.dev/reference/block-kit/block-elements/salesforce-data-field-element
---

# Rich text inline elements

Content elements used inside rich text containers: text, links, emoji, colors, dates, and references to files, canvases, messages, list records and Salesforce fields.

## Signature / Usage

### text

```json
{
    "type": "text",
    "text": "I am a bold rich text block!",
    "style": {
        "bold": true
    }
}
```

### link

```json
{
    "type": "link",
    "url": "https://example.com/handbook",
    "text": "Lumen handbook",
    "style": {
        "bold": true
    }
}
```

### emoji

```json
{
    "type": "emoji",
    "name": "thumbsup::skin-tone-2",
    "unicode": "1f44d-1f3fb"
}
```

### color

```json
{
    "type": "color",
    "value": "#F405B3"
}
```

### date

```json
{
    "type": "date",
    "timestamp": 1735830000,
    "format": "{date_long} at {time}",
    "timezone": "America/New_York",
    "url": "https://example.com/all-hands",
    "fallback": "January 2, 2025"
}
```

### file

```json
{
    "type": "file",
    "file_id": "F0123456789"
}
```

### canvas

```json
{
    "type": "canvas",
    "file_id": "F123ABC456",
    "text": "Borant launch plan",
    "url": "https://example.com/canvas/F0123456789"
}
```

### canvas_message_unfurl

```json
{
    "type": "canvas_message_unfurl",
    "root_message_ts": "1783613573",
    "root_message_channel": "CABCDEFGHI"
}
```

### list_record

```json
{
    "type": "list_record",
    "file_id": "F0123456789",
    "record_id": "Rec0123456789",
    "text": "Login times out on mobile",
    "url": "https://example.slack.com/lists/T0123456789/F0123456789?record_id=Rec0123456789"
}
```

### salesforce_data_field

```json
{
    "type": "salesforce_data_field",
    "salesforce_record_id": "006ABC456DEF789",
    "salesforce_field_label": "Close Date",
    "salesforce_field_api_name": "CloseDate",
    "salesforce_include_field_label": true
}
```

## Options / Props

### Compatibility

| Source page | Available in surfaces | Works with blocks |
| --- | --- | --- |
| `text-element` | Modals, Messages, Home tabs | Rich text |
| `link-element` | Modals, Messages, Home tabs | Rich text |
| `emoji-element` | Modals, Messages, Home tabs | Rich text |
| `color-element` | Modals, Messages, Home tabs | Rich text |
| `date-element` | Modals, Messages, Home tabs | Rich text |
| `file-element` | Modals, Messages, Home tabs | Rich text |
| `canvas-element` | Modals, Messages, Home tabs | Rich text |
| `canvas-message-unfurl-element` | Modals, Messages, Home tabs | Rich text |
| `list-record-element` | Modals, Messages, Home tabs | Rich text |
| `salesforce-data-field-element` | Modals, Messages, Home tabs | Rich text |

### text

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `text`. |
| `text` | string | Required | Content; `\n` breaks the line. |
| `style` | object | Optional | See [Style object](#style-object), including `code`. |

### link

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `link`. |
| `url` | string | Required | Target URL. |
| `text` | string | Optional | Label replacing the URL. |
| `unsafe` | boolean | Optional | Marks the link as unsafe. |
| `from_llm` | boolean | Optional | Produced by an LLM. |
| `is_slack_url` | boolean | Optional | Points at Slack. |
| `truncated` | boolean | Optional | The link was truncated. |
| `style` | object | Optional | See [Style object](#style-object), including `code`. |

### emoji

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `emoji`. |
| `name` | string | Required | Emoji name with any skin tone, e.g. `wave::skin-tone-2`. |
| `unicode` | string | Optional | Hex code point(s) where applicable; join several with `-`. |
| `style` | object | Optional | See [Style object](#style-object). |

### color

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `color`. |
| `value` | string | Required | Hex color; a swatch appears beside it. |
| `style` | object | Optional | See [Style object](#style-object). |

### date

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `date`. |
| `timestamp` | integer | Required | Unix time, in seconds. |
| `format` | string | Required | Template with `{...}` tokens; other text stays literal. |
| `timezone` | string | Optional | E.g. `America/New_York`. |
| `url` | string | Optional | Turns the formatted result into a link. |
| `fallback` | string | Optional | Shown when parsing, formatting or display fails. |
| `style` | object | Optional | See [Style object](#style-object), including `code`. |

### date format tokens

| Token | Output |
| --- | --- |
| `{date_num}` | YYYY-MM-DD |
| `{date_slash}` | DD/MM/YYYY (locale preferences apply) |
| `{date_long}` | With weekday, e.g. `Monday, December 23rd, 2013` |
| `{date_long_full}` | No weekday, e.g. `August 9, 2020` |
| `{date_long_pretty}` | `yesterday` / `today` / `tomorrow`, else `{date_long}` |
| `{date}` | `{date_long_full}` minus the year, e.g. `August 9` |
| `{date_pretty}` | Relative day word, else `{date}` |
| `{date_short}` | Short month, e.g. `Aug 9, 2020` |
| `{date_short_pretty}` | Relative day word, else `{date_short}` |
| `{day_divider_pretty}` | Relative day word, else `{date_long}` (year omitted if current) |
| `{time}` | 12h or 24h per user preference, e.g. `2:34 PM` or `14:34` |
| `{time_secs}` | Same with seconds, e.g. `14:34:56` |
| `{ago}` | Elapsed time, e.g. `3 minutes ago` |

### file

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `file`. |
| `file_id` | string | Required | File shared in Slack. |
| `text` | string | Optional | File title. |
| `url` | string | Optional | File URL. |
| `is_skill_invocation` | boolean | Optional | Inserted as a skill invocation. |
| `style` | object | Optional | See [Style object](#style-object). |

### canvas

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `canvas`. |
| `file_id` | string | Required | Canvas ID. |
| `label` | string | Optional | Label for the canvas. |
| `hide_title` | boolean | Optional | Hides the title. |
| `section_id` | string | Optional | Link to a section inside the canvas. |
| `text` | string | Optional | Canvas title. |
| `url` | string | Optional | Canvas URL. |
| `is_skill_invocation` | boolean | Optional | Inserted as a skill invocation. |
| `style` | object | Optional | See [Style object](#style-object). |

### canvas_message_unfurl

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `canvas_message_unfurl`; renders an inline message preview within canvas content. |
| `root_message_ts` | string | Required | Root message timestamp. |
| `root_message_channel` | string | Required | Channel ID of the root message. |
| `style` | object | Optional | See [Style object](#style-object). |

### list_record

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `list_record`. |
| `file_id` | string | Required | ID of the list holding the record. |
| `record_id` | string | Optional | Record ID. |
| `view_id` | string | Optional | List view used to open the record. |
| `text` | string | Optional | Record title. |
| `url` | string | Optional | Record URL. |
| `style` | object | Optional | See [Style object](#style-object). |

### salesforce_data_field

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `salesforce_data_field`. |
| `salesforce_record_id` | string | Required | Salesforce record ID. |
| `salesforce_field_label` | string | Optional | Field label. |
| `salesforce_field_api_name` | string | Optional | Field API name. |
| `salesforce_include_field_label` | boolean | Optional | Prefix the value with its label. |
| `style` | object | Optional | See [Style object](#style-object). |

### Style object

| Property | Type | Default | Effect |
| --- | --- | --- | --- |
| `bold` | boolean | `false` | Bold. |
| `italic` | boolean | `false` | Italics. |
| `strike` | boolean | `false` | Strikethrough. |
| `highlight` | boolean | `false` | Highlight. |
| `client_highlight` | boolean | `false` | Slack client highlight style. |
| `underline` | boolean | `false` | Underline. |
| `unlink` | boolean | `false` | Plain text rather than a link. |
| `code` | boolean | `false` | Inline code (listed for `text`, `link`, `date`). |

## Notes

- All of these go in `rich_text_section` or `rich_text_quote` (in a list, inside an item's section). `rich_text_preformatted` accepts only `text` and `link`.
- To style part of a sentence, split it into several `text` elements.
- The `false` default is stated on the pages that document the style object in detail (`text`, `link`, `color`, `date`).
- Source inconsistencies: the `color` and `date` field descriptions list `unlink`, but their style tables omit it; the `link` and `date` descriptions list `code`, which their tables also omit.
- The source `canvas` example pairs `file_id` `F123ABC456` with a URL containing `F0123456789`.

## Related

- [Mention elements](./rich-text-mention-elements.md)
- [Rich text section element](./rich-text-section-element.md)
- [Rich text preformatted element](./rich-text-preformatted-element.md)

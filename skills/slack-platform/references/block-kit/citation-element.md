---
source: https://docs.slack.dev/reference/block-kit/block-elements/citation-element
---

# Citation element

`citation` attributes part of an AI-generated answer to its source, displayed as a numbered marker linking out.

## Signature / Usage

```json
{
    "type": "citation",
    "url": "https://example.slack.com/docs/T0123456789/F0123456789",
    "text": "Borant launch plan",
    "index": 1,
    "is_slack_url": true,
    "details": {
        "citation_type": "file",
        "descriptor": "Canvas",
        "file_id": "F0123456789"
    }
}
```

```json
{
    "type": "citation",
    "url": "https://example.slack.com/archives/C0123456789/p1720710212123456",
    "text": "Message in #help-desk",
    "index": 2,
    "is_slack_url": true,
    "details": {
        "citation_type": "message",
        "channel": "C0123456789",
        "message_ts": "1720710212.123456"
    }
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Modals, Messages, Home tabs |
| Works with blocks | Rich text |

### Fields

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Required | Always `citation`. |
| `url` | string | Required | Address of the source. |
| `text` | string | Required | Display text. |
| `details` | object | Required | One of the shapes below, selected by `citation_type`. |
| `index` | number | Optional | Number shown in the marker. |
| `from_llm` | boolean | Optional | The LLM produced the citation itself. |
| `is_slack_url` | boolean | Optional | The citation is a Slack URL. |

### `details`: file

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `citation_type` | string | Required | `file` |
| `file_id` | string | Required | Cited file ID. |
| `descriptor` | string | Optional | Short label, e.g. `Canvas`. |

### `details`: external

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `citation_type` | string | Required | `external` |
| `app_name` | string | Required | Source app name. |
| `app_icon_url` | string | Required | Source app icon URL. |

### `details`: web

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `citation_type` | string | Required | `web` |
| `display_name` | string | Required | Website name. |
| `title` | string | Optional | Page title. |
| `snippet` | string | Optional | Page excerpt. |

### `details`: message

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `citation_type` | string | Required | `message` |
| `channel` | string | Required | Channel ID holding the message. |
| `message_ts` | string | Required | Message timestamp. |

### `details`: memory

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `citation_type` | string | Required | `memory` |
| `memory_id` | string | Required | Memory ID. |

## Notes

- Place it in the `elements` of a `rich_text_section` or `rich_text_quote`; in a list, inside an item's section.

## Related

- [Rich text section element](./rich-text-section-element.md)
- [Rich text quote element](./rich-text-quote-element.md)
- [Rich text list element](./rich-text-list-element.md)

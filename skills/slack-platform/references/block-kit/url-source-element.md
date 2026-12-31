---
source: https://docs.slack.dev/reference/block-kit/block-elements/url-source-element
---

# URL source element

Link citing a web page an app used to produce a response.

## Signature / Usage

```json
{
    "type": "task_card",
    "task_id": "task_1",
    "title": "Scientific findings",
    "status": "complete",
    "sources": [
        {
            "type": "url",
            "url": "https://docs.example.com/",
            "text": "Tracy's delightful docs"
        }
    ]
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Messages |
| Works with blocks | Task card |

### Fields

| Field | Type | Required | Limit / Default | Description |
| --- | --- | --- | --- | --- |
| `type` | `string` | Yes | — | Always `url` |
| `url` | `string` | Yes | — | Source address; Slack does not verify that it resolves |
| `text` | `string` | Yes | — | Link label (a plain string, not a text object) |

## Notes

- Blocks: only the `sources` array of a [task card](https://docs.slack.dev/reference/block-kit/blocks/task-card-block), or of a task inside a [plan block](https://docs.slack.dev/reference/block-kit/blocks/plan-block).

## Related

- [Button](./button-element.md)

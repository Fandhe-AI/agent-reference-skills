---
source: https://docs.slack.dev/reference/block-kit/blocks/plan-block
---

# Plan block

Groups up to 50 related tasks under one title to show a multi-step process.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "plan",
            "title": "Preparing the Borant launch checklist",
            "tasks": [
                {
                    "task_id": "draft_checklist",
                    "title": "Draft the checklist",
                    "status": "pending"
                }
            ]
        }
    ]
}
```

## Options / Props

### Compatibility

| Item | Value |
| --- | --- |
| Available in surfaces | Messages |
| Compatible elements | — |

### Fields

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | string | Yes | Always `plan` |
| `title` | string | Yes | Plan title, plain text |
| `tasks` | object[] | Yes | Same fields as a [task card](./task-card-block.md) without `type`; each `task_id` unique; max 50 |
| `block_id` | string | No | Generated if omitted; max 255; unique per message and revision |

## Notes

- Use a plan for several related steps and a single task card for one action.
- Streaming: set `task_display_mode` to `plan` in [`chat.startStream`](https://docs.slack.dev/reference/methods/chat.startstream), and send [`plan_update` chunks](https://docs.slack.dev/reference/methods/chat.appendstream#plan_update-chunks) to change the title.
- The source contradicts itself: the plan examples use status `pending`, but the task card field table allows only `in_progress`, `complete`, `error`.

## Related

- [Task card block](./task-card-block.md)

---
source: https://docs.slack.dev/reference/block-kit/composition-objects/workflow-object
---

# Workflow object

Value of a workflow button's `workflow` field, holding the trigger of the workflow to start.

## Signature / Usage

```json
{
    "blocks": [
        {
            "type": "section",
            "text": {
                "text": "A message *with some bold text* and _some italicized text_.",
                "type": "mrkdwn"
            },
            "accessory": {
                "type": "workflow_button",
                "text": {
                    "type": "plain_text",
                    "text": "Run Workflow"
                },
                "action_id": "workflowbutton123",
                "workflow": {
                    "trigger": {
                        "url": "https://slack.com/shortcuts/Ft0123ABC456/xyz...zyx"
                    }
                }
            }
        }
    ]
}
```

## Options / Props

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `trigger` | object | Yes | [Trigger object](./trigger-object.md) |

## Related

- [Trigger object](./trigger-object.md)
- [Workflow button element](https://docs.slack.dev/reference/block-kit/block-elements/workflow-button-element)

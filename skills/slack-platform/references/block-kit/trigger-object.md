---
source: https://docs.slack.dev/reference/block-kit/composition-objects/trigger-object
---

# Trigger object

Link trigger URL (and optional input values) telling a workflow button which workflow to start.

## Signature / Usage

```json
                    "trigger": {
                        "url": "https://slack.com/shortcuts/Ft0123ABC456/xyz...zyx",
                        "customizable_input_parameters": [
                            {
                                "name": "input_parameter_a",
                                "value": "Value for input param A"
                            },
                            {
                                "name": "input_parameter_b",
                                "value": "Value for input param B"
                            }
                        ]
                    }
```

## Options / Props

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `url` | string | Yes | [Link trigger URL](https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-link-triggers) tied to a valid trigger |
| `customizable_input_parameters` | object[] | No | Objects with `name` and `value` |

## Notes

- Security: values in `customizable_input_parameters` may be visible client-side to end users. Never put secrets or sensitive data there.
- Each `name` must match a workflow input parameter whose mapping on the trigger has `customizable: true`; each `value` must match that parameter's type.
- Goes inside a [workflow object](./workflow-object.md).

## Related

- [Workflow object](./workflow-object.md)
- [Workflow button element](https://docs.slack.dev/reference/block-kit/block-elements/workflow-button-element)

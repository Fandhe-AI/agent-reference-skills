---
source:
  - https://docs.slack.dev/tools/bolt-python/legacy/steps-from-apps
  - https://docs.slack.dev/changelog/2023-08-workflow-steps-from-apps-step-back
---

# Steps from apps (deprecated)

Legacy `WorkflowStep` API. Steps from apps were retired on September 26, 2024 and no longer run; use custom steps.

## Signature / Usage

```python
from slack_bolt.workflows.step import WorkflowStep

def edit(ack, step, configure):
    pass

def save(ack, view, update):
    pass

def execute(step, complete, fail):
    pass

ws = WorkflowStep(
    callback_id="add_task",
    edit=edit,
    save=save,
    execute=execute,
)

app.step(ws)
```

## Options / Props

| Callback | Event | Utility |
| --- | --- | --- |
| `edit` | `workflow_step_edit` | `configure(blocks=..., submit_disabled=True)` |
| `save` | `view_submission` | `update(inputs=, outputs=, step_name=, step_image_url=)` |
| `execute` | `workflow_step_execute` | `complete(outputs=...)` or `fail(error={"message": ...})` |

## Notes

- The code is kept only to help read or migrate old apps.
- Deprecated and not interchangeable with Slack automation workflows.
- Each callback key accepts one function or a list. `WorkflowStepBuilder` offers a decorator style.
- The configuration modal cannot have `title`, `submit` or `close`; its `callback_id` defaults to the step's.
- All three events need handlers.

## Related

- [Custom steps](./custom-steps.md)

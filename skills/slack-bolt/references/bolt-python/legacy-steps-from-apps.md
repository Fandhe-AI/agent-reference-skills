---
source: https://docs.slack.dev/tools/bolt-python/legacy/steps-from-apps
---

# Steps from apps (deprecated)

Legacy `WorkflowStep` API, kept for maintaining old apps; use custom steps for new work.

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

- Deprecated and not interchangeable with Slack automation workflows.
- Each callback key accepts one function or a list. `WorkflowStepBuilder` offers a decorator style.
- The configuration modal cannot have `title`, `submit` or `close`; its `callback_id` defaults to the step's.
- All three events need handlers.

## Related

- [Custom steps](./custom-steps.md)

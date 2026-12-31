---
source: https://docs.slack.dev/tools/bolt-js/legacy/steps-from-apps
---

# Steps from Apps (deprecated)

The legacy `WorkflowStep` mechanism, deprecated and removed from Bolt v5; use custom steps.

## Signature / Usage

Only for reading or porting v4-and-earlier code:

```javascript
// Create a new WorkflowStep instance
const ws = new WorkflowStep('add_task', {
  edit: async ({ ack, step, configure }) => {},
  save: async ({ ack, step, update }) => {},
  execute: async ({ step, complete, fail }) => {},
});

app.step(ws);
```

## Options / Props

| Callback | Event | Utility |
| --- | --- | --- |
| `edit` | `workflow_step_edit` | `configure({ blocks })`, optional `submit_disabled` |
| `save` | `view_submission` | `update({ inputs, outputs, step_name, step_image_url })` |
| `execute` | `workflow_step_execute` | `complete()` / `fail()` |

## Notes

- Slack announced September 26, 2024 as the date Steps from Apps retire ([changelog](https://docs.slack.dev/changelog/2023-08-workflow-steps-from-apps-step-back)).
- All three events had to be handled.
- The configuration modal cannot set `title`, `submit` or `close`.
- These are not interchangeable with Slack automation workflows.
- With `processBeforeResponse: true`, awaiting `complete()` risked missing the 3-second deadline.

## Related

- [Custom steps](./custom-steps.md)
- [Migrating to v5](./migration-v5.md)

---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/steps-from-apps
---

# Steps from Apps (retired)

A retired Workflow Builder step mechanism built with `WorkflowStep`. Slack retired Steps from Apps on September 26, 2024: do not build on it, use custom steps. The code below only helps recognize legacy code.

## Signature / Usage

```java
import com.slack.api.bolt.App;
import com.slack.api.bolt.middleware.builtin.WorkflowStep;

App app = new App();

WorkflowStep step = WorkflowStep.builder()
  .callbackId("copy_review")
  .edit((req, ctx) -> { return ctx.ack(); })
  .save((req, ctx) -> { return ctx.ack(); })
  .execute((req, ctx) -> { return ctx.ack(); })
  .build();

app.step(step);
```

## Options / Props

| Listener | Event | Utility |
| --- | --- | --- |
| `edit` | `workflow_step_edit` | `ctx.configure(blocks)` opens the settings modal; `submit_disabled: true` blocks saving |
| `save` | `view_submission` | `ctx.update(inputs, outputs)`; `stepName` and `stepImageUrl` override defaults |
| `execute` | `workflow_step_execute` | `ctx.complete(outputs)` or `ctx.fail(error)` |

## Notes

- Retired; see the [changelog](https://docs.slack.dev/changelog/2023-08-workflow-steps-from-apps-step-back). These are not interchangeable with Slack automation workflows.
- All three listeners are required for a step to work.
- The settings modal cannot include `title`, `submit` or `close`; its `callback_id` defaults to the step's.
- The **Workflow Steps** app setting can no longer be turned on, and workflows containing these steps no longer run.
- Corrected from the official docs: the source guide calls the feature deprecated; the [changelog](https://docs.slack.dev/changelog/2023-08-workflow-steps-from-apps-step-back) shows it was retired.

## Related

- [Custom steps](./custom-steps.md)

---
source: https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-scheduled-triggers
---

# Scheduled triggers

Scheduled triggers start a workflow once or on a recurring cadence without user input.

## Signature / Usage

```js
// triggers/daily_maintenance_job.ts
import { Trigger } from "deno-slack-sdk/types.ts";
import workflowDef from "../workflows/maintenance_job.ts";
import { TriggerTypes } from "deno-slack-api/mod.ts";

/**
 * A trigger that periodically starts the "maintenance-job" workflow.
 */
const trigger: Trigger<typeof workflowDef.definition> = {
  type: TriggerTypes.Scheduled,
  name: "Trigger a scheduled maintenance job",
  workflow: `#/workflows/${workflowDef.definition.callback_id}`,
  inputs: {},
  schedule: {
    // Schedule the first execution 60 seconds from when the trigger is created
    start_time: new Date(new Date().getTime() + 60000).toISOString(),
    end_time: "2037-12-31T23:59:59Z",
    frequency: { type: "daily", repeats_every: 1 },
  },
};

export default trigger;
```

```bash
slack trigger create --trigger-def "path/to/trigger.ts"
```

Monthly frequency (excerpt: the `frequency` property of a trigger's `schedule`):

```js
    frequency: {
      type: "monthly",
      repeats_every: 3,
      on_days: ["Friday"],
      on_week_num: 1,
    },
```

## Options / Props

| Field | Required | Description |
| --- | --- | --- |
| `type` | yes | `TriggerTypes.Scheduled` |
| `name` | yes | Trigger name |
| `workflow` | yes | Path to the workflow |
| `schedule` | yes | When and how often |
| `description` | no | Description |
| `inputs` | no | Workflow inputs |

| `schedule` field | Required | Description |
| --- | --- | --- |
| `start_time` | yes | ISO date of the first run |
| `timezone` | no | Timezone string |
| `frequency` | no | Cadence object |
| `occurrence_count` | no | Maximum runs |
| `end_time` | no | No runs after this ISO date |

| `frequency.type` | `repeats_every` | `on_days` | `on_week_num` |
| --- | --- | --- | --- |
| `once` | - | - | - |
| `hourly` | required | - | - |
| `daily` | required | - | - |
| `weekly` | required | required | - |
| `monthly` | required | required, exactly one day (give `on_week_num` with it) | listed as optional (`1`-`4`, or `-1` for the last) |
| `yearly` | required | - | - |

| Context value | Content |
| --- | --- |
| `TriggerContextData.Scheduled.user_id` | User who created the trigger |
| `TriggerContextData.Scheduled.event_timestamp` | Dispatch time (Unix seconds) |

## Notes

- A `once` schedule takes neither `end_time` nor `occurrence_count`.
- Scheduled triggers are not interactive; use a link trigger for interactivity.
- At runtime, call `client.workflows.triggers.create` from a function (scope `triggers:write`); `start_time` must be in the future.
- Triggers made for a local run must be created again for the deployed app.
- The SDK types do not enforce the `repeats_every` and `on_days` marked required above.
- Corrected from the official docs: the guide lists `on_week_num` for every frequency and `repeats_every` for `once`; the SDK types accept `on_week_num` only for `monthly` and give `once` no field besides `type` (https://github.com/slackapi/deno-slack-api/blob/main/src/typed-method-types/workflows/triggers/scheduled.ts).
- Source inconsistencies: the monthly table marks `on_week_num` optional although `on_days` asks for it; the inputs text says `TriggerContextData.Shortcut.VALUE` on the scheduled page.

## Related

- [Triggers](./triggers.md)
- [Workflows](./workflows.md)

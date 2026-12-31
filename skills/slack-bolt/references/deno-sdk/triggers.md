---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/using-triggers
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-link-triggers
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/managing-triggers
---

# Triggers: overview, link triggers, management

Triggers start workflows; they are created with the CLI (static) or from function code at runtime (dynamic).

## Signature / Usage

Link trigger file:

```js
import { Trigger } from "deno-slack-sdk/types.ts";
import SampleWorkflow from "../workflows/sample_workflow.ts";
import { TriggerContextData, TriggerTypes } from "deno-slack-api/mod.ts";

const sampleTrigger: Trigger<typeof SampleWorkflow.definition> = {
  type: TriggerTypes.Shortcut,
  name: "Sample trigger",
  description: "A sample trigger",
  workflow: "#/workflows/sample_workflow",
  inputs: {
    interactivity: {
      value: TriggerContextData.Shortcut.interactivity,
    },
    channel: {
      value: TriggerContextData.Shortcut.channel_id,
    },
    user: {
      value: TriggerContextData.Shortcut.user_id,
    },
  },
};

export default sampleTrigger;
```

```bash
slack trigger create --trigger-def "path/to/trigger.ts"
```

Without a trigger file:

```
slack trigger create --workflow "#/workflows/your_workflow" --interactivity
```

Update, delete, and control access:

```bash
slack trigger update --trigger-id Ft123ABC --trigger-def "path/to/trigger.ts"
```

```bash
slack trigger delete --trigger-id FtABC123
```

```bash
slack trigger access --trigger-id Ft123ABC --channels C123ABC --organizations E123ABC --users U123ABC --workspaces T123ABC --grant
```

A workflow button that runs a link trigger with customizable inputs:

(excerpt: one element of a message's blocks; `MyWorkflow` is defined elsewhere)

```js
        {
          type: "workflow_button",
          text: {
            type: "plain_text",
            text: "Run Me",
          },
          workflow: {
            trigger: {
              url: "https://slack.com/shortcuts/Ft0123ABC456/123XYZ",
              customizable_input_parameters: [
                {
                  name: "some_customizable_parameter",
                  value: MyWorkflow.inputs.input_coming_from_elsewhere,
                },
              ],
            },
          },
        },
```

## Options / Props

| Trigger type | Starts a workflow |
| --- | --- |
| Link (`TriggerTypes.Shortcut`) | On a user's click, from a shortcut link, bookmark, slash command, or workflow button |
| [Scheduled](./scheduled-triggers.md) | At time intervals |
| [Event](./event-triggers.md) | On a Slack event |
| [Webhook](./webhook-triggers.md) | On a POST to a URL |

| Link trigger field | Required | Description |
| --- | --- | --- |
| `type` | yes | `TriggerTypes.Shortcut` |
| `name` | yes | Trigger name |
| `workflow` | yes | Path to the workflow |
| `description` | no | Description |
| `inputs` | no | Each input has a `value` or `customizable: true` |
| `shortcut.button_text` | no | Shortcut button text |

| `TriggerContextData.Shortcut.*` | Available when |
| --- | --- |
| `user_id`, `interactivity`, `event_timestamp` | Always |
| `location` | No condition stated; the value names where it was invoked: `message`, `bookmark`, or `button` |
| `channel_id`, `message_ts` | Invoked from a channel, DM, or MPDM |
| `bookmark_id` | Invoked from a bookmark |
| `action_id`, `block_id` | Invoked from a workflow button |

| `slack trigger access` flag | Target |
| --- | --- |
| `--grant` / `--revoke` | Direction |
| `--app-collaborators`, `--everyone` | Groups (listed for grant) |
| `--channels`, `--users`, `--organizations`, `--workspaces` | Comma-separated IDs |

## Notes

- Triggers for local (`slack run`) and deployed (`slack deploy`) apps are separate; create them again for production.
- A custom trigger directory is declared as `config.trigger-paths` in `.slack/hooks.json` (default `/triggers`).
- A new trigger is usable by anyone in the workspace until access is restricted.
- Runtime use needs `triggers:write`: `client.workflows.triggers.create`, `update` (full payload plus `trigger_id`), and `delete`. Store the returned `trigger.id`.
- `slack trigger list` shows triggers per environment (`--app local` for local ones).
- Corrected from the official docs: the managing-triggers guide writes `slack triggers list` and `slack run --show-triggers`; the command references list `slack trigger list`, and `slack run` has no `--show-triggers` flag.
- Workflow buttons work in messages and attachments, not views; a link trigger allows at most 10 customizable inputs, of type `string`, `channel_id`, or `user_id`.
- Customizable values may be visible to end users: never pass secrets, and validate authorization and values inside the workflow.
- Source inconsistencies: the runtime example uses `await` in a non-async handler; a section on the link trigger page is headed as scheduled; the button trigger sample mixes `SomeWorkflow` and `MyWorkflow`; the text about non-customizable inputs appears to mean customizable ones.

## Related

- [Workflows](./workflows.md)
- [Scheduled triggers](./scheduled-triggers.md)
- [Event triggers](./event-triggers.md)
- [Webhook triggers](./webhook-triggers.md)

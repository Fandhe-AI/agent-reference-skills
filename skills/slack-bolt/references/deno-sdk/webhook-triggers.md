---
source: https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-webhook-triggers
---

# Webhook triggers

Webhook triggers start a workflow when a URL receives a POST request, for activity outside Slack.

## Signature / Usage

(excerpt: imports are omitted)

```js
const trigger: Trigger<typeof ExampleWorkflow.definition> = {
  type: TriggerTypes.Webhook,
  name: "sends 'how cool is that' to my fav channel",
  description: "runs the example workflow",
  // "myWorkflow" must be a valid callback_id of a workflow
  workflow: "#/workflows/myWorkflow",
  inputs: {
    stringToReverse: {
      value: "how cool is that",
    },
    channel: {
      value: "{{data.channel}}",
    },
  },
};

export default trigger;
```

```bash
slack trigger create --trigger-def "path/to/trigger.ts"
```

Invoke it:

```
curl \
  -X POST "https://hooks.slack.com/triggers/T123ABC456/.../..." \
  --header "Content-Type: application/json; charset=utf-8" \
  --data '{"channel":"C123ABC456"}'
```

```
{
  "ok":true
}
```

## Options / Props

| Field | Required | Description |
| --- | --- | --- |
| `type` | yes | `TriggerTypes.Webhook` |
| `name` | yes | Trigger name |
| `workflow` | yes | Path to the workflow |
| `description` | no | Description |
| `inputs` | no | Workflow inputs; `{{data.<key>}}` reads the POST body |
| `webhook.filter` | no | Same format as [event trigger filters](./event-triggers.md) |

## Notes

- The POSTed JSON must be flat; nested objects return `parameter_validation_failed`.
- Not interactive; use a link trigger for interactivity.
- Not from the official page: keep the trigger URL private, because a POST to it starts the workflow.
- Runtime creation uses `client.workflows.triggers.create` with scope `triggers:write`.
- Source inconsistencies: the runtime section is headed "Create an event trigger at runtime", one skeleton ends with `);` instead of `});`, and the example uses `await` in a non-async handler.

## Related

- [Triggers](./triggers.md)
- [Security and admin approval](./security-and-admin-approval.md)

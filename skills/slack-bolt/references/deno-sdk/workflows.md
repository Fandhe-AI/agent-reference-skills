---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-workflows
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-slack-functions
---

# Workflows

`DefineWorkflow` declares a workflow; `addStep` chains Slack functions and custom functions that run in order.

## Signature / Usage

```javascript
import { DefineWorkflow, Schema } from "deno-slack-sdk/mod.ts";

// Define a workflow that can pass the parameters for the Slack function
const myWorkflow = DefineWorkflow({
  callback_id: "channel-creator",
  title: "Channel Creator",
  input_parameters: {
    properties: { channel_name: { type: Schema.types.string } },
    required: ["channel_name"],
  },
});

const createChannelStep = myWorkflow.addStep(
  Schema.slack.functions.CreateChannel,
  {
    channel_name: myWorkflow.inputs.channel_name,
    is_private: false,
  },
);

export default myWorkflow;
```

Register the workflow in the manifest:

(excerpt: the imports are omitted and `SayHelloWorkflow` is a workflow defined elsewhere)

```javascript
export default Manifest({
  name: "sayhello",
  description: "A deno app with an example workflow",
  icon: "assets/icon.png",
  workflows: [SayHelloWorkflow], // Add your workflow here
  botScopes: ["commands", "chat:write", "chat:write.public"],
});
```

## Options / Props

| Definition property | Required | Description |
| --- | --- | --- |
| `callback_id` | yes | Unique component ID |
| `title` | yes | Display name in slugs, unfurl cards, and some modals |
| `description` | no | Text description |
| `input_parameters` | no | `properties` (each with `type`, `description`, optional `default`) and `required` |

`addStep(function, inputs)` takes a function definition or `Schema.slack.functions.*` and its inputs.

## Notes

- A workflow does not execute if a required input is missing.
- Define with `input_parameters`; read values with `inputs`.
- A step's results are read from the object `addStep` returns, as `step.outputs.<name>`.
- A workflow with an `OpenForm` step needs an `interactivity` input, and the form must be first or follow an interactive step.
- Function timeouts inside workflows: 60 s deployed, 15 s local (10 s for deployed interactivity payloads).
- Guests and external users may be blocked depending on the scopes the workflow's functions use.
- Source inconsistency: a follow-on step example reads `SomeFunction.outputs.exampleOutput` from the function definition instead of the step result.

## Related

- [Custom functions](./functions.md)
- [Forms](./forms.md)
- [Triggers](./triggers.md)
- [Custom function access](./custom-function-access.md)

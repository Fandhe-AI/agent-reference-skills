---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/send_message
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/send_dm
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/send_ephemeral_message
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/reply_in_thread
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/open_form
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions/delay
---

# Slack functions: messaging, forms, delay

Built-in `Schema.slack.functions.*` steps for posting messages, opening forms, and pausing a workflow.

## Signature / Usage

Add a built-in function as a workflow step with `addStep`.

(excerpts throughout this section: `ExampleWorkflow`, `SayHelloWorkflow`, `sendMessageStep`, and `Schema` are defined or imported elsewhere)

```ts
const sendEphemeralMessageStep = ExampleWorkflow.addStep(
  Schema.slack.functions.SendEphemeralMessage,
  {
    channel_id: "C082T4F6S1N",
    user_id: "U0J46F228L0",
    message: "Someone in this conversation is not accurately representing reality. Converse further with care.",
  },
);
```

Reply in the thread of a message sent by an earlier step:

```
const replyInThreadStep = ExampleWorkflow.addStep(
  Schema.slack.functions.ReplyInThread,
  {
    message_context: sendMessageStep.outputs.message_context,
    reply_broadcast: false,
    message: "Thank you for submitting a message to #sos, Gilligan.",
  },
);
```

Open a form:

```
const openFormStep = SayHelloWorkflow.addStep(
  Schema.slack.functions.OpenForm,
  {
    title: "Send a greeting",
    interactivity: SayHelloWorkflow.inputs.interactivity,
    submit_label: "Send",
    fields: {
      elements: [{
        name: "recipient",
        title: "Recipient",
        type: Schema.slack.types.user_id,
      }, {
        name: "channel",
        title: "Channel to send message to",
        type: Schema.slack.types.channel_id,
        default: SayHelloWorkflow.inputs.channel,
      }, {
        name: "message",
        title: "Message to recipient",
        type: Schema.types.string,
        long: true,
      }],
      required: ["recipient", "channel", "message"],
    },
  },
);
```

## Options / Props

| Function | Required inputs | Optional inputs | Outputs | Scopes |
| --- | --- | --- | --- | --- |
| `SendMessage` | `channel_id`, `message` | `interactive_blocks`, `metadata`, `files` | `message_timestamp`, `message_link`, `message_context`; optional `action`, `interactivity` | `chat:write`, `channels:read` |
| `SendDm` | `user_id`, `message` | `interactive_blocks`, `files` | `message_timestamp`, `message_link`, `message_context`; optional `action`, `interactivity` | `chat:write` |
| `SendEphemeralMessage` | `channel_id`, `user_id`, `message` | `thread_ts` | `message_ts` | `chat:write` |
| `ReplyInThread` | `message_context`, `message` | `interactive_blocks`, `metadata`, `reply_broadcast`, `files` | `message_context`, `message_link` | `chat:write`, `chat:write.public` |
| `OpenForm` | `title`, `interactivity`, `fields` | `description`, `submit_label` | `fields`, `interactivity` | none additional |
| `Delay` | `minutes_to_delay` (integer) | none | none | none additional |

Form element properties for `OpenForm` `fields.elements`:

| Property | Type | Required | Purpose |
| --- | --- | --- | --- |
| `name` | `string` | yes | Internal element name |
| `title` | `string` | yes | Label, max 25 characters |
| `type` | `Schema.types.*` / `Schema.slack.types.*` | yes | Kind of element |
| `description` | `string` | no | Help text |
| `default` | same as `type` | no | Initial value |

## Notes

- To DM a user use `send_dm`, since `send_message` cannot. The `message` input of `send_message` takes `rich_text` without interactive content.
- `SendMessage` `interactive_blocks` accepts only `button` and `workflow_button`; do not pass non-interactive elements through it.
- With a button in a `SendMessage` or `SendDm` message, the step does not finish until a user clicks it.
- `ReplyInThread` `interactive_blocks` accepts only `workflow_button`, wrapped in a block such as a section block.
- `metadata` on a message can be used by a [message metadata event trigger](./message-metadata-events.md).
- The `OpenForm` title is limited to 24 characters (8 Japanese characters).
- Links in Markdown work in the form's top-level description, not in element descriptions.
- `OpenForm` must be the first workflow step, or follow an interactive step that yields a fresh interactivity pointer.
- `minutes_to_delay` has a maximum of `10080` (7 days).
- Source inconsistency: `send_dm` and `send_ephemeral_message` list `user_id` with type `Schema.slack.types.usergroup_id`.
- Source inconsistency: the `open_form` schema reference reads `slack#/functions/functions/open_form`, and its per-type parameter table is an unfinished TODO.
- Source inconsistency: the `send_message` parameter list omits `interactive_blocks`, which the same page describes and uses.
- Corrected from the official docs: the `send_dm` page lists `metadata` and `thread_ts` inputs and a `message_ts` output; the SDK definition has neither input and names the output `message_timestamp` (https://github.com/slackapi/deno-slack-sdk/blob/main/src/schema/slack/functions/send_dm.ts).
- Corrected from the official docs: the `send_message` parameter list omits the `message_context` output and the `metadata` input that the SDK definition declares (https://github.com/slackapi/deno-slack-sdk/blob/main/src/schema/slack/functions/send_message.ts).

## Related

- [Forms](./forms.md)
- [Workflows](./workflows.md)
- [Slack functions: channels and user groups](./slack-functions-channels.md)
- [Slack functions: canvases](./slack-functions-canvas.md)

---
source: https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-a-form
---

# Forms

The `OpenForm` Slack function collects static user input inside a workflow.

## Signature / Usage

The workflow needs an `interactivity` input parameter (excerpt of `DefineWorkflow`; `Schema` is imported elsewhere):

```javascript
  input_parameters: {
    properties: {
      interactivity: {
        type: Schema.slack.types.interactivity,
      },
      channel: {
        type: Schema.slack.types.channel_id,
      },
    },
    required: ["interactivity"],
  },
```

(excerpt: `GreetingWorkflow` and `Schema` are defined or imported elsewhere)

```javascript
const inputForm = GreetingWorkflow.addStep(
  Schema.slack.functions.OpenForm,
  {
    title: "Send a greeting",
    interactivity: GreetingWorkflow.inputs.interactivity,
    submit_label: "Send greeting",
    fields: {
      elements: [{
        name: "recipient",
        title: "Recipient",
        type: Schema.slack.types.user_id,
      }, {
        name: "channel",
        title: "Channel to send message to",
        type: Schema.slack.types.channel_id,
        default: GreetingWorkflow.inputs.channel,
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

Read values in later steps from `outputs.fields`:

(excerpt: `GreetingWorkflow`, `GreetingFunctionDefinition`, and `inputForm` are defined elsewhere)

```javascript
const greetingFunctionStep = GreetingWorkflow.addStep(
  GreetingFunctionDefinition,
  {
    recipient: inputForm.outputs.fields.recipient,
    message: inputForm.outputs.fields.message,
  },
);
```

## Options / Props

| Element property | Type | Required | Description |
| --- | --- | --- | --- |
| `name` | String | yes | Internal element name |
| `title` | String | yes | Label, max 25 characters |
| `type` | `Schema.types.*` / `Schema.slack.types.*` | yes | Element type |
| `description` | String | no | Help text |
| `default` | same as `type` | no | Initial value |

| Element type | Parameters besides `title`, `description`, `type` | Rendering / notes |
| --- | --- | --- |
| `Schema.types.string` | `default`, `minLength`, `maxLength`, `format`, `enum`, `choices`, `long` | `long: true` is multi-line; `format` is `email` or `url` |
| `Schema.types.boolean` | `default` | Radio button |
| `Schema.types.integer` | `default`, `enum`, `choices`, `minimum`, `maximum` | Whole number |
| `Schema.types.number` | `default`, `enum`, `choices`, `minimum`, `maximum` | Decimals allowed |
| `Schema.types.array` | `default`, `items` (required, with `type`), `maxItems`, `display_type` | Items: string, `channel_id`, `user_id` |
| `Schema.slack.types.date` | `default`, `enum`, `choices` | `YYYY-MM-DD` string |
| `Schema.slack.types.timestamp` | `default`, `enum`, `choices` | Unix seconds, date picker |
| `Schema.slack.types.user_id` | `default`, `enum`, `choices` | User picker |
| `Schema.slack.types.channel_id` | `default`, `enum`, `choices` | Channel picker |
| `Schema.slack.types.rich_text` | `default` | Cannot be converted to a string |
| `Schema.slack.types.file_id` | `allowed_filetypes_group`, `allowed_filetypes` | Needs `files:read` |

## Notes

- A form is static: it cannot update itself based on user input.
- Form outputs are `fields` (same names as the elements) and `interactivity`.
- `display_type` (`multi_static_select` default, or `checkboxes`) applies to string arrays with `enum`.
- Markdown links work in the form description, not in element descriptions.
- `OpenForm` must be the first step or follow an interactive step, such as a `SendMessage` button.
- Validate both that the user is allowed to submit the input and that the value is expected.
- Custom functions that need interactivity inputs are not supported in Workflow Builder.

## Related

- [Slack functions: messaging, forms, delay](./slack-functions-messaging.md)
- [Interactive messages and modals](./interactivity.md)
- [Triggers](./triggers.md)

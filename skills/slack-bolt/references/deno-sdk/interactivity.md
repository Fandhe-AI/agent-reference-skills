---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/adding-interactivity
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-an-interactive-message
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-an-interactive-modal
---

# Interactive messages and modals

Handlers chained onto `SlackFunction` react to Block Kit actions, external select menus, and modal events.

## Signature / Usage

Post buttons and keep the execution open (excerpt):

```javascript
    return {
      completed: false,
    };
```

Handle the buttons, then complete the function (excerpt; the message update is left out; `APPROVE_ID` and `DENY_ID` are action ID constants defined elsewhere):

Adapted (not in the official docs): the result of `completeSuccess` is checked.

```javascript
.addBlockActionsHandler(
  // listen for interactions with components with the following action_ids
  [APPROVE_ID, DENY_ID],
  // interactions with the above two action_ids get handled by the function below
  async function ({ action, body, client }) {
    console.log("Incoming action handler invocation", action);

    const approved = action.action_id === APPROVE_ID;

    const completion = await client.functions.completeSuccess({
      function_execution_id: body.function_data.execution_id,
      outputs: {},
    });
    if (!completion.ok) {
      console.error("functions.completeSuccess failed", completion.error);
    }
  },
);
```

Open a modal from a link trigger using `inputs.interactivity` (excerpt; `client` and `inputs` come from the function handler):

Adapted (not in the official docs): the failure check reads `ok` instead of `error`, and the message is shortened.

```javascript
    const response = await client.views.open({
      interactivity_pointer: inputs.interactivity.interactivity_pointer,
      view: {
        "type": "modal",
        // Note that this ID can be used for dispatching view_submission and view_closed events.
        "callback_id": "first-page",
        // This option is required to be notified when this modal is closed by the user
        "notify_on_close": true,
        "title": { "type": "plain_text", "text": "My App" },
        "submit": { "type": "plain_text", "text": "Next" },
        "close": { "type": "plain_text", "text": "Close" },
        "blocks": [
          {
            "type": "input",
            "block_id": "first_text",
            "element": { "type": "plain_text_input", "action_id": "action" },
            "label": { "type": "plain_text", "text": "First" },
          },
        ],
      },
    });
    if (!response.ok) {
      return { error: `Failed to open the modal: ${response.error}` };
    }
    return { completed: false };
```

Validate a submission and show field errors (excerpt):

```javascript
  .addViewSubmissionHandler(["first-page"], ({ view }) => {
    // Extract the input values from the view data
    const firstText = view.state.values.first_text.action.value;
    // Input validations
    if (firstText.length < 20) {
      return {
        response_action: "errors",
        // The key must be a valid block_id in the blocks on a modal
        errors: { first_text: "Must be 20 characters or longer" },
      };
    }
  })
```

Fail a function (excerpt; `client` and `body` come from a block or view handler):

Adapted (not in the official docs): the result of `completeError` is checked.

```javascript
const response = await client.functions.completeError({
  function_execution_id: body.function_data.execution_id,
  error: "Error completing function",
});
if (!response.ok) {
  console.error("functions.completeError failed", response.error);
}
```

## Options / Props

| Method | Used for | Surfaces |
| --- | --- | --- |
| `addBlockActionsHandler(constraint, handler)` | Block element interactions | Messages, modals |
| `addBlockSuggestionHandler(constraint, handler)` | Options for external-data select menus | Messages, modals |
| `addViewSubmissionHandler(constraint, handler)` | Modal submit | Modals |
| `addViewClosedHandler(constraint, handler)` | Modal close | Modals |
| `addUnhandledEventHandler(handler)` | Anything unmatched | Messages, modals |

| Constraint | Matching |
| --- | --- |
| `string` | Exact match |
| `string[]` | Any of the values |
| `RegExp` | Pattern match |
| `{ block_id?, action_id? }` (block handlers only) | All provided properties must match |

| `response_action` | Effect |
| --- | --- |
| `update` | Replace the view |
| `push` | Push a new view onto the stack |
| `errors` | Show errors keyed by `block_id` |

## Notes

- Interactivity requires an `interactivity` parameter, so only user action can open a form or modal. It is short-lived.
- For modals opened from a block or view event, use `body.interactivity.interactivity_pointer`, not `inputs`.
- Handlers receive the same context properties as the function.
- `view_closed` fires only if the view set `notify_on_close: true`.
- `private_metadata` carries state between views, up to 3,000 characters.
- Views can also be changed with `views.update` or `views.push`.
- Returning nothing from a closed handler leaves the workflow stopped. `completeSuccess` forces later steps to cope with missing outputs; `completeError` notifies admins through Slackbot.
- Deployed `block_actions`, `block_suggestion`, `view_submission`, and `view_closed` handling times out after 10 seconds.
- Custom functions needing interactivity inputs are not supported in Workflow Builder.
- Source inconsistency: the official `view_closed` examples use `await` in a non-async function, reference an undeclared `body`, and include `() => ({ client, body }) {`; the Block Kit action modal skeleton has broken brackets.

## Related

- [Forms](./forms.md)
- [Custom functions](./functions.md)
- [Workflow app patterns](./patterns.md)

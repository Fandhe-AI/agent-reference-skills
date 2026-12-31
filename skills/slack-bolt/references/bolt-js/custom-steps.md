---
source:
  - https://docs.slack.dev/tools/bolt-js/concepts/custom-steps
  - https://docs.slack.dev/tools/bolt-js/tutorials/custom-steps
  - https://docs.slack.dev/tools/bolt-js/tutorials/custom-steps-workflow-builder-new
  - https://docs.slack.dev/tools/bolt-js/tutorials/custom-steps-workflow-builder-existing
---

# Custom steps

`app.function()` implements a Workflow Builder step declared under `functions` in the app manifest.

## Signature / Usage

```js
// This sample custom step formats an input and outputs it
app.function('sample_custom_step', async ({ inputs, complete, fail, logger }) => {
  try {
    const { message } = inputs;

    await complete({
      outputs: {
        message: `:wave: You submitted the following message: \n\n>${message}`,
      },
    });
  } catch (error) {
    logger.error(error);
    await fail({ error: `Failed to handle a function request: ${error}` });
  }
});
```

Finishing later, from an interaction the step created:

```js
app.action('sample_button', async ({ ack, body, client, complete, fail, logger }) => {
  try {
    await ack();

    const { channel, message, user } = body;
    // Functions should be marked as successfully completed using `complete` or
    // as having failed using `fail`, else they'll remain in an 'In progress' state.
    await complete({ outputs: { user_id: user.id } });

    await client.chat.update({
      channel: channel.id,
      ts: message.ts,
      text: 'Function completed successfully!',
    });
  } catch (error) {
    logger.error(error);
    await fail({ error: `Failed to handle a function request: ${error}` });
  }
});
```

Manifest entry (excerpt: the `output_parameters` block declaring `message`, required by the `complete()` call above, is left out) and related settings:

```js
"functions": {
    "sample_custom_step": {
        "title": "Sample custom step",
        "description": "Run a sample custom step",
        "input_parameters": {
            "message": {
                "type": "string",
                "title": "Message",
                "description": "A message to be formatted by a custom step",
                "is_required": true,
            }
        },
    }
}
```

```json
"settings": {
	...
	"function_runtime": "remote"
}
```

## Options / Props

Listener utilities:

| Name | Description |
| --- | --- |
| `inputs` | Values of `input_parameters` |
| `complete({ outputs })` | Success; calls `functions.completeSuccess`; outputs must match `output_parameters` |
| `fail({ error })` | Failure; calls `functions.completeError`; `error` is shown to users |
| `client` | `WebClient` |

Step definition:

| Field | Type | Required | Notes |
| --- | --- | --- | --- |
| callback_id (key) | string | yes | Max 100 characters; must equal the `app.function()` ID |
| `title` | string | yes | Max 255 characters |
| `description` | string | no | |
| `input_parameters`, `output_parameters` | object | no | Unique keys |

Parameter properties: `type`, `title`, `description`, `hint`, `dynamic_options` (`function`, `inputs`), `is_required` (manifest v1 only; v2 uses a `required` array).

## Notes

- Manifest needs: `settings.org_deploy_enabled: true`, the `function_executed` bot event, and for apps built by editing the manifest, `function_runtime: "remote"`.
- Install at organization level, or the steps do not appear in Workflow Builder; non-admins need an Org Admin collaborator.
- Every step must end with `complete()` or `fail()`, either in the function handler or in the follow-up interaction handler.
- Function-scoped interactivity receives the originating `inputs`, `complete` and `fail`.
- Some tutorial action handlers omit `ack()`; the concept page requires it.
- Apps with custom steps cannot be publicly distributed or listed in the Slack Marketplace. Standalone workspaces can use them only within that workspace.
- Custom steps require a paid plan (a Developer Program sandbox works).
- Source inconsistencies: the tutorial sample manifest writes `"required": { "user_id" }` (not valid JSON); one tutorial calls the button action ID `sample_click` while its code uses `sample_button`; another says the feature needs Bolt 1.20.0 or later.
- Sample repository: `https://github.com/slack-samples/bolt-js-custom-step-template`.

### Function-scoped tokens

```javascript
const app = new App({
  signingSecret: process.env.SLACK_SIGNING_SECRET,
  token: process.env.SLACK_BOT_TOKEN,
  attachFunctionToken: false,
});
```

By default `client` uses the function-scoped bot token when the execution provides one. With `attachFunctionToken: false` it uses the authorized bot token, or a user token if there is no bot token. The token is also `context.functionBotAccessToken`; never log it.

## Related

- [Dynamic options](./custom-steps-dynamic-options.md)
- [Migrating to v5](./migration-v5.md)

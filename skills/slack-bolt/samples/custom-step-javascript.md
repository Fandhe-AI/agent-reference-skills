---
source:
  - https://docs.slack.dev/tools/bolt-js/concepts/custom-steps
  - https://docs.slack.dev/tools/bolt-js/tutorials/custom-steps
  - https://docs.slack.dev/tools/bolt-js/tutorials/custom-steps-workflow-builder-new
  - https://docs.slack.dev/tools/bolt-js/creating-an-app
  - https://docs.slack.dev/reference/app-manifest
---

# Custom step with Bolt for JavaScript

A Workflow Builder step that sends a button to a user and completes when it is clicked, with its manifest definition.

The manifest definition, from <https://docs.slack.dev/tools/bolt-js/concepts/custom-steps> (excerpt: the rest of the manifest is omitted):

Adapted (not in the official docs): the trailing comma after the input parameter's `"is_required": true` is removed.

```json
...
"functions": {
    "custom_step_button": {
        "title": "Custom step with a button",
        "description": "Custom step that waits for a button click",
        "input_parameters": {
            "user_id": {
                "type": "slack#/types/user_id",
                "title": "User",
                "description": "The recipient of a message with a button",
                "is_required": true
            }
        },
        "output_parameters": {
            "user_id": {
                "type": "slack#/types/user_id",
                "title": "User",
                "description": "The user that completed the function",
                "is_required": true
            }
        }
    }
}
```

The step and button listeners, from the same page:

```js
/** This sample custom step posts a message with a button */
app.function('custom_step_button', async ({ client, inputs, fail, logger }) => {
  try {
    const { user_id } = inputs;

    await client.chat.postMessage({
      channel: user_id,
      text: 'Click the button to signal the function has completed',
      blocks: [
        {
          type: 'section',
          text: {
            type: 'mrkdwn',
            text: 'Click the button to signal the function has completed',
          },
          accessory: {
            type: 'button',
            text: {
              type: 'plain_text',
              text: 'Complete function',
            },
            action_id: 'sample_button',
          },
        },
      ],
    });
  } catch (error) {
    logger.error(error);
    await fail({ error: `Failed to handle a function request: ${error}` });
  }
});

/** Your listener will be called every time a block element with the action_id "sample_button" is triggered */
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

The listeners need an `app`. A Socket Mode `app.js` from <https://docs.slack.dev/tools/bolt-js/creating-an-app>:

```javascript
import { App } from '@slack/bolt';

// Initializes your app with your Slack app and bot token
const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  socketMode: true,
  appToken: process.env.SLACK_APP_TOKEN,
});

(async () => {
  // Start your app
  await app.start();

  app.logger.info('⚡️ Bolt app is running!');
})();
```

## Notes

- Register the listeners after `app` is created and before the start call.
- The manifest snippet is a fragment: merge the `functions` object into your manifest without the leading `...`. The source snippet has a trailing comma, which JSON does not allow.
- The `callback_id` passed to `app.function()` must also be defined in `functions`. The step has to be finished with `complete()` or `fail()`, here from the button listener.
- The manifest also needs `settings.function_runtime` set to `remote`, `settings.org_deploy_enabled` set to `true` and the `function_executed` bot event. On an Enterprise organization, install at the organization level so that the step shows up in Workflow Builder; a standalone workspace can install and use it on that same workspace.
- The parameter maps above use the v1 manifest shape. A v2 manifest nests them under `properties` with a `required` array ([app manifest reference](https://docs.slack.dev/reference/app-manifest)).
- The bot needs the `chat:write` scope for the message. For the Socket Mode `app.js`, enable Socket Mode and Interactivity, create an app-level token with `connections:write`, and set `SLACK_BOT_TOKEN` and `SLACK_APP_TOKEN`.
- `app.js` uses `import`, so the project needs `npm pkg set type=module`.
- Custom steps require a paid plan.

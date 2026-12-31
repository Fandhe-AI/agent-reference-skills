---
source:
  - https://docs.slack.dev/surfaces/modals
  - https://docs.slack.dev/tools/bolt-js/concepts/acknowledge
---

# Modal with input validation

Open a modal from a slash command, and reject invalid input on `view_submission`.

Opening a modal from a command ([modals](../references/surfaces-interactivity/modals.md)):

```js
// Open a modal in response to a user interaction, such as a slash command
app.command('/open-modal', async ({ ack, body, client, logger }) => {
  // Acknowledge the command request
  await ack();

  try {
    const result = await client.views.open({
      // Pass a valid trigger_id within 3 seconds of receiving it
      trigger_id: body.trigger_id,
      view: {
        type: 'modal',
        callback_id: 'modal-identifier',
        title: {
          type: 'plain_text',
          text: 'Just a modal'
        },
        blocks: [
          {
            type: 'section',
            block_id: 'section-identifier',
            text: {
              type: 'mrkdwn',
              text: '*Welcome* to ~my~ Block Kit _modal_!'
            },
            accessory: {
              type: 'button',
              text: {
                type: 'plain_text',
                text: 'Just a button'
              },
              action_id: 'button-identifier'
            }
          }
        ]
      }
    });
    logger.info(result);
  } catch (error) {
    logger.error(error);
  }
});
```

Validating a submission ([Bolt acknowledge](https://docs.slack.dev/tools/bolt-js/concepts/acknowledge)):

```javascript
// Regex to determine if this is a valid email
let isEmail = /^[\w\-\.]+@([\w\-]+\.)+[\w\-]+$/;
// This uses a constraint object to listen for modal submissions with a callback_id of ticket_submit
app.view('ticket_submit', async ({ ack, view }) => {
  // get the email value from the input block with `email_address` as the block_id
  const email = view.state.values['email_address']['input_a'].value;

  // if it’s a valid email, accept the submission
  if (email && isEmail.test(email)) {
    await ack();
  } else {
    // if it isn’t a valid email, acknowledge with an error
    await ack({
      response_action: 'errors',
      errors: {
        email_address: 'Sorry, this isn’t a valid email',
      },
    });
  }
});
```

Without Bolt, send this body in the HTTP response; each key is the `block_id` of an input block ([modals](../references/surfaces-interactivity/modals.md)):

```json
{
  "response_action": "errors",
  "errors": {
    "ticket-due-date": "You may not select a due date in the past"
  }
}
```

## Notes

- The two listeners come from separate examples and do not connect as written. For the handler to receive the modal, the view needs `callback_id` `ticket_submit`, a `submit` field, and an input block with `block_id` `email_address` whose element has `action_id` `input_a`.
- A `trigger_id` expires 3 seconds after it is sent, and a `view_submission` response that changes the view must also arrive within 3 seconds.
- An empty HTTP 200 response closes the submitted view.

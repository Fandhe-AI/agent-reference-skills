---
source: https://docs.slack.dev/tools/bolt-js/concepts/acknowledge
---

# Acknowledging requests

Actions, commands and options requests require `ack()` so Slack knows they arrived and can update its UI.

## Signature / Usage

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

## Notes

- You have 3 seconds: call `ack()` first, then send messages or query databases.
- What you pass depends on the request. A modal submission takes nothing when valid, or the validation errors.

## Related

- [View submissions](./view-submissions.md)

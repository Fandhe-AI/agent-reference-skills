---
source:
  - https://docs.slack.dev/messaging/message-metadata
  - https://docs.slack.dev/tools/bolt-js/concepts/actions
  - https://docs.slack.dev/interactivity/handling-user-interaction
---

# Approval request message

Post an approve / deny message with Block Kit, handle the click and replace the message through `response_url`.

The message payload ([message metadata](../references/messaging/message-metadata.md)):

```json
{
  "channel": "C0123456789",
  "text": "Approve deployment to production?",
  "blocks": [
    {
      "type": "section",
      "text": {
        "type": "mrkdwn",
        "text": "*Deploy to production*\nBranch: `main` | Commit: `a1b2c3d`"
      }
    },
    {
      "type": "actions",
      "elements": [
        {
          "type": "button",
          "text": { "type": "plain_text", "text": "Approve" },
          "style": "primary",
          "action_id": "approve_deploy",
          "value": "deploy-7842"
        },
        {
          "type": "button",
          "text": { "type": "plain_text", "text": "Deny" },
          "style": "danger",
          "action_id": "deny_deploy",
          "value": "deploy-7842"
        }
      ]
    }
  ],
  "metadata": {
    "event_type": "approval",
    "event_payload": {
      "approval_type": "action",
      "title": "Approve deployment to production",
      "source": {
        "ref_id": "deploy-7842"
      },
      "urgency": "high"
    }
  }
}
```

Listening for a button ([Bolt actions](https://docs.slack.dev/tools/bolt-js/concepts/actions)):

Adapted (not in the official docs): the listener matches `approve_deploy` and checks the clicking user against an allow list.

```javascript
const APPROVERS = new Set(['U0123456789']);

app.action('approve_deploy', async ({ ack, body, respond }) => {
  await ack();
  if (!APPROVERS.has(body.user.id)) {
    await respond({ response_type: 'ephemeral', replace_original: false, text: 'You are not allowed to approve this.' });
    return;
  }
  // Update the message to reflect the action
});
```

Replying through `response_url` with `respond()` ([Bolt actions](https://docs.slack.dev/tools/bolt-js/concepts/actions)):

```javascript
// Listens to actions triggered with action_id of “user_select”
app.action('user_select', async ({ action, ack, respond }) => {
  await ack();
  if (action.type === 'users_select') {
    await respond(`You selected <@${action.selected_user}>`);
  }
});
```

Replacing the source message with `replace_original`: the body is POSTed to the `response_url` of the interaction payload ([handling user interaction](../references/surfaces-interactivity/user-interaction.md)).

Adapted (not in the official docs): the webhook path is replaced by a placeholder.

```http
POST https://hooks.slack.com/services/your-webhook-path
Content-type: application/json
{
    "replace_original": "true",
    "text": "Thanks for your request, we'll process it and get back to you."
}
```

> **Warning**: A click can come from anyone who sees the message. Before acting on an approval, check the clicking user (`body.user.id`) against the people allowed to approve.

## Notes

- Corrected from the official docs: the source listener uses `approve_button`, which does not match this message, and has no permission check. Apply the same check to `deny_deploy`.
- `respond()` also takes a JSON object with options such as `replace_original`.
- A `response_url` can be used up to 5 times within 30 minutes. Non-ephemeral messages can also be updated with [`chat.update`](https://docs.slack.dev/reference/methods/chat.update).
- With approval metadata and a single `actions` block, Slack also shows the buttons in the Activity feed.

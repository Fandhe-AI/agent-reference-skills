---
source:
  - https://docs.slack.dev/messaging/creating-interactive-messages
  - https://docs.slack.dev/messaging/formatting-message-text
---

# Interactive messages and blocks

Add Block Kit interactive elements to a message, then handle the interaction payload Slack posts back.

## Signature / Usage

Buttons in an `actions` block:

```json
{
  "channel": "C123ABC456",
  "text": "New Paid Time Off request from Fred Enriquez",
  "blocks": [
    {
      "type": "actions",
      "elements": [
        {
          "type": "button",
          "text": {
            "type": "plain_text",
            "emoji": true,
            "text": "Approve"
          },
          "style": "primary",
          "value": "click_me_123"
        }
      ]
    }
  ]
}
```

Flow:

1. Compose blocks with interactive elements (an `actions` block, or a `section` `accessory`).
2. Publish like any other message.
3. Receive an HTTP POST at the app's Request URL; parse the `payload` parameter as JSON and keep `channel.id` and `response_url`.
4. Send the required [acknowledgment](https://docs.slack.dev/interactivity/handling-user-interaction) in the same request, then optionally reply with a message, modal or asynchronous response.

## Notes

- Publishing with blocks needs no OAuth scopes beyond the sending method's own.
- Blocks can be sent through incoming webhooks, `chat.postMessage`, `chat.postEphemeral`, slash command and message action responses, and app unfurls.
- Desktop notifications take text from `blocks` first and fall back to the top-level `text` when none can be extracted; mobile uses only `message.text` ([changelog](https://docs.slack.dev/changelog/2026/07/13/notification-changes)).
- Every block has a `type`; stack blocks in an array in display order under `blocks`.

## Related

- [Sending messages](./sending-messages.md)
- [Modifying messages](./modifying-messages.md)
- [Formatting message text](./formatting-message-text.md)

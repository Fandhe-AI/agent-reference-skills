---
source: https://docs.slack.dev/messaging
---

# Messaging overview

Messages live in conversations and every publishing API shares one JSON message payload.

## Signature / Usage

Minimal payload for [`chat.postMessage`](https://docs.slack.dev/reference/methods/chat.postmessage); Web API calls also need `channel`.

```json
{
  "channel": "YOUR_CHANNEL_ID",
  "text": "Hello, world"
}
```

Snippet taken from https://docs.slack.dev/messaging/sending-and-scheduling-messages

## Options / Props

Payload fields:

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `text` | String | Conditional | Body text when `blocks` is absent; with `blocks`, an optional but recommended notification fallback |
| `blocks` | Array | No | [Layout blocks](https://docs.slack.dev/reference/block-kit/blocks) |
| `attachments` | Array | No | [Legacy attachments](https://docs.slack.dev/legacy/legacy-messaging/legacy-secondary-message-attachments); prefer `blocks` |
| `thread_ts` | String | No | ID of an unthreaded message to reply to |
| `mrkdwn` | Boolean | No | Whether `text` is rendered as `mrkdwn`; default `true` |

Ways to publish:

| Method | Use |
| --- | --- |
| [`chat.postMessage`](https://docs.slack.dev/reference/methods/chat.postmessage) | Web API post to a conversation |
| [`chat.postEphemeral`](https://docs.slack.dev/reference/methods/chat.postephemeral) | Message visible to one user |
| [Incoming webhooks](./incoming-webhooks.md) | HTTP POST to a URL bound to one conversation |
| [`response_url`](https://docs.slack.dev/interactivity/handling-user-interaction) | Reply to a message interaction |
| [Legacy RTM API](https://docs.slack.dev/legacy/legacy-rtm-api) | No layout blocks or attachments; not recommended |
| [Built-in Slack functions](https://docs.slack.dev/tools/deno-slack-sdk/reference/slack-functions) | Slack-hosted Deno SDK apps |

Apps can also broadcast in the Messages tab without listening for user replies.

Thread terms:

| Term | Meaning |
| --- | --- |
| Unthreaded message | Has no replies yet |
| Parent message | Has replies |
| Threaded reply | Child of a parent |
| Thread | Parent plus replies |
| Threaded message | Any message inside a thread |

## Notes

- Conversations cover public channels, private channels, direct messages and group direct messages. Apps can also open a DM between a user and the app itself.
- Ephemeral messages reach only one user and vanish on reload, logout or device switch. They cannot be recovered or fetched by API, and do not appear in interaction payloads.
- Send ephemeral messages only in response to a user action; use a DM otherwise.
- Updating or deleting an ephemeral message works only through an interaction with it (`response_url`).

## Related

- [Sending messages](./sending-messages.md)
- [Formatting message text](./formatting-message-text.md)
- [Retrieving messages](./retrieving-messages.md)
- [Modifying messages](./modifying-messages.md)

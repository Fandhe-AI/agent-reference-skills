---
source: https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks
---

# Incoming webhooks

A secret URL, bound to one channel, that accepts a JSON message payload by HTTP POST.

## Signature / Usage

Adapted (not in the official docs): the sample webhook URL is replaced with a placeholder.

```http
POST https://hooks.slack.com/services/YOUR/WEBHOOK/URL
Content-type: application/json
{
    "text": "Hello, world."
}
```

Set up: enable **Incoming Webhooks** in app settings, choose **Add New Webhook to Workspace**, pick a channel and authorize. When distributing, request the `incoming-webhook` scope in OAuth; the token response carries the URL:

```json
    "incoming_webhook": {
        "channel": "#channel-it-will-post-to",
        "channel_id": "C05002EAE",
        "configuration_url": "https://workspacename.slack.com/services/BXXXXX",
        "url": "https://hooks.slack.com/TXXXXX/BXXXXX/XXXXXXXXXX"
    }
```

## Options / Props

| `incoming_webhook` field | Type | Description |
| --- | --- | --- |
| `channel` | String | Name of the chosen channel |
| `channel_id` | String | Its ID |
| `configuration_url` | String | App configuration page in the workspace |
| `url` | String | The webhook URL |

Error codes:

| Error | Meaning |
| --- | --- |
| `action_prohibited` | Admin restriction; do not retry |
| `channel_is_archived` | Channel no longer accepts messages |
| `invalid_payload` | Malformed JSON or unescaped text; fix before retrying |
| `invalid_token` | Token expired, invalid or missing |
| `no_active_hooks` | Webhook disabled |
| `no_service` | Webhook disabled, removed or invalid |
| `no_service_id` | `service_id` invalid or missing |
| `no_team` | Workspace missing or invalid |
| `no_text` | `text` missing |
| `posting_to_general_channel_denied` | `#general` is restricted and the webhook creator lacks permission |
| `team_disabled` | Workspace inactive |
| `too_many_attachments` | Over 100 attachments |
| `user_not_found`, `channel_not_found` | Unknown target; do not retry unchanged |

## Notes

- Success is HTTP 200 with plain `ok`; failures use status codes such as 400, 403 and 404 ([changelog](https://docs.slack.dev/changelog/2016-05-17-changes-to-errors-for-incoming-webhooks)).
- The URL is a secret; keep it out of public repositories. Slack actively revokes leaked secrets.
- The default channel, username and icon cannot be overridden.
- Posted messages cannot be deleted through the webhook; use `chat.postMessage` for flows needing that.
- To reply in a thread send `thread_ts`. The response has no `ts`, so obtain it via Events API, [`assistant.search.context`](https://docs.slack.dev/reference/methods/assistant.search.context) or `conversations.history`.
- Formatting, blocks and interactive components work as with other messaging APIs.
- Adding the webhook to a private channel requires being a member of it.
- GovSlack apps use the `slack-gov.com` domain for API calls.
- Source inconsistency: the OAuth response sample URL lacks the `/services/` segment used in the other examples.

## Related

- [Messaging overview](./messaging-overview.md)
- [Unfurling links](./unfurling-links.md)

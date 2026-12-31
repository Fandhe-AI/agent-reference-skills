---
source:
  - https://docs.slack.dev/apis/events-api
  - https://docs.slack.dev/apis/events-api/comparing-http-socket-mode
---

# Events API

Slack sends JSON event payloads to your app, over an HTTP request URL or over Socket Mode, for the event types you subscribe to.

## Signature / Usage

Event callback (the outer envelope around the inner `event`):

```json
{
    "token": "your-verification-token",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "reaction_added",
        "user": "U123ABC456",
        "item": {
            "type": "message",
            "channel": "C123ABC456",
            "ts": "1464196127.000002",
            "channel_type": "channel"
        },
        "reaction": "slightly_smiling_face",
        "item_user": "U222222222",
        "event_ts": "1465244570.336841"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "enterprise_id": "E123ABC456",
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_context": "EC123ABC456",
    "event_time": 1234567890
}
```

Bolt for JavaScript listener (excerpt: the LLM call and the follow-up reply carrying its answer are left out):

```js
app.event('reaction_added', async ({ event, say, client, logger }) => {
  try {
    if (event.reaction === 'robot_face') {
      const channelId = event.item.channel;
      const threadTs = event.item.ts;

      const message = await client.conversations.history({
          channel: channelId,
          latest: threadTs,
          inclusive: true,
          limit: 1,
      });

      const messageText = message.messages[0].text;

      const initialMessage = await say({
          text: `Hello, I'm a Code Assistant app working on your behalf! I'm asking AI your question: ${messageText}`,
          channel: channelId,
          thread_ts: threadTs,
      });
    }
  } catch (error) {
    logger.error('Error handling reaction event:', error);
  }
});
```

## Options / Props

| Outer field | Type | Description |
| --- | --- | --- |
| `type` | String | Usually `event_callback`; `url_verification` during setup |
| `token` | String | Deprecated verification token; use signing secrets |
| `team_id` | String | Workspace where the event occurred |
| `api_app_id` | String | App the event was dispatched to; use it to identify your app |
| `event` | Object | Inner event |
| `event_context` | String | Input for `apps.event.authorizations.list` (all installations that can see the event) |
| `event_id` | String | Unique across all workspaces |
| `event_time` | Integer | Dispatch time, epoch seconds |
| `authorizations` | Object | One installation that can see the event (`enterprise_id`, `team_id`, `user_id`; not all need be set) |
| `is_ext_shared_channel` | Boolean | Event happened in an externally shared channel |
| `context_enterprise_id` | String | Enterprise org through which the app receives the event |

| Inner field | Type | Description |
| --- | --- | --- |
| `type` | String | Event name, always present |
| `event_ts` | String | Event timestamp, always present |
| `user` | String | Acting user, only on some events |
| `ts` | String | Time of the thing described; may precede `event_ts` |
| `item` | String | Data about the underlying object, often abbreviated |

| Delivery | HTTP request URL | Socket Mode (WebSocket) |
| --- | --- | --- |
| Pattern | Request-response, stateless, short-lived | Bidirectional, stateful, long-lived |
| Scaling | Scales horizontally | Harder; 10 concurrent connections per app at most |
| Network | Needs a public endpoint | Works behind a firewall |
| Recommended for | Production; required for Slack Marketplace listing | Development and local use, or when HTTP cannot be exposed |

## Notes

- The Bolt listener above needs the bot scopes `reactions:read` for `reaction_added`, `chat:write`, and the history scope of the channel type (for example `channels:history`) for `conversations.history`.
- Events are tied to granted OAuth scopes (for example `files:read` allows `file_created` and `file_deleted`). Some event types cannot be subscribed as a bot.
- Bot events: an app with granular permissions needs the bot scope that each event page lists, for example `app_mentions:read` for `app_mention`. The guide's statement that nothing beyond `bot` is needed describes the legacy `bot` scope of classic apps.
- Only events visible to the authorizing users or bot are sent. When several installers in one workspace can see an event, it arrives once.
- One request carries one event. Expect new or conditional fields in event and object structures.
- Configure delivery first, then choose Workspace Events or Bot Events under **Event Subscriptions** in [app settings](https://api.slack.com/apps). Subscription changes apply immediately.
- Adding an event that needs a new scope requires existing users to go through OAuth again. Uninstalling or revoking tokens stops events for that user at once.
- App lifecycle events (uninstall, token revocation, org migration) need no special scope.
- An app that relies only on the Events API must toggle bot presence in app settings (**App Home**); see [presence](./user-presence-and-status.md).
- Socket Mode apps can be distributed, but the Slack Marketplace requires HTTP.
- In the source, `item` is typed as String although the example is an object, and `authorizations` is typed as Object although it is an array.

## Related

- [HTTP request URLs](./http-request-urls.md)
- [Socket Mode](./socket-mode.md)
- [Event types](https://docs.slack.dev/reference/events)
- [Verifying requests from Slack](https://docs.slack.dev/authentication/verifying-requests-from-slack)

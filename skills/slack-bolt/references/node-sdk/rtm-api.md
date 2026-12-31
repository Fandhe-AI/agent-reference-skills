---
source: https://docs.slack.dev/tools/node-slack-sdk/rtm-api
---

# @slack/rtm-api: RTMClient

Legacy client for the Real Time Messaging API; development has stopped (last release `7.0.4`).

## Signature / Usage

Adapted (not in the official docs): the listener logs the event type and channel ID instead of the whole event.

```javascript
const { RTMClient } = require('@slack/rtm-api');
const token = process.env.SLACK_BOT_TOKEN;
const rtm = new RTMClient(token);

// Attach listeners to events by type. See: /reference/events/message
rtm.on('message', (event) => {
  console.log(event.type, event.channel);
});

(async () => {
  await rtm.start();
})();
```

Sending (excerpt: `rtm` is the client above; `event` comes from a `member_joined_channel` listener):

```javascript
    const reply = await rtm.sendMessage(`Welcome to the channel, <@${event.user}>`, event.channel)
```

Batched presence (excerpt: `rtm` is the client above):

```javascript
const trackedUserIds = [];
async function addPresenceSubscriptions(userIds) {
  await rtm.subscribePresence(trackedUserIds.concat(userIds));
  trackedUserIds.push(...userIds);
}
```

```javascript
  await rtm.start({ batch_presence_aware: true });
```

## Options / Props

| Option | Default | Description |
| --- | --- | --- |
| `autoReconnect` | on | `false` disables reconnection |
| `useRtmConnect` | `true` | `false` calls `rtm.start`, which since 2022-09-27 returns only the `rtm.connect` response |
| `agent` | — | HTTP agent, e.g. `HttpsProxyAgent` |
| `tls` | — | `ca`, `key`, `cert`, `pfx`, `passphrase` |
| `slackApiUrl` | `https://slack.com/api/` | URL prefix override |
| `webClient` | — | Custom `WebClient`; overrides the other options |
| `logLevel`, `logger` | `INFO` | Same levels as `WebClient` |

| Member | Description |
| --- | --- |
| `start(options)` | Connect; options go to `rtm.connect`; resolves with `self`, `team` |
| `sendMessage(text, conversationId)` | Text, mentions and links only; resolves with `ts` |
| `sendTyping(conversationId)` | Typing indicator; follow it with a message |
| `subscribePresence(userIds)` | Replaces the list, so pass all tracked IDs each time |
| `connected`, `activeUserId`, `activeTeamId` | Connection state and identity |
| `on('message::subtype')` | Filter messages by subtype |

| Event | Description |
| --- | --- |
| `connecting`, `authenticated`, `connected`, `ready` | Connection progress; `ready` allows sending |
| `disconnecting`, `reconnecting`, `disconnected` | `disconnected` passes `error`, `undefined` if the client initiated it |
| `error`, `slack_event`, `unable_to_rtm_start` | Failures and raw incoming events |

| `ErrorCode` | Meaning |
| --- | --- |
| `SendMessagePlatformError` | Slack error; body in `data` |
| `NoReplyReceivedError` | No acknowledgement; consider resending |
| `SendWhileDisconnectedError` | Not connected |
| `SendWhileNotReadyError` | Authenticated but not ready |
| `WebsocketError` | Transport error |

## Notes

- Classic apps are legacy: Slack [paused their discontinuation](https://docs.slack.dev/changelog/2025/12/08/classic-apps-deprecation-paused) in December 2025 but recommends migrating.
- Not available to granular-permission apps, and new legacy apps cannot be created. Do not change the scopes of an existing RTM app: it becomes granular and stops working with RTM.
- Use [Bolt for JavaScript](../bolt-js/getting-started.md) instead (`@slack/bolt`).
- Rich messages (blocks, attachments) need [`WebClient`](./web-api.md) `chat.postMessage`.
- Source issue: the first presence sample uses `await` in a non-`async` function; the batched one is correct. Its batched handler also reads `event.user` inside the `event.users` loop.
- Corrected from the official docs: the source says `rtm.start` emits a workspace snapshot; the [2021-10 changelog](https://docs.slack.dev/changelog/2021-10-rtm-start-to-stop) replaced that response with the `rtm.connect` one.
- Corrected from the official docs: the source sample logs the whole message event, including user content.

## Related

- [WebClient](./web-api.md)
- [Legacy RTM API](https://docs.slack.dev/legacy/legacy-rtm-api)

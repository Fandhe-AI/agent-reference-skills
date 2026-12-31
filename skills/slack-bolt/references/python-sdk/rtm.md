---
source: https://docs.slack.dev/tools/python-slack-sdk/rtm
---

# RTM API client (legacy)

`slack_sdk.rtm_v2.RTMClient` receives events and sends messages over the legacy Real Time Messaging WebSocket API.

## Signature / Usage

Adapted (not in the official docs): the condition tolerates events without `text` or `user`.

```python
import os
from slack_sdk.rtm_v2 import RTMClient

rtm = RTMClient(token=os.environ["SLACK_BOT_TOKEN"])

@rtm.on("message")
def handle(client: RTMClient, event: dict):
    if 'Hello' in event.get('text', '') and 'user' in event:
        channel_id = event['channel']
        thread_ts = event['ts']
        user = event['user'] # This is not username but user ID (the format is either U*** or W***)

        client.web_client.chat_postMessage(
            channel=channel_id,
            text=f"Hi <@{user}>!",
            thread_ts=thread_ts
        )

rtm.start()
```

## Options / Props

| Client | Registration | Connect method |
| --- | --- | --- |
| `slack_sdk.rtm_v2.RTMClient` | `@rtm.on("message")` | Uses the `rtm.connect` API method; the `rtm.start` API method is unsupported (unrelated to `RTMClient.start()`) |
| `slack_sdk.rtm.RTMClient` (v1, not recommended) | `@RTMClient.run_on(event="message")` | `rtm.connect` by default |

## Notes

- Requires an existing classic app with the plain `bot` scope; do not upgrade it to the newer permission model. New classic apps cannot be created, and Slack [paused their discontinuation](https://docs.slack.dev/changelog/2025/12/08/classic-apps-deprecation-paused) in December 2025 but recommends migrating.
- Prefer the [Events API](https://docs.slack.dev/apis/events-api): it pushes events, includes some the RTM API lacks (such as `app_home_opened`), and covers most RTM event types.
- The v1 client has known issues that v2 fixes; do not use it for new development.
- Event list: [Legacy RTM API](https://docs.slack.dev/legacy/legacy-rtm-api).
- Module reference: [https://docs.slack.dev/tools/python-slack-sdk/reference/rtm_v2](https://docs.slack.dev/tools/python-slack-sdk/reference/rtm_v2).
- Corrected from the official docs: some `message` events (edits, bot posts) lack a top-level `text` or `user`, so direct key access raises `KeyError`.

## Related

- [Socket Mode](./socket-mode.md)
- [Legacy slackclient](./legacy.md)

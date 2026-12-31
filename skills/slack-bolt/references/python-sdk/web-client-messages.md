---
source: https://docs.slack.dev/tools/python-slack-sdk/web
---

# Web client: messages and reactions

`WebClient` posts, edits, deletes and reacts to messages; API failures raise `SlackApiError`.

## Signature / Usage

```python
import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

slack_token = os.environ["SLACK_BOT_TOKEN"]
client = WebClient(token=slack_token)

try:
    response = client.chat_postMessage(
        channel="C0XXXXXX",
        text="Hello from your app! :tada:"
    )
except SlackApiError as e:
    # You will get a SlackApiError if "ok" is False
    assert e.response["error"]    # str like 'invalid_auth', 'channel_not_found'
```

### Ephemeral, thread reply, update, delete

```python
response = client.chat_postEphemeral(
    channel="C0XXXXXX",
    text="Hello silently from your app! :tada:",
    user="U0XXXXXXX"
)
response = client.chat_postMessage(
    channel="C0XXXXXX",
    thread_ts="1476746830.000003",
    text="Hello from your app! :tada:",
    reply_broadcast=True
)
response = client.chat_update(
    channel="C0XXXXXX",
    ts="1476746830.000003",
    text="updates from your app! :tada:"
)
response = client.chat_delete(
    channel="C0XXXXXX",
    ts="1476745373.000002"
)
```

### Block Kit

```python
client.chat_postMessage(
    channel="C0XXXXXX",
    blocks=[
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "Danny Torrence left the following review for your property:"
            }
        }
    ]
)
```

### Reactions

```python
response = client.reactions_add(
    channel="C0XXXXXXX",
    name="thumbsup",
    timestamp="1234567890.123456"
)
response = client.reactions_remove(
    channel="C0XXXXXXX",
    name="thumbsup",
    timestamp="1234567890.123456"
)
```

## Options / Props

| Parameter | Used by | Description |
| --- | --- | --- |
| `channel` | posting | Channel ID, or user ID to send a DM |
| `user` | `chat_postEphemeral` | Only this user sees the message |
| `thread_ts` | `chat_postMessage` | `ts` of the parent message to reply under |
| `reply_broadcast` | threaded replies | Default `False`; `True` also announces the reply in the channel |
| `blocks` | `chat_postMessage` | List of dicts or `slack_sdk.models.blocks.Block` objects |
| `ts` | `chat_update`, `chat_delete` | Timestamp of the target message |
| `name`, `timestamp` | reactions | Emoji name and target message |

## Notes

- The bot user must be a member of the channel, otherwise `not_in_channel` or `channel_not_found`. With the `chat:write.public` scope it can post to public channels without joining.
- A broadcast reply shows in the channel as a reference to the reply, without its attachments or buttons.
- Reactions target a message given by `channel` plus `timestamp`.
- Corrected from the official docs: the source also offers `file` and `file_comment` targets, which [`reactions.add`](https://docs.slack.dev/reference/methods/reactions.add) marks deprecated and retired.
- Methods: [`chat.postMessage`](https://docs.slack.dev/reference/methods/chat.postMessage), [`chat.update`](https://docs.slack.dev/reference/methods/chat.update), [`reactions.add`](https://docs.slack.dev/reference/methods/reactions.add).
- Class reference: [https://docs.slack.dev/tools/python-slack-sdk/reference/web](https://docs.slack.dev/tools/python-slack-sdk/reference/web).

## Related

- [Streaming messages](./web-client-streaming.md)
- [Async client and rate limits](./web-client-async-and-rate-limits.md)
- [Files](./web-client-files.md)

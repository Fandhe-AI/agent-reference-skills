---
source: https://docs.slack.dev/tools/python-slack-sdk/web
---

# Web client: conversations

The `conversations_*` methods cover public and private channels, DMs, group DMs and shared channels.

## Signature / Usage

```python
import os
from slack_sdk import WebClient

client = WebClient(token=os.environ["SLACK_BOT_TOKEN"])
response = client.conversations_open(users=["W123456789", "U987654321"])
response = client.conversations_info(
    channel="C031415926",
    include_num_members=1
)
response = client.conversations_members(channel="C16180339")
user_ids = response["members"]
response = client.conversations_join(channel="C0XXXXXXY")
response = client.conversations_leave(channel="C27182818")
```

### Create and archive

```python
from time import time

channel_name = f"my-private-channel-{round(time())}"
response = client.conversations_create(
    name=channel_name,
    is_private=True
)
channel_id = response["channel"]["id"]
response = client.conversations_archive(channel=channel_id)
```

### List all pages

```python
conversations = []
for page in client.conversations_list(limit=200):
    conversations.extend(page["channels"])
```

## Options / Props

| Parameter | Method | Description |
| --- | --- | --- |
| `users` | `conversations_open` | 1-8 user IDs; one opens a DM, more a group DM; the same set returns the existing conversation |
| `name` | `conversations_create` | Required; lowercase letters, numbers, hyphens, underscores; 80 characters or less |
| `is_private` | `conversations_create` | `True` creates a private channel |
| `include_locale` | `conversations_info` | Adds locale data |
| `include_num_members` | `conversations_info` | Adds the member count |
| `types` | `conversations_list` | Comma-separated string; only public channels by default |
| `exclude_archived` | `conversations_list` | `True` drops archived channels (included by default) |

## Notes

- Iterating a list response with `for` fetches further pages until `next_cursor` is empty.
- Corrected from the official docs: joining a channel you are already in succeeds with `"warning": "already_in_channel"`, also listed in `response_metadata.warnings`; there is no `already_in_channel` attribute ([`conversations.join`](https://docs.slack.dev/reference/methods/conversations.join)).
- The source guide says bot users must be invited and cannot join by themselves, but the [`conversations.join`](https://docs.slack.dev/reference/methods/conversations.join) method page lists a bot token scope, `channels:join`; go by the method page.
- Corrected from the official docs: the accepted `types` values are `public_channel`, `private_channel`, `mpim` and `im`, not `mpdm` and `dm` ([`conversations.list`](https://docs.slack.dev/reference/methods/conversations.list)).
- Corrected from the official docs: channel names must be lowercase and may be exactly 80 characters ([`conversations.create`](https://docs.slack.dev/reference/methods/conversations.create)).
- Guide: [Using the Conversations API](https://docs.slack.dev/apis/web-api/using-the-conversations-api).
- Class reference: [https://docs.slack.dev/tools/python-slack-sdk/reference/web](https://docs.slack.dev/tools/python-slack-sdk/reference/web).

## Related

- [Messages and reactions](./web-client-messages.md)

---
source: https://docs.slack.dev/tools/python-slack-sdk/v3-migration
---

# Migrating from slackclient

Move from `slackclient` 2.x (or 1.x) to `slack_sdk` 3.x.

## Signature / Usage

Adapted (not in the official docs): added `import os`.

```python
import os

# Before:
# from slackclient import SlackClient
#
# client = SlackClient(os.environ["SLACK_API_TOKEN"])
# client.api_call('chat.postMessage',
#     timeout=30,
#     channel='C0123456',
#     text="Hi!")

# After:

import slack

client = slack.WebClient(os.environ["SLACK_API_TOKEN"], timeout=30)
client.api_call('chat.postMessage', json={
    'channel': 'C0123456',
    'text': 'Hi!'})

client.chat_postMessage(
    channel='C0123456',
    text='Hi!')
```

This sample targets v2.x. In v3, import from `slack_sdk` instead of `slack`.

## Options / Props

| v2.x to v3.x change | Action |
| --- | --- |
| PyPI name `slackclient` became `slack_sdk` (`slack-sdk` also works) | Update `requirements.txt` |
| Import `slack_sdk.*` | Replace `slack` imports; `slack.*` still works with a `UserWarning` |
| No required dependencies | List `aiohttp` yourself for `AsyncWebClient`, `AsyncWebhookClient`, `LegacyWebClient` |
| `WebClient` lost `run_async` and `aiohttp` options | Use `AsyncWebClient`, or `LegacyWebClient` for v2 behavior |

| v1.x to v2.x change | Detail |
| --- | --- |
| Import | `from slack import WebClient` |
| RTM | `RTMClient` callbacks via `RTMClient.run_on(event=...)`; the client no longer stores team data (read it from the `open` event) |
| Errors | Failed calls raise instead of returning the payload; wrap in `try` / `except` |
| `api_call()` | `timeout` moved to the client; `kwargs` removed, so choose `data`, `params`, `files`, etc. |
| Removed attributes | `refresh_token`, `token_update_callback`, `client_id`, `client_secret` |

## Notes

- The v3 `WebClient` is synchronous only and never uses `aiohttp`.
- Manual import rewriting is advised for `slack.web.classes.*`.
- v2.x needs Python 3.7+. To stay on v1, pin `slackclient` to `1.3.1`; v1 receives no bug or security fixes.
- `slackclient` is in maintenance mode.

## Related

- [Legacy slackclient](./legacy.md)
- [Installation](./installation.md)

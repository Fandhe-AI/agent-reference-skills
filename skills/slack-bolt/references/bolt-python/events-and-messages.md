---
source:
  - https://docs.slack.dev/tools/bolt-python/concepts/event-listening
  - https://docs.slack.dev/tools/bolt-python/concepts/message-listening
  - https://docs.slack.dev/tools/bolt-python/concepts/message-sending
  - https://docs.slack.dev/tools/bolt-python/concepts/web-api
---

# Events, messages and the Web API

`app.event()` and `app.message()` receive events; `say()`, `say_stream` and `client` send output.

## Signature / Usage

Adapted (not in the official docs): the user ID is read from the `id` field of the `user` object.

```python
@app.event("team_join")
def ask_for_introduction(event, say):
    welcome_channel_id = "C12345"
    user_id = event["user"]["id"]
    text = f"Welcome to the team, <@{user_id}>! 🎉 You can introduce yourself in this channel."
    say(text=text, channel=welcome_channel_id)
```

Filter by subtype with a dict:

Adapted (not in the official docs): `user` and `text` are read from `event["message"]`.

```python
@app.event({
    "type": "message",
    "subtype": "message_changed"
})
def log_message_change(logger, event):
    message = event["message"]
    user, text = message.get("user"), message.get("text")
    logger.info(f"The user {user} changed the message to {text}")
```

Match message text with a regular expression; captures land in `context['matches']`:

```python
import re

@app.message(re.compile("(hi|hello|hey)"))
def say_hello_regex(say, context):
    greeting = context['matches'][0]
    say(f"{greeting}, how are you?")
```

Call any Web API method through `client` (also `app.client`):

Adapted (not in the official docs): `post_at` is computed one hour ahead instead of using a fixed past timestamp.

```python
import time

@app.message("wake me up")
def say_hello(client, message):
    when_september_ends = int(time.time()) + 3600
    channel_id = message["channel"]
    client.chat_scheduleMessage(
        channel=channel_id,
        post_at=when_september_ends,
        text="Summer has come and passed"
    )
```

Streaming reply:

```py
from slack_bolt import App, SayStream
from slack_sdk import WebClient

@app.event("app_mention")
def handle_app_mention(client: WebClient, say_stream: SayStream):
  stream = say_stream()
  stream.append(markdown_text="Someone rang the bat signal!")
  stream.stop()
```

## Options / Props

| Listener / utility | Behaviour |
| --- | --- |
| `event(eventType)` | Any Events API event you subscribed to in app settings |
| `message(pattern)` | `str` or `re.Pattern`; only `message` events that match |
| `say()` | Posts to the conversation tied to the trigger; takes a string or a JSON payload |
| `say_stream` | Listener argument for `app.event` and `app.message`; wraps `WebClient.chat_stream` |
| `client` | `WebClient`; methods return `SlackResponse`; app needs the matching scopes |

| `say_stream` value | Filled from |
| --- | --- |
| `channel_id` | Event payload |
| `thread_ts` | Event payload, else `ts` |
| `recipient_team_id` | Event `team_id` (`enterprise_id` for org installs) |
| `recipient_user_id` | Event `user_id` |

## Notes

- Corrected from the official docs: `team_join` delivers `user` as an object ([team_join](https://docs.slack.dev/reference/events/team_join)), so a mention needs its `id`.
- Corrected from the official docs: `message_changed` nests `user` and `text` under `message` ([message_changed](https://docs.slack.dev/reference/events/message/message_changed)).
- Corrected from the official docs: the scheduling example uses a 2020 timestamp, which [chat.scheduleMessage](https://docs.slack.dev/reference/methods/chat.scheduleMessage) rejects with `time_in_past`.
- The guide names the `event()` argument `eventType`; the `App.event()` signature calls it `event`.
- `say_stream` is `None` when `channel_id` or `thread_ts` is unavailable.
- Feedback buttons can be attached at the end with `stream.stop(blocks=...)`; clicks arrive as block actions.
- Use `client.chat_postMessage` to post outside a listener or to handle specific errors.
- `context` holds the token Bolt was initialized with.
- `SLACK_API_URL` sets the `base_url` of the Bolt-created client (trailing slash added). A `client` you pass to `App` / `AsyncApp` keeps its own.
- An explicit subtype of `None` matches events that have no subtype.
- The docs call `message()` equivalent to `event("message")`; the `App.message()` source code additionally restricts subtypes (see [App class](./app-class.md)).

## Related

- [Actions, commands, shortcuts and options](./interactivity.md)
- [Listener arguments](./listener-arguments.md)
- [Agent features](./agents.md)

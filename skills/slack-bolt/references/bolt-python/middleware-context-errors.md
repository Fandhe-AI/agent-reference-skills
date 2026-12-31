---
source:
  - https://docs.slack.dev/tools/bolt-python/concepts/global-middleware
  - https://docs.slack.dev/tools/bolt-python/concepts/listener-middleware
  - https://docs.slack.dev/tools/bolt-python/concepts/context
  - https://docs.slack.dev/tools/bolt-python/concepts/errors
  - https://docs.slack.dev/tools/bolt-python/concepts/logging
  - https://docs.slack.dev/tools/bolt-python/reference/error
---

# Middleware, context, errors and logging

Middleware runs before listeners, shares data through `context`, and errors go to one global handler.

## Signature / Usage

Global middleware:

Adapted (not in the official docs): a failed lookup returns a 200 response instead of going on to `next()`.

```python
from slack_bolt.response import BoltResponse

@app.use
def auth_acme(client, context, logger, payload, next):
    slack_user_id = payload["user"]
    help_channel_id = "C12345"

    try:
        user = acme.lookup_by_id(slack_user_id)
        context["user"] = user
    except Exception:
        client.chat_postEphemeral(
            channel=payload["channel"],
            user=slack_user_id,
            text=f"Sorry <@{slack_user_id}>, you aren't registered in Acme or there was an error with authentication. Please post in <#{help_channel_id}> for assistance"
        )
        return BoltResponse(status=200, body="")

    next()
```

Listener middleware, or a matcher returning `bool`:

Adapted (not in the official docs): the log line reads both fields with `.get()`.

```python
def no_bot_messages(message, next):
    if "bot_id" not in message:
        next()

@app.event(event="message", middleware=[no_bot_messages])
def log_message(logger, event):
    logger.info(f"(MSG) User: {event.get('user')}\nMessage: {event.get('text')}")

def no_bot_messages(message) -> bool:
    return "bot_id" not in message

@app.event(
    event="message",
    matchers=[no_bot_messages]
)
def log_message(logger, event):
    logger.info(f"(MSG) User: {event.get('user')}\nMessage: {event.get('text')}")
```

Global error handler:

Adapted (not in the official docs): only the request type is logged, not the whole body.

```python
@app.error
def custom_error_handler(error, body, logger):
    logger.exception(f"Error: {error}")
    logger.info(f"Request type: {body.get('type')}")
```

Debug logging with the standard library:

```python
import logging

logging.basicConfig(level=logging.DEBUG)
```

## Options / Props

| Kind | Registered with | Runs | Continue by |
| --- | --- | --- | --- |
| Global middleware | `app.use()` / `app.middleware` | Every request, ahead of listener middleware | `next()` |
| Listener middleware | `middleware=[...]` | Only that listener | `next()` |
| Listener matcher | `matchers=[...]` | Only that listener | returning `True` |

| Error type | Raised for |
| --- | --- |
| `BoltError` | Errors from the app / framework; base class |
| `BoltUnhandledRequestError` | No handler, when `raise_error_for_unhandled_request=True`; carries `request`, `body`, `current_response`, `last_global_middleware_name` |
| `SlackApiError` | Failed Slack API calls |

## Notes

- `context` is a plain dictionary, pre-filled with values such as `user_id`, `team_id`, `channel_id` and `enterprise_id`; add your own keys.
- Middleware receives the same arguments as listeners plus `next` (`next_` avoids shadowing the built-in).
- Without `app.error`, unhandled exceptions are logged to the console.
- Levels from least to most severe: `debug`, `info`, `warning`, `error`, `critical`. A `logger` argument is injected into listeners.
- `acme` in the global middleware example stands for your own user system.
- That example reads `payload["user"]` and `payload["channel"]` as ID strings, as message events carry them; other request types are shaped differently.
- Corrected from the official docs: the middleware example calls `next()` even after the user lookup fails, letting an unverified user reach listeners. Returning a `BoltResponse` ends the request there.
- Corrected from the official docs: request bodies can hold `response_url`, `trigger_id` and tokens, so the error handler logs only the request type. Edited or deleted message events have no top-level `user` or `text` ([message_changed](https://docs.slack.dev/reference/events/message/message_changed)).

## Related

- [App class](./app-class.md)
- [Listener arguments](./listener-arguments.md)

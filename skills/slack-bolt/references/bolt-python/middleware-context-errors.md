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

```python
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

    next()
```

Listener middleware, or a matcher returning `bool`:

```python
def no_bot_messages(message, next):
    if "bot_id" not in message:
        next()

@app.event(event="message", middleware=[no_bot_messages])
def log_message(logger, event):
    logger.info(f"(MSG) User: {event['user']}\nMessage: {event['text']}")

def no_bot_messages(message) -> bool:
    return "bot_id" not in message

@app.event(
    event="message",
    matchers=[no_bot_messages]
)
def log_message(logger, event):
    logger.info(f"(MSG) User: {event['user']}\nMessage: {event['text']}")
```

Global error handler:

```python
@app.error
def custom_error_handler(error, body, logger):
    logger.exception(f"Error: {error}")
    logger.info(f"Request body: {body}")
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

## Related

- [App class](./app-class.md)
- [Listener arguments](./listener-arguments.md)

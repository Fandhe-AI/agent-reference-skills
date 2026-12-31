---
source:
  - https://docs.slack.dev/tools/bolt-python/reference/kwargs_injection
  - https://docs.slack.dev/tools/bolt-python/reference
---

# Listener arguments (kwargs injection)

Listeners and middleware declare only the arguments they want; Bolt injects them by parameter name.

## Signature / Usage

Adapted (not in the official docs): the log line records the user ID instead of the request body.

```python
@app.action("link_button")
def handle_buttons(ack, respond, logger, context, body, client):
    logger.info(f"user: {context.user_id}")
    ack()
    if context.channel_id is not None:
        respond("Hi!")
```

Or take everything as one `args` object:

Adapted (not in the official docs): the log line records the user ID instead of the request body.

```python
@app.action("link_button")
def handle_buttons(args):
    args.logger.info(f"user: {args.context.user_id}")
    args.ack()
    if args.context.channel_id is not None:
        args.respond("Hi!")
```

## Options / Props

| Argument | Value |
| --- | --- |
| `client` | `WebClient` with a valid token |
| `logger` | Python `Logger` |
| `req` / `request`, `resp` / `response` | Incoming request and response |
| `context` | `BoltContext` |
| `body` | Parsed request body |
| `payload` | Unwrapped core data of the body |
| `event`, `message`, `action`, `command`, `shortcut`, `view`, `options` | Aliases of `payload` per listener type |
| `ack`, `say`, `respond` | Acknowledge, post to the channel, use `response_url` |
| `complete`, `fail` | End a custom step |
| `set_status`, `set_title`, `set_suggested_prompts`, `say_stream` | Agent and conversation utilities |
| `get_thread_context`, `save_thread_context` | Assistant thread context |
| `next`, `next_` | Middleware only |
| `error` | Error handlers |

| Utility call | Parameters |
| --- | --- |
| `ack()` | `text` (str or whole response dict), `blocks`, `attachments`, `unfurl_links`, `unfurl_media`, `response_type`, `options`, `option_groups`, `response_action` (`errors` / `update` / `push` / `clear`), `errors`, `view` |
| `say()` | `text` (or dict), `blocks`, `attachments`, `channel`, `as_user`, `thread_ts`, `reply_broadcast`, `unfurl_links`, `unfurl_media`, `icon_emoji`, `icon_url`, `username`, `markdown_text`, `mrkdwn`, `link_names`, `parse`, `metadata`, `**kwargs` |
| `respond()` | `text` (or dict), `blocks`, `attachments`, `response_type`, `replace_original`, `delete_original`, `unfurl_links`, `unfurl_media`, `thread_ts`, `metadata` |
| `say_stream()` | keyword-only: `buffer_size`, `channel`, `recipient_team_id`, `recipient_user_id`, `thread_ts`, `icon_emoji`, `icon_url`, `username`, `**kwargs`; returns `ChatStream` |
| `set_status()` | `status`, `loading_messages`, `icon_emoji`, `icon_url`, `username`, `**kwargs` |
| `set_title()` | `title` |
| `set_suggested_prompts()` | `prompts` (strings or title/message dicts), `title`, `thread_ts` |
| `complete()` | `outputs` (dict, optional) |
| `fail()` | `error` (str) |

| `BoltContext` property | Group |
| --- | --- |
| `user_id`, `team_id`, `enterprise_id`, `channel_id`, `thread_ts` | Request identifiers |
| `actor_user_id`, `actor_team_id`, `actor_enterprise_id` | Actor identifiers |
| `bot_token`, `user_token`, `token`, `bot_id`, `bot_user_id`, `authorize_result` | Credentials and authorization |
| `function_execution_id`, `inputs`, `function_bot_access_token` | Custom steps |
| `matches`, `response_url`, `is_enterprise_install` | Matching and reply data |

## Notes

- Corrected from the official docs: the examples log the entire request body, which can include `response_url`, `trigger_id` and a token.
- An unknown parameter name is injected as `None` with a warning.
- A leading `self` or `cls` parameter is skipped.
- Keys you add to `context` can be requested by name.
- `say()` raises `ValueError` without a channel; `respond()` raises it without a `response_url`; `say_stream()` raises it without channel or `thread_ts`.
- Steps-from-apps listeners also have `step` and their own utilities (`configure`, `update`).

## Related

- [App class](./app-class.md)
- [Actions, commands, shortcuts and options](./interactivity.md)
- [Middleware, context and errors](./middleware-context-errors.md)

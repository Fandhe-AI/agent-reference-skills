---
source: https://docs.slack.dev/tools/bolt-python/reference/app
---

# App class

`slack_bolt.App`: constructor arguments, listener registration methods and request dispatch.

## Signature / Usage

```python
import os
from slack_bolt import App

app = App(
    token=os.environ.get("SLACK_BOT_TOKEN"),
    signing_secret=os.environ.get("SLACK_SIGNING_SECRET")
)

@app.message("hello")
def message_hello(message, say):
    say(f"Hey there <@{message['user']}>!")

if __name__ == "__main__":
    app.start(port=int(os.environ.get("PORT", 3000)))
```

## Options / Props

| Argument | Default | Description |
| --- | --- | --- |
| `signing_secret` | `SLACK_SIGNING_SECRET` env | Verifies request signatures |
| `token` | `SLACK_BOT_TOKEN` env | Single-workspace token |
| `token_verification_enabled` | `True` | Check the token with `auth.test` at startup |
| `client` | new `WebClient` | Supply your own; its token wins over `token` |
| `logger` | Bolt logger | Base logger for the framework |
| `name` | source file name | Used in logs |
| `process_before_response` | `False` | Set for FaaS |
| `raise_error_for_unhandled_request` | `False` | Route unhandled requests to `@app.error` |
| `before_authorize` | `None` | Global middleware run ahead of authorization |
| `authorize` | `None` | Function returning `AuthorizeResult` |
| `user_facing_authorize_error_message` | `None` | Message shown when the installation is unknown to the store |
| `installation_store` | `None` | Save / find installations |
| `installation_store_bot_only` | `None` | Look up bot installs only (`find_bot()`) |
| `request_verification_enabled` | `True` | Built-in signature check |
| `ignoring_self_events_enabled` | `True` | Skip events from the app's own bot user |
| `ignoring_self_assistant_message_events_enabled` | `True` | Same, for messages in assistant threads |
| `ssl_check_enabled` | `True` | Answer `ssl_check` requests |
| `url_verification_enabled` | `True` | Answer `url_verification` |
| `attaching_function_token_enabled` | `True` | Inject the just-in-time workflow token |
| `attaching_conversation_kwargs_enabled` | `True` | Add `say`, `set_status`, `say_stream`, `set_suggested_prompts` for assistant threads and DMs |
| `oauth_settings` | `None` | OAuth installation settings |
| `oauth_flow` | `None` | Prebuilt `OAuthFlow`; takes priority over `oauth_settings` |
| `verification_token` | `SLACK_VERIFICATION_TOKEN` env | Deprecated; `ssl_check` only |
| `listener_executor` | `ThreadPoolExecutor(max_workers=5)` | Runs background listeners |
| `assistant_thread_context_store` | message-metadata store | Custom thread context store |

| Method | Registers |
| --- | --- |
| `event(event, matchers, middleware)` | Events (string, pattern, or dict with `type` / `subtype`) |
| `message(keyword="", matchers, middleware)` | `message` events containing the keyword |
| `function(callback_id, matchers, middleware, auto_acknowledge=True, ack_timeout=3)` | Custom step execution |
| `command(command, ...)` | Slash command |
| `shortcut()`, `global_shortcut()`, `message_shortcut()` | Shortcuts |
| `action()`, `block_action()` | Block actions (`action()` also covers legacy kinds) |
| `attachment_action()`, `dialog_submission()`, `dialog_cancellation()`, `dialog_suggestion()` | Legacy attachments and dialogs |
| `view()`, `view_submission()`, `view_closed()` | Modal events |
| `options()`, `block_suggestion()` | External select data |
| `use()` / `middleware()` | Global middleware |
| `assistant(assistant)` | `Assistant` middleware |
| `error(func)` | Global error handler |
| `enable_token_revocation_listeners()` | `tokens_revoked` and `app_uninstalled` handlers (needs `installation_store`) |
| `step(...)` | Deprecated steps from apps |

| `start()` argument | Default |
| --- | --- |
| `port` | `3000` |
| `path` | `/slack/events` |
| `http_server_logger_enabled` | `True` |

## Notes

- All constructor arguments are keyword-only.
- `start()` is a development server built on `http.server`; use a production WSGI server such as Gunicorn.
- Built-in middleware order: `SslCheck`, `RequestVerification`, `before_authorize`, authorization, `IgnoringSelfEvents`, `UrlVerification`, `AttachingFunctionToken`.
- Construction raises `BoltError` when there is no way to authorize (no token, `authorize` or OAuth), when `auth.test` fails, or when a plain `authorize` function is combined with `oauth_settings` / `oauth_flow`.
- With `installation_store` or `authorize` present, a static `token` is ignored with a warning.
- If `SLACK_CLIENT_ID` and `SLACK_CLIENT_SECRET` are set and no `oauth_settings` is passed, default `OAuthSettings` are created.
- Disable `request_verification_enabled` only when a proxy already verifies signatures.
- `message()` accepts no subtype, `bot_message`, `thread_broadcast` and `file_share`.
- `event()` and `message()` listeners are acknowledged automatically, as are `function()` listeners unless `auto_acknowledge=False`; `ack_timeout` only matters then.
- `dispatch(req)` returns 500 on a middleware exception, and 404 when nothing handles the request.
- Each request gets its own `WebClient` copied from the app client's settings.
- Properties: `client`, `logger`, `name`, `oauth_flow`, `installation_store`, `listener_runner`, `process_before_response`.
- The constructor arguments of `AsyncApp` are not covered on this page.

## Related

- [Listener arguments](./listener-arguments.md)
- [OAuth and authorization](./oauth.md)
- [Middleware, context and errors](./middleware-context-errors.md)

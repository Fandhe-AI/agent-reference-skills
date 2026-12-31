# python-sdk

| Name | Description | Path |
| --- | --- | --- |
| Audit Logs API client | `AuditLogsClient` reads activity logs of an Enterprise Grid organization, e.g. for SIEM tools | [audit-logs.md](./audit-logs.md) |
| Installation | `slack_sdk` (PyPI `slack-sdk`) provides one module per Slack API, usable alone or together, and supports Python 3.7+ | [installation.md](./installation.md) |
| Legacy slackclient | `slackclient` is in maintenance mode; `slack-sdk` is its successor, so use `slack_sdk` for new code | [legacy.md](./legacy.md) |
| Choosing OAuth scopes | Derive an app's scopes from the methods it calls and the events it receives | [oauth-scopes.md](./oauth-scopes.md) |
| OAuth and Sign in with Slack | `slack_sdk.oauth` builds the authorize URL, manages `state` and stores installations | [oauth.md](./oauth.md) |
| Retry handlers | The Web, webhook, Audit Logs and SCIM clients share a pluggable retry mechanism | [retry-handlers.md](./retry-handlers.md) |
| RTM API client (legacy) | `slack_sdk.rtm_v2.RTMClient` receives events and sends messages over the legacy Real Time Messaging WebSocket API | [rtm.md](./rtm.md) |
| SCIM API client | `SCIMClient` provisions and manages users and groups | [scim.md](./scim.md) |
| Socket Mode client | `SocketModeClient` receives events and interactions over a WebSocket instead of HTTP | [socket-mode.md](./socket-mode.md) |
| Migrating from slackclient | Move from `slackclient` 2.x (or 1.x) to `slack_sdk` 3.x | [v3-migration.md](./v3-migration.md) |
| Web client: AsyncWebClient, api_call and rate limits | Call the Web API with asyncio, invoke a method by name, and recover from HTTP 429 | [web-client-async-and-rate-limits.md](./web-client-async-and-rate-limits.md) |
| Web client: conversations | The `conversations_*` methods cover public and private channels, DMs, group DMs and shared channels | [web-client-conversations.md](./web-client-conversations.md) |
| Web client: files | Upload with `files_upload_v2`, then list, delete or register remote files | [web-client-files.md](./web-client-files.md) |
| Web client: messages and reactions | `WebClient` posts, edits, deletes and reacts to messages; API failures raise `SlackApiError` | [web-client-messages.md](./web-client-messages.md) |
| Web client: modals | Open modals with `views_open`, change them with `views_update` or a `response_action` reply | [web-client-modals.md](./web-client-modals.md) |
| Web client: streaming messages | Stream an app reply chunk by chunk, as AI chatbots do, with the `chat_stream()` helper or the three stream methods | [web-client-streaming.md](./web-client-streaming.md) |
| Webhook client | `WebhookClient` posts to an incoming webhook URL or to a payload's `response_url` | [webhook-client.md](./webhook-client.md) |

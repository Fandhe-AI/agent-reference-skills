# node-sdk

| Name | Description | Path |
| --- | --- | --- |
| @slack/events-api (end of life) | Legacy adapter that verifies Events API requests and emits them as events; EOL since May 31st, 2021 | [events-api.md](./events-api.md) |
| Node Slack SDK | A set of independent, single-purpose npm packages for Slack apps in Node.js | [getting-started.md](./getting-started.md) |
| @slack/interactive-messages (end of life) | Legacy adapter for actions, options requests, modals and shortcuts; EOL since May 31st, 2021 | [interactive-messages.md](./interactive-messages.md) |
| Migration guides | Breaking changes per major version; packages are now versioned independently | [migration.md](./migration.md) |
| OAuth installation and state stores | Pluggable persistence for tokens (`installationStore`) and the OAuth `state` value (`stateStore`) | [oauth-store.md](./oauth-store.md) |
| @slack/oauth: InstallProvider | Handles install URL generation, `state` verification and code exchange for apps installed in multiple workspaces or Enterprise Grid | [oauth.md](./oauth.md) |
| @slack/rtm-api: RTMClient | Legacy client for the Real Time Messaging API; development has stopped (last release `7.0.4`) | [rtm-api.md](./rtm-api.md) |
| @slack/socket-mode: SocketModeClient | Receives events, interactions and slash commands over a WebSocket, using an app-level token | [socket-mode.md](./socket-mode.md) |
| File uploads with filesUploadV2 | `WebClient#filesUploadV2()` wraps the current multi-step upload flow and replaces `files.upload` | [web-api-files.md](./web-api-files.md) |
| Modals, OAuth exchange and Sign in with Slack | Common `WebClient` flows for `views.*`, `oauth.v2.access` and OpenID Connect | [web-api-modals-auth.md](./web-api-modals-auth.md) |
| WebClient retries, rate limits and transport | Constructor options of `@slack/web-api` that control retrying, concurrency and how HTTP requests are sent | [web-api-transport.md](./web-api-transport.md) |
| @slack/web-api: WebClient | `WebClient` calls Web API methods and handles formatting, queuing, retries and pagination | [web-api.md](./web-api.md) |
| @slack/webhook | `IncomingWebhook` posts notifications to a channel; `WebhookTrigger` starts a Workflow Builder workflow | [webhook.md](./webhook.md) |

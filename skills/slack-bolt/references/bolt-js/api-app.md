---
source:
  - https://docs.slack.dev/tools/bolt-js/reference/classes/App
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/AppOptions
  - https://docs.slack.dev/tools/bolt-js/configurations
---

# App and AppOptions

`App` is the entry point; `AppOptions` also accepts receiver options when no `receiver` is given.

## Signature / Usage

```ts
new App<AppCustomContext>(__namedParameters?): App<AppCustomContext>;
```

```ts
start(...args): Promise<Server<typeof IncomingMessage, typeof ServerResponse>>;
```

```ts
action<Action, MiddlewareCustomContext>(actionId, ...listeners): void;
```

```ts
message<MiddlewareCustomContext>(pattern, ...listeners): void;
```

## Options / Props

`AppOptions` (all optional):

| Name | Type | Description |
| --- | --- | --- |
| `signingSecret` | `string` | Verifies requests come from Slack |
| `token` | `string` | Web API token; not with `authorize` or OAuth (`orgAuthorize` was removed in v3) |
| `appToken` | `string` | App-level token for Socket Mode |
| `socketMode` | `boolean` | Default `false`; selects `SocketModeReceiver` over `HTTPReceiver` |
| `receiver` | `Receiver` | Custom request handling (`init`, `start`, `stop`) |
| `endpoints` | `string \| string[]` | Request paths; default `/slack/events` |
| `port` | `number` | Listen port |
| `customRoutes` | `CustomRoute[]` | Extra HTTP routes |
| `processBeforeResponse` | `boolean` | Default `false`; `true` defers the ack until listeners finish (FaaS) |
| `signatureVerification` | `boolean` | Default `true` |
| `clientId`, `clientSecret`, `stateSecret` | `string` | OAuth; `stateSecret` prevents CSRF |
| `redirectUri` | `string` | Custom OAuth redirect URL |
| `scopes` | `string \| string[]` | OAuth bot scopes |
| `installationStore` | `InstallationStore` | Default is in memory |
| `installerOptions` | `HTTPReceiverInstallerOptions` | OAuth customisation |
| `authorize` | `Authorize<boolean>` | Per-event token lookup |
| `botId`, `botUserId` | `string` | Only without `authorize`; fetched via `auth.test` for `xoxb-` tokens |
| `ignoreSelf` | `boolean` | Default `true`; needs `botId` |
| `convoStore` | `false \| ConversationStore<any>` | In-memory by default |
| `logger` | `Logger` | Custom logger |
| `logLevel` | `LogLevel` | Default `INFO` |
| `extendedErrorHandler` | `boolean` | Default `false`; v3.8.0+ |
| `clientOptions` | `WebClientOptions` | Web client settings |
| `clientOptions.slackApiUrl` | | API base URL; default `SLACK_API_URL` env var |
| `clientOptions.fetch` | | Custom fetch for Web API, OAuth and `respond()` |
| `developerMode` | `boolean` | Default `false`; sets `DEBUG` logs and Socket Mode unless set explicitly |
| `deferInitialization` | `boolean` | Default `false`; then call `init()` before `start()` |
| `tokenVerificationEnabled` | `boolean` | Controls startup token verification |
| `attachFunctionToken` | `boolean` | `false` stops `client` from automatically using the function-scoped token |

`App` members:

| Member | Description |
| --- | --- |
| `client`, `logger`, `webClientOptions` | Web client, logger, client options |
| `use`, `assistant` | Global and Assistant middleware; return `this` |
| `event`, `message`, `action`, `command`, `shortcut`, `view`, `options` | Register listeners |
| `function(callbackId, options?, ...listeners)` | Custom step listener |
| `error` | Global error handler |
| `init`, `start`, `stop` | Lifecycle |
| `processEvent(event)` | Entry point for receivers |

## Notes

- `developerMode` adds a custom OAuth failure handler and logs every request body, which can expose tokens.
- `message` string patterns match by `includes`; several patterns and middleware run in order and stop at the first failure.
- The configurations page describes `endpoints` as a string or an object, while the `AppOptions` type is `string | string[]`.

## Related

- [Receiver classes and options](./api-receivers.md)
- [Listener argument types](./api-listener-args.md)

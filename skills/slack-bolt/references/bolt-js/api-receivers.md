---
source:
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/HTTPReceiverOptions
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/ExpressReceiverOptions
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/AwsLambdaReceiverOptions
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/SocketModeReceiverOptions
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/Receiver
  - https://docs.slack.dev/tools/bolt-js/reference/interfaces/ReceiverEvent
  - https://docs.slack.dev/tools/bolt-js/reference/classes/HTTPReceiver
  - https://docs.slack.dev/tools/bolt-js/reference/classes/ExpressReceiver
  - https://docs.slack.dev/tools/bolt-js/reference/classes/AwsLambdaReceiver
  - https://docs.slack.dev/tools/bolt-js/reference/classes/SocketModeReceiver
  - https://docs.slack.dev/tools/bolt-js/configurations
---

# Receiver classes and options

The four built-in receivers, their constructor options and the `Receiver` contract.

## Signature / Usage

```ts
new HTTPReceiver(__namedParameters): HTTPReceiver;
```

```ts
new ExpressReceiver(__namedParameters): ExpressReceiver;
```

```ts
new AwsLambdaReceiver(__namedParameters): AwsLambdaReceiver;
```

```ts
new SocketModeReceiver(__namedParameters): SocketModeReceiver;
```

Contract for custom receivers:

```ts
init(app): void;
```

```ts
start(...args): Promise<unknown>;
```

```ts
stop(...args): Promise<unknown>;
```

## Options / Props

Common options:

| Name | HTTP | Express | Lambda | Socket |
| --- | --- | --- | --- | --- |
| `signingSecret` | required `string` | required `string \| (() => PromiseLike<string>)` | required `string` | — |
| `appToken` | — | — | — | required |
| `logger`, `logLevel`, `customPropertiesExtractor` | yes | yes | yes | yes |
| `clientId`, `clientSecret`, `stateSecret`, `redirectUri`, `scopes`, `installationStore`, `installerOptions` | yes | yes | — | yes |
| `signatureVerification` | yes | yes | yes | — |
| `unhandledRequestTimeoutMillis` | yes | yes | yes | — |
| `unhandledRequestHandler`, `dispatchErrorHandler` | yes | yes | — | — |
| `processEventErrorHandler` | yes | yes | — | yes |
| `bodyLimit` | yes | yes | — | — |
| `processBeforeResponse` | yes | yes | — | — |
| `endpoints` | `string \| string[]` | `string` or `{ [endpointType: string]: string }` | — | — |
| `port`, `customRoutes` | yes | — | — | `customRoutes` |

Receiver-specific options:

| Receiver | Name | Description |
| --- | --- | --- |
| Express | `app`, `router` | Existing Express application or router |
| Lambda | `invalidRequestSignatureHandler` | Runs for bad signatures |
| Socket | `dispatcher` | Proxy / TLS (undici) |
| Socket | `autoReconnectEnabled`, `clientPingTimeout`, `serverPingTimeout`, `pingPongLoggingEnabled` | Connection tuning |

Documented defaults and limits:

| Name | Value |
| --- | --- |
| `bodyLimit` | `4194304` bytes (4 MB); number or `'4mb'`-style string; over the limit returns HTTP `413`; `Infinity` disables (not for production) |
| `unhandledRequestTimeoutMillis` | `3001` |
| `signatureVerification` | `true` |
| Lambda `logLevel` | `LogLevel.INFO` |

Instance members:

| Class | Members |
| --- | --- |
| `HTTPReceiver` | `installer?`, `requestListener`, `start(portOrListenOptions, serverOptions?)`, `stop()` |
| `ExpressReceiver` | `app`, `router`, `installer`, `requestHandler(req, res)`, `start(portOrListenOptions, serverOptions?)`, `stop()` |
| `AwsLambdaReceiver` | `logger`, `start()` → `Promise<AwsHandler>`, `toHandler()`, `stop()` |
| `SocketModeReceiver` | `client` (`SocketModeClient`), `installer`, `start()`, `stop()` |

`ReceiverEvent`: `body`, `ack`, optional `retryNum`, `retryReason`, `customProperties`.

## Notes

- Receiver options given to `App` go to the default receiver: `HTTPReceiver`, or `SocketModeReceiver` if `socketMode` is set.
- Disabling `signatureVerification` accepts unverified requests; with it off, Lambda's `signingSecret` value is unused.
- Extra OAuth options are not listed for `AwsLambdaReceiver`.

## Related

- [App and AppOptions](./api-app.md)
- [Custom receivers](./receiver.md)
- [Error handling](./error-handling.md)

---
source: https://fastify.dev/docs/latest/Reference/Server/
---

# Factory Options

Configuration options accepted by the Fastify factory function (`require('fastify')(options)`) that customize the resulting server instance.

## Signature / Usage

```js
const fastify = require('fastify')({
  logger: true,
  bodyLimit: 1048576,
  ajv: {
    customOptions: {
      removeAdditional: 'all'
    }
  }
})
```

## Options / Props

| Name | Default | Description |
|------|---------|-------------|
| `http` | `null` | Options object for Node core `createServer`. Ignored if `http2`/`https` set. |
| `http2` | `false` | Use Node core HTTP/2 module for binding the socket. |
| `https` | `null` | Options object for Node core `createServer` (TLS). Also applies with `http2`. |
| `connectionTimeout` | `0` (no timeout) | Server timeout in ms (`server.timeout`). Ignored with `serverFactory`. |
| `keepAliveTimeout` | `72000` | Keep-alive timeout in ms for HTTP/1. Ignored with `serverFactory`. |
| `forceCloseConnections` | `"idle"` if supported, else `false` | On `close()`, destroy persistent sockets: `"idle"` (idle only), `true` (all), `false` (none). |
| `maxRequestsPerSocket` | `0` (no limit) | Max HTTP/1.1 requests per socket before closing keep-alive. Requires Node >= v16.10.0. |
| `requestTimeout` | `0` (no limit) | Max ms to receive the entire request. Requires Node >= v14.11.0. Recommended non-zero without a reverse proxy. |
| `handlerTimeout` | `0` (no timeout) | Max ms for the full route lifecycle (routing through serialization). Sends `503` and aborts `request.signal` on expiry. Overridable per-route; cooperative (`FST_ERR_HANDLER_TIMEOUT`). Must be at most `2147483647`, the longest delay a Node.js timer supports. |
| `bodyLimit` | `1048576` (1MiB) | Max payload bytes accepted; exceeding triggers `FST_ERR_CTP_BODY_TOO_LARGE`. |
| `onProtoPoisoning` | `'error'` | Action on `__proto__` in parsed JSON: `'error'`, `'remove'`, `'ignore'` (via secure-json-parse). |
| `onConstructorPoisoning` | `'error'` | Action on `constructor` in parsed JSON: `'error'`, `'remove'`, `'ignore'`. |
| `logger` | `false` | Built-in Pino logger config. `false` disables; object is passed to Pino, with default `level: 'info'` and `req`/`res`/`err` serializers. |
| `loggerInstance` | `null` | Custom logger conforming to Pino interface (`info`, `error`, `debug`, `fatal`, `warn`, `trace`, `child`). |
| `disableRequestLogging` | `false` | **Deprecated**, use `logController`. Suppresses per-request `info` logs; boolean or `(request) => boolean`. |
| `logController` | `undefined` | `LogController` instance to customize internal log lines (`disableRequestLogging`, `requestIdLogLabel`, and overridable log methods). |
| `serverFactory` | — | Custom `(handler, opts) => server` function providing a Node HTTP-API-compatible server. |
| `requestIdHeader` | `false` | Header name used to read the request id. `true` uses `"request-id"`; empty string forces `false`. |
| `requestIdLogLabel` | `'reqId'` | **Deprecated**, use `logController`. Label for request identifier in logs. |
| `genReqId` | `'req-'` + incrementing base-36 counter | `(rawReq) => id` function generating request ids. The request header is used instead only when `requestIdHeader` is set. |
| `trustProxy` | `false` | Trust `X-Forwarded-*` headers: `true`/`false`, IP/CIDR string or array (the names `loopback`, `linklocal`, `uniquelocal` are also accepted; host names such as `'localhost'` throw `invalid IP address`), or `(address, hop) => boolean`. Affects `request.ip`/`ips`/`host`/`protocol`. Only enable behind a trusted reverse proxy — otherwise these headers can be spoofed by any client to bypass IP-based auth/rate limiting; prefer an explicit IP/CIDR list over `true`. |
| `pluginTimeout` | `10000` | Max ms for a plugin to load (avvio `timeout`). `0` disables. |
| `exposeHeadRoutes` | `true` | Auto-creates a sibling `HEAD` route for each `GET` route (define custom `HEAD` first to override). |
| `return503OnClosing` | `true` | Requests arriving after `close()` get `503` + `Connection: close`; `false` processes them normally but still closes the connection. |
| `ajv` | — | Configure the built-in Ajv v8 instance: `customOptions`, `plugins`, `onCreate(ajv)`. |
| `serializerOpts` | — | Options for the default `fast-json-stringify` response serializer (e.g. `rounding`). |
| `http2SessionTimeout` | `72000` | Timeout in ms for incoming HTTP/2 sessions. |
| `frameworkErrors` | `null` | Custom handler `(error, req, res)` overriding framework errors (`FST_ERR_BAD_URL`, `FST_ERR_ASYNC_CONSTRAINT`). |
| `clientErrorHandler` | default handler | `(err, socket)` handling raw socket `'error'` events; must write a full HTTP response. |
| `rewriteUrl` | — | Sync `function (req)` (bound to root instance) returning a rewritten URL string, called before routing. |
| `allowErrorHandlerOverride` | `true` | When `false`, prevents `setErrorHandler` being called more than once per scope. Will default to `false` in the next major release. |

## Notes

- `handlerTimeout`: Once the timeout has fired, the response the handler was producing is discarded: a payload still going through its `preSerialization` or `onSend` hooks is dropped, and so is whatever the handler returns or throws afterwards. A stream that is dropped this way is destroyed. The one exception is an error whose `onError` hooks are still running when the timeout fires: `request.signal` is aborted, but that error is sent instead of the 503.
- Before v5.12.9, `handlerTimeout` firing while `onError` / `onSend` / `preSerialization` hooks or the handler were still running could crash the process ([GHSA-fqjj-x8w6-f5vq](https://github.com/fastify/fastify/security/advisories/GHSA-fqjj-x8w6-f5vq)).
- `querystringParser` is also exposed as a Factory-level option name but its examples use the `routerOptions: { querystringParser }` nesting; see `router-options.md`.
- `handlerTimeout` and `logController` are Fastify v5 additions (not present in the v4 top-level options list); `disableRequestLogging` and `requestIdLogLabel` are deprecated in favor of `logController` and scheduled for removal in `fastify@6`.
- Source: https://raw.githubusercontent.com/fastify/fastify/v5.12.10/docs/Reference/Server.md (tag v5.12.10, fetched 2026-12-23)
- Migration (v5 → v6): the top-level `ajv` option is removed and throws `FST_ERR_AJV_OPT_REMOVED`; move its value to `schemaController.validatorOptions`. (v6 is a prerelease: 6.0.0-rc.0, installed with `fastify@next`; it may change). Source: https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Reference/Server.md (fetched 2026-12-26). See [migration-v6](../guides/migration-v6.md).
- Migration (v5 → v6): the top-level `disableRequestLogging` and `requestIdLogLabel` options are removed; pass them to `new LogController()` through `logController`. In 6.0.0-rc.0 the old top-level options are ignored without an error. (v6 is a prerelease: 6.0.0-rc.0, installed with `fastify@next`; it may change). Source: https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Reference/Server.md (fetched 2026-12-26). See [migration-v6](../guides/migration-v6.md).
- Migration (v5 → v6): `allowErrorHandlerOverride` defaults to `false`. (v6 is a prerelease: 6.0.0-rc.0, installed with `fastify@next`; it may change). Source: https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Reference/Server.md (fetched 2026-12-26). See [migration-v6](../guides/migration-v6.md).
- Migration (v5 → v6): the top-level `serializerOpts` option is removed and throws `FST_ERR_SERIALIZER_OPTS_REMOVED`; move its value to `schemaController.serializerOptions`. (v6 is a prerelease: 6.0.0-rc.0, installed with `fastify@next`; it may change). Source: https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Reference/Server.md (fetched 2026-12-26). See [migration-v6](../guides/migration-v6.md).

## Related

- [Router Options](./router-options.md)
- [LogController](../errors-logging/log-controller.md)
- [Instance Handlers](./instance-handlers.md)
- [Instance Content Type](./instance-content-type.md)

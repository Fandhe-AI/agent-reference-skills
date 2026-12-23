---
source: https://fastify.dev/docs/latest/Reference/Server/
---

# LogController

Accepts an instance of `LogController` (or a subclass) to customize Fastify's
internal log lines. Extend the `LogController` class and override only the
methods you want to customize; all others keep their default behavior.

## Signature / Usage

The `LogController` class is exported from `fastify`:

```js
const { LogController } = require('fastify')
```

```js
const { LogController } = require('fastify')

class MyLogController extends LogController {
  constructor () {
    super({
      requestIdLogLabel: 'traceId',
      disableRequestLogging: (request) => {
        return request.url === '/health'
      }
    })
  }

  incomingRequest (request, reply, metadata) {
    // Use debug level instead of info for incoming requests
    request.log.debug({ req: request }, 'incoming request')
  }

  requestCompleted (error, request, reply, metadata) {
    // Add custom fields to the request completed log
    if (error) {
      reply.log.error({ res: reply, err: error, responseTime: reply.elapsedTime, customField: 'value' }, 'request errored')
    } else {
      reply.log.info({ res: reply, responseTime: reply.elapsedTime, customField: 'value' }, 'request completed')
    }
  }
}

const fastify = require('fastify')({
  logger: true,
  logController: new MyLogController()
})
```

## Options / Props

The constructor accepts an optional options object:

| Property | Type | Default | Description |
|----------|------|---------|-------------|
| `disableRequestLogging` | `boolean \| (req) => boolean` | `false` | When `true` (or a function returning `true`), per-request log lines are suppressed. |
| `requestIdLogLabel` | `string` | `'reqId'` | The label used for the request identifier when logging. |

| Method | Signature | Description |
|--------|-----------|-------------|
| `isLogDisabled` | `(request)` | Checks whether request logging is disabled for the given request. Used by the request-lifecycle methods below. |
| `incomingRequest` | `(request, reply, metadata)` | Logs an incoming request at `info` level. |
| `requestCompleted` | `(error, request, reply, metadata)` | Logs the outcome of a completed request. Uses `error` level when an error is present, `info` otherwise. |
| `defaultErrorLog` | `(error, request, reply, metadata)` | Logs an error handled by the default error handler. Uses `error` for 5xx, `info` for 4xx. |
| `streamError` | `(error, request, reply, metadata)` | Logs stream-level errors after headers have been sent. |
| `routeNotFound` | `(request, reply, metadata)` | Logs a "route not found" message at `info` level. |
| `writeHeadError` | `(error, request, reply, metadata)` | Logs a warning when `writeHead` fails during error handling. |
| `serializerError` | `(error, request, reply, metadata)` | Logs an error when the serializer for a given status code fails. The triggering status code is available as `metadata.statusCode`. |
| `serviceUnavailable` | `(logger, server)` | Logs a 503 when the server is closing. Always emitted, not gated by `disableRequestLogging`. |
| `onRequestAbortError` | `(error, request, reply, metadata)` | Logs at `error` level an error thrown by an `onRequestAbort` hook. Always emitted. |
| `replyAlreadySent` | `(error, request, reply, metadata)` | Logs at `warn` level a `FST_ERR_REP_ALREADY_SENT` error when `reply.send()` is called twice. Always emitted. |
| `headersAlreadySent` | `(error, request, reply, metadata)` | Logs at `warn` level a "did you forget to `return reply`" hint when `writeHead` throws `ERR_HTTP_HEADERS_SENT`. Always emitted. |
| `replyThenRejection` | `(error, request, reply, metadata)` | Logs at `warn` level a response error awaited through `reply.then()` without a reject callback. Always emitted. |
| `streamHeadersAlreadySent` | `(request, reply, metadata)` | Logs at `warn` level when a stream is sent after `res.writeHead()` was called. Always emitted. |
| `streamPayloadNotClosable` | `(request, reply, metadata)` | Logs at `warn` level when a stream payload has no `destroy`, `close` or `abort` method. Always emitted. |
| `trailerError` | `(error, request, reply, metadata)` | Logs at `debug` level an error returned by a trailer function. The trailer name is available as `metadata.trailerName`. Always emitted. |
| `notFoundInNotFoundHandler` | `(request, reply, metadata)` | Logs at `warn` level when `reply.callNotFound()` is called inside a 404 handler. Always emitted. |
| `fourOhFourFallback` | `(request, reply, metadata)` | Logs two `warn` lines when the 404 router fallback is reached (a likely Fastify bug): a bug report request and `metadata.router.prettyPrint()`. Always emitted. |
| `promiseRejectedAfterSent` | `(error, request, reply, metadata)` | Logs at `error` level when an async handler rejects after the reply was sent. Always emitted. |
| `headStreamError` | `(error, request, reply, metadata)` | Logs at `error` level a stream error in an automatically created `HEAD` route. Always emitted. |
| `onListenHookError` | `(logger, server, error)` | Logs at `error` level an error thrown by an `onListen` hook. `server` is the instance that registered the hook. |
| `clientError` | `(logger, server, error, label)` | Logs at `trace` level a client error handled by the default `clientErrorHandler`. `label` is `timeout`, `header_overflow` or `error`. Not called when a custom `clientErrorHandler` is set. |
| `serverListening` | `(logger, server, address, listenTextResolver)` | Logs at `info` level `listenTextResolver(address)` once per listening address. |

## Notes

The error-related methods share a unified signature:
`(error, request, reply, metadata)`, where `metadata` carries any extra
per-method data (for example, the `statusCode` passed to `serializerError`).
`incomingRequest` and `routeNotFound` omit the `error` argument, since they fire
at lifecycle points where no error exists. Server-scoped methods
(`serviceUnavailable`, `onListenHookError`, `clientError` and
`serverListening`) receive `(logger, server, ...)` instead, since no route —
and therefore no `request`/`reply` — is formed.

The request-lifecycle methods (`incomingRequest` through `serializerError`)
are gated by `disableRequestLogging`. All other methods are always emitted by
default, because they report misuse, failed hooks or possible Fastify bugs
rather than routine request traffic.

**Note:** When you override a method, you take full control of it — the
default `disableRequestLogging` check is **not** automatically applied.
If you need conditional logging, call `this.isLogDisabled(request)` yourself
or override `isLogDisabled` as well.

- Pass the instance through the `logController` factory option. The top-level `disableRequestLogging` and `requestIdLogLabel` options are deprecated.
- Source: https://raw.githubusercontent.com/fastify/fastify/v5.12.10/docs/Reference/Server.md (tag v5.12.10, fetched 2026-12-23)
- Migration (v5 → v6): the top-level `disableRequestLogging` and `requestIdLogLabel` options no longer exist, so `logController` is the only way to set them. (v6 is a prerelease: 6.0.0-alpha.7, installed with `fastify@next`; it may change). Source: https://github.com/fastify/fastify/blob/v6.0.0-alpha.7/docs/Reference/Server.md (fetched 2026-12-23). See [migration-v6](../guides/migration-v6.md).

## Related

- [logging](./logging.md)
- [factory-options](../server/factory-options.md)

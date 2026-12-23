---
source: https://fastify.dev/docs/latest/Reference/Reply/
---

# Reply.send()

`.send(data)` transmits the payload to the end user. The accepted payload types determine how the response is serialized and what `Content-Type` is applied by default.

## Signature / Usage

```js
fastify.get('/json', options, function (request, reply) {
  reply.send({ hello: 'world' })
})
```

## Options / Props

| Payload type | Behavior |
|------|-------------|
| Objects | Serialized via [fast-json-stringify](https://www.npmjs.com/package/fast-json-stringify) if an output schema is set, otherwise `JSON.stringify()`. |
| Strings | Sent as `text/plain; charset=utf-8` unless `Content-Type` is set. If `Content-Type` is set, serialized with a custom serializer if one is configured, otherwise sent unmodified (even for `application/json`). |
| Streams | Default `Content-Type` becomes `application/octet-stream` if unset; treated as pre-serialized, sent unmodified without response validation. |
| Buffers | Default `Content-Type` becomes `application/octet-stream` if unset; pre-serialized, sent unmodified. |
| TypedArrays | Managed like a Buffer; default `Content-Type` becomes `application/octet-stream` if unset. |
| ReadableStream | Treated identically to a Node stream; pre-serialized, sent unmodified. |
| Response | Web API `Response` object; status code and headers are readonly and do not reflect back into `reply.statusCode` / `reply.getHeaders()`. Payload is pre-serialized. |
| Errors | See [reply-errors](./reply-errors.md). |

### Strings

```js
fastify.get('/json-string', async function (request, reply) {
  reply
    .type('application/json; charset=utf-8')
    .serializer(JSON.stringify)
    .send('Hello') // Returns "Hello" (JSON-encoded string)
})
```

### Streams

```js
const fs = require('node:fs')

fastify.get('/streams', async function (request, reply) {
  const stream = fs.createReadStream('some-file', 'utf8')
  reply.header('Content-Type', 'application/octet-stream')
  return reply.send(stream)
})
```

### ReadableStream

```js
const fs = require('node:fs')
const { ReadableStream } = require('node:stream/web')

fastify.get('/streams', function (request, reply) {
  const stream = fs.createReadStream('some-file')
  reply.header('Content-Type', 'application/octet-stream')
  reply.send(ReadableStream.from(stream))
})
```

### Response

```js
fastify.get('/streams', function (request, reply) {
  const stream = fs.createReadStream('some-file')
  const readableStream = ReadableStream.from(stream)
  const response = new Response(readableStream, {
    status: 200,
    headers: { 'content-type': 'application/octet-stream' }
  })
  reply.send(response)
})
```

The `Response` headers are copied onto the reply, except for the hop-by-hop
headers `connection`, `keep-alive`, `proxy-connection`, `te`,
`transfer-encoding` and `upgrade`, which only describe the connection the
`Response` came from. When the `Response` has a body and a `content-encoding`
other than `identity`, its `content-length` is not copied either, and Node.js
frames the body itself.

> ⚠ Warning:
> `fetch()` decodes compressed upstream bodies but keeps the upstream
> `content-encoding` header. Before forwarding a `fetch()` result, remove that
> header (the headers of a `fetch()` result are immutable, so wrap its body in
> a new `Response`), or request the upstream with `accept-encoding: identity`,
> so the client does not try to decode a body that is already decoded.
> Forwarding an upstream response is the application's responsibility; see the
> [threat model](https://github.com/fastify/fastify/blob/v5.12.10/SECURITY.md#threat-model).

### Async-Await and Promises

Fastify natively handles promises and supports async-await.

```js
fastify.get('/async-await', options, async function (request, reply) {
  await delay(200)
  return { hello: 'world' }
})
```

Rejected promises default to a `500` HTTP status code. Reject the promise, or `throw` in an `async function`, with an object that has `statusCode` (or `status`) and `message` properties to modify the reply:

```js
fastify.get('/teapot', async function (request, reply) {
  const err = new Error()
  err.statusCode = 418
  err.message = 'short and stout'
  throw err
})
```

### .then(fulfilled, rejected)

A `Reply` object can be awaited upon: `await reply` waits until the reply is sent (calls `reply.then()`). `fulfilled` is called when the response has been fully sent; `rejected` is called if the underlying stream had an error (e.g. the socket was destroyed).

## Notes

- Since v5.12.9, `reply.then()` resolves only when the response was actually sent ([GHSA-xf8g-mcp2-r5vm](https://github.com/fastify/fastify/security/advisories/GHSA-xf8g-mcp2-r5vm)).
- With `http2: true`, versions before v5.12.10 leak stream payloads when the client resets the stream before they are sent ([GHSA-7qrp-hgc9-5878](https://github.com/fastify/fastify/security/advisories/GHSA-7qrp-hgc9-5878)).
- When sending streams over HTTP/2, Fastify does not alter chunks emitted by the stream; split very large chunks in application code if needed.
- The final payload type (after serialization and `onSend` hooks) must be one of: `string`, `Buffer`, `stream`, `undefined`, `null` — otherwise an error is thrown.
- TypedArrays/Buffers/streams are considered pre-serialized and skip response validation.
- Source: https://raw.githubusercontent.com/fastify/fastify/v5.12.10/docs/Reference/Reply.md (tag v5.12.10, fetched 2026-12-23)

## Related

- [reply-methods](./reply-methods.md)
- [reply-serialization](./reply-serialization.md)
- [reply-errors](./reply-errors.md)

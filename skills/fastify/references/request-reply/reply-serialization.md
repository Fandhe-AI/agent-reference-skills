---
source: https://fastify.dev/docs/latest/Reference/Reply/
---

# Reply Serialization

Methods for retrieving, compiling, and overriding the serialization functions used by `.send()`.

## Signature / Usage

```js
const serialize = reply.getSerializationFunction({
  type: 'object',
  properties: { foo: { type: 'string' } }
})
serialize({ foo: 'bar' }) // '{"foo":"bar"}'
```

## Options / Props

| Name | Description |
|------|-------------|
| `.serialize(payload)` | Serializes the specified payload using the default JSON serializer, or the custom serializer (if one is set), and returns the serialized payload. |
| `.getSerializationFunction(schema \| httpStatus, [contentType])` | Returns an existing serialization function for the specified `schema` or `httpStatus` (and optional `contentType`), if one exists. Returns `undefined` otherwise. Depends on `schema#responses` attached to the route or functions compiled via `compileSerializationSchema`. |
| `.compileSerializationSchema(schema, [httpStatus], [contentType])` | Compiles the specified schema and returns a serialization function using the (default or customized) `SerializerCompiler`. Cached via a `WeakMap` keyed by schema reference; with a custom `SerializerCompiler`, `httpStatus` and `contentType` are part of the cache key too. |
| `.serializeInput(data, [schema \| httpStatus], [httpStatus], [contentType])` | Serializes `data` using the specified schema or HTTP status code (`httpStatus` takes precedence if both given). Compiles a new serialization function if none exists yet. |
| `.serializer(func)` | Sets a custom serializer for the payload. By default, `.send()` JSON-serializes any value that is not `Buffer`, `stream`, `string`, `undefined`, or `Error`. A custom `'Content-Type'` header must be set when using a custom serializer. |

```js
const serialize = reply.compileSerializationSchema({
  type: 'object',
  properties: { foo: { type: 'string' } }
}, 200)
serialize({ foo: 'bar' }) // '{"foo":"bar"}'
```

```js
reply.serializeInput({ foo: 'bar' }, 200) // '{"foo":"bar"}'
```

```js
reply
  .header('Content-Type', 'application/x-protobuf')
  .serializer(protoBuf.serialize)
```

## Notes

- `getSerializationFunction`: When a `schema` is given, the oldest function still cached for that schema is returned, regardless of the `httpStatus` and `contentType` it was compiled with. The cache holds 100 functions per schema, so after that the oldest ones are evicted and a later one is returned.
- `compileSerializationSchema`: With a custom `SerializerCompiler` they are part of the cache key too, so the same `schema` compiled with different values gets its own serialization function. The default compiler ignores them and compiles each `schema` once.
- Compiled serialization functions are cached based on the schema's object reference. If a schema is mutated after compiling, the cached function will not detect the change and the previously compiled function is reused. Create a new schema object (e.g. `Object.assign({}, schema1)`) instead of mutating in place to benefit from caching correctly.
- Buffers, streams, and strings (unless a serializer is set) are already considered serialized and do not need `.serializer()` applied inside a handler.
- Source: https://raw.githubusercontent.com/fastify/fastify/v5.12.10/docs/Reference/Reply.md (tag v5.12.10, fetched 2026-12-23)
- Migration (v5 → v6): when `compileSerializationSchema` is called without `httpStatus` / `contentType`, a custom `SerializerCompiler` receives `undefined` for them instead of `null`. (v6 is a prerelease: 6.0.0-alpha.7, installed with `fastify@next`; it may change). Source: https://github.com/fastify/fastify/blob/v6.0.0-alpha.7/lib/reply.js (fetched 2026-12-23). See [migration-v6](../guides/migration-v6.md).

## Related

- [reply-send](./reply-send.md)
- [reply-methods](./reply-methods.md)

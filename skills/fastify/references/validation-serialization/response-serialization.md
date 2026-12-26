---
source: https://fastify.dev/docs/latest/Reference/Validation-and-Serialization/
---

# Response Serialization

Fastify uses [fast-json-stringify](https://www.npmjs.com/package/fast-json-stringify) to serialize a response as JSON when an output `response` schema is provided. This can drastically increase throughput and helps prevent accidental disclosure of sensitive information.

## Signature / Usage

```js
const schema = {
  response: {
    200: {
      type: 'object',
      properties: {
        value: { type: 'string' },
        otherValue: { type: 'boolean' }
      }
    }
  }
}

fastify.post('/the/url', { schema }, handler)
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `response[statusCode]` | object (JSON Schema) | Schema for a specific status code |
| `response['2xx']` | object (JSON Schema) | Shared schema for any status in the `2xx` range |
| `response.default` | object (JSON Schema) | Fallback schema for status codes without a specific entry |
| `response[statusCode].content` | object | Per-content-type response schema, keyed by MIME type (`*/*` matches any) |

### Per-content-type response schema

```js
const schema = {
  response: {
    200: {
      content: {
        'application/json': {
          schema: {
            type: 'object',
            properties: { name: { type: 'string' } }
          }
        },
        'application/vnd.v1+json': {
          schema: { type: 'array', items: { $ref: 'test' } }
        }
      }
    },
    default: {
      content: {
        // */* is match-all content-type
        '*/*': {
          schema: { type: 'object', properties: { desc: { type: 'string' } } }
        }
      }
    }
  }
}

fastify.post('/url', { schema }, handler)
```

## Notes

- The Validation-and-Serialization reference page shows a `201` "contract syntax" that lists properties directly (without `type`/`properties` wrapping) as shorthand. However, per `Guides/Migration-Guide-V5.md`, Fastify v5 requires a **full JSON Schema** (`type: 'object'` + `properties`) for response schemas as well as for `querystring`/`params`/`body` — see [Schema Basics](./schema-basics.md). Treat the bare-properties shorthand as legacy/unsupported under v5 and prefer the full-schema form shown above.
- To set a custom serializer for a specific part of the code, use `reply.serializer(...)` (see the Reply reference).
- Migration (v5 → v6): with a per-content-type `content` response schema, a response `Content-Type` that is not declared (and no `*/*` key) fails with `500` `FST_ERR_MISSING_CONTENTTYPE_SERIALIZATION_FN` instead of being serialized with `JSON.stringify`. (v6 is a prerelease: 6.0.0-rc.0, installed with `fastify@next`; it may change). Source: https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Reference/Validation-and-Serialization.md (fetched 2026-12-26). See [migration-v6](../guides/migration-v6.md).
- Migration (v5 → v6): when a route declares a response schema, a `2xx` reply other than `204` and `205` whose status code matches none of the status code, `2xx`, or `default` keys now fails with `500` `FST_ERR_MISSING_SERIALIZATION_FN` instead of being serialized with `JSON.stringify`. To send such a payload as it is, use an empty schema such as `default: {}`. (v6 is a prerelease: 6.0.0-rc.0, installed with `fastify@next`; it may change). Source: https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Reference/Validation-and-Serialization.md (fetched 2026-12-26). See [migration-v6](../guides/migration-v6.md).
- Migration (v5 → v6): response `content` keys are normalized to their lowercase essence MIME type at startup; invalid or case-equivalent duplicate keys throw `FST_ERR_SCH_CONTENT_INVALID_MEDIA_TYPE`, and `*/*` is the only supported wildcard. The `serializerOpts` factory option is replaced by `schemaController.serializerOptions`. (v6 is a prerelease: 6.0.0-rc.0, installed with `fastify@next`; it may change). Source: https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Reference/Validation-and-Serialization.md (fetched 2026-12-26). See [migration-v6](../guides/migration-v6.md).

## Related

- [Schema Basics](./schema-basics.md)
- [Validator / Serializer Compiler](./validator-serializer-compiler.md)

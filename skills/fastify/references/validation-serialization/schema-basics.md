---
source: https://fastify.dev/docs/latest/Reference/Validation-and-Serialization/
---

# Schema Basics

Fastify uses a schema-based approach with JSON Schema (Draft 7) to validate `body`, `querystring`/`query`, `params`, and `headers` on a route, and to serialize the response. Schemas are compiled into highly performant functions via Ajv (validation) and fast-json-stringify (serialization).

## Signature / Usage

```js
const schema = {
  body: bodyJsonSchema,
  querystring: queryStringJsonSchema,
  params: paramsJsonSchema,
  headers: headersJsonSchema
}

fastify.post('/the/url', { schema }, handler)
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `schema.body` | object (JSON Schema) | Validates the request body for `POST`, `PUT`, or `PATCH` |
| `schema.querystring` / `schema.query` | object (JSON Schema) | Validates the query string |
| `schema.params` | object (JSON Schema) | Validates the route parameters |
| `schema.headers` | object (JSON Schema) | Validates the request headers |

### Body Content-Type Validation

The `body` schema can differentiate validation per content type by nesting schemas under a `content` property, matched against the request's `Content-Type` header (exact essence MIME type match).

```js
fastify.post('/the/url', {
  schema: {
    body: {
      content: {
        'application/json': {
          schema: { type: 'object' }
        },
        'text/plain': {
          schema: { type: 'string' }
        }
        // Other content types will not be validated
      }
    }
  }
}, handler)
```

To reject a content type that a registered parser accepts, map it to the
[boolean schema](https://json-schema.org/draft/2020-12/json-schema-core#section-4.3.2)
`false`, which always fails validation:

```js
fastify.post('/the/url', {
  schema: {
    body: {
      content: {
        'application/json': {
          schema: { type: 'object' }
        },
        // text/plain is parsed by default: reject it with a 400 error
        'text/plain': {
          schema: false
        }
      }
    }
  }
}, handler)
```

### Header name case

Node.js exposes request header names in lowercase. Fastify normalizes header names in a `headers` schema to lowercase before compilation, so assertions written in the canonical header-name case still match the request, for example `required: ['X-Api-Key']`, `dependencies`, and a `propertyNames` deny-list that uses `enum` or `const`.

Regular-expression constraints on header names are the exception. A `patternProperties` key and a `propertyNames` `pattern` are regular expressions matched against the already-lowercased header names, and Fastify cannot safely rewrite a regular expression. Author them to match lowercase (for example `^x-debug-.*$`, not `^X-Debug-.*$`) or make them case-insensitive. A pattern written in canonical case will not match, and the assertion it guards will not apply.

Normalization applies to the schema object passed as `headers`, including one
that carries the `$id` of a schema registered with `addSchema()`, such as the
object returned by `getSchema()`. It does not reach a registered schema that the
`headers` schema references through an external `$ref` (for example
`{ $ref: 'shared-headers#' }`), because a registered schema can also be used to
validate the body, querystring, or params. Fastify emits
[`FSTSEC002`](../getting-started/warnings.md) at startup in that case. Pass the schema
object instead (for example `fastify.getSchema('shared-headers')`), or write
header names in lowercase.

Normalization also does not apply to schemas compiled at request time with
[`request.compileValidationSchema()`](../request-reply/request.md#compilevalidationschemaschema-httppart) or
[`request.validateInput()`](../request-reply/request.md#validateinputdata-schema--httppart-httppart), even when `httpPart` is
`'headers'`. These methods validate whatever data the caller passes, so Fastify
cannot assume it holds lowercased header names. Write header names in
lowercase in those schemas.

## Notes

- An external `$ref` (a schema registered with `addSchema`) in a headers schema, and a `$ref` inside `propertyNames`, are not reached by header case normalization and trigger the `FSTSEC002` / `FSTSEC003` security warnings (see `getting-started/warnings.md`). Pass the schema object (for example `fastify.getSchema(id)`), inline the schema, or write header names in lowercase.
- The lowercasing of `propertyNames` `enum` / `const` was fixed in v5.12.6 (PR #7104).
- Before v5.12.9, a header schema carrying a registered `$id` was not case-normalized ([GHSA-5qj4-j8jg-phhx](https://github.com/fastify/fastify/security/advisories/GHSA-5qj4-j8jg-phhx)).

- Validation is only attempted if the content type is `application/json`, unless the body schema uses `content` to specify validation per content type.
- When using custom content type parsers, the parsed body is validated **only** when the request content type matches a key in the schema `content` map (exact essence MIME type match); a parser registered with a broader regular expression can accept content types the `content` map does not cover, and those requests are parsed but **not validated**.
- Security: treat schema definitions as application code — validation and serialization use `new Function()`, which is unsafe with user-provided schemas.
- Security: the `$async` Ajv feature should not be used for initial validation; accessing databases during validation may lead to Denial of Service attacks. Use hooks like `preHandler` for async tasks after validation.
- Custom validators used with async `preValidation` hooks **must return** `{ error }` objects instead of throwing, to avoid unhandled promise rejections crashing the application.
- **v4 → v5**: Fastify v5 requires a **full JSON Schema** (with `type: 'object'` and `properties`) for `querystring`, `params`, `body`, and response schemas — the v4 shorthand of listing properties directly (e.g. `querystring: { name: { type: 'string' } }`) is no longer valid and must become `querystring: { type: 'object', properties: { name: { type: 'string' } } }` (per `Guides/Migration-Guide-V5.md`).
- **v4 → v5**: the `time` and `date-time` string formats now enforce a timezone. For backward-compatible behavior without a mandatory timezone, use `iso-time` / `iso-date-time` instead (per `Guides/Migration-Guide-V5.md`).
- Source: https://raw.githubusercontent.com/fastify/fastify/v5.12.10/docs/Reference/Validation-and-Serialization.md (tag v5.12.10, fetched 2026-12-23)
- Migration (v5 → v6): the keys of `body.content` are the only content types the route accepts. A request body with any other content type, including a body sent without `Content-Type`, is rejected with `415` (`FST_ERR_CTP_INVALID_MEDIA_TYPE`) before it is parsed, instead of being passed through unvalidated. A request without a body and without `Content-Type` (for example a `DELETE` or an empty `POST`) is not rejected; a `QUERY` request is the exception and is always rejected with `400` when it has no `Content-Type`. (v6 is a prerelease: 6.0.0-rc.0, installed with `fastify@next`; it may change). Source: https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Reference/Validation-and-Serialization.md (fetched 2026-12-26). See [migration-v6](../guides/migration-v6.md).
- Migration (v5 → v6): `body.content` keys are normalized to their lowercase essence MIME type; a key that is not a valid `type/subtype`, contains a wildcard, or duplicates another key's media type throws `FST_ERR_SCH_CONTENT_INVALID_MEDIA_TYPE` at startup. (v6 is a prerelease: 6.0.0-rc.0, installed with `fastify@next`; it may change). Source: https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Reference/Validation-and-Serialization.md (fetched 2026-12-26). See [migration-v6](../guides/migration-v6.md).

## Related

- [Ajv Configuration](./ajv-configuration.md)
- [Response Serialization](./response-serialization.md)
- [Fluent Schema](./fluent-schema.md)

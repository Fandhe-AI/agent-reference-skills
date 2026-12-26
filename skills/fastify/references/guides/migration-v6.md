---
source: https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Guides/Migration-Guide-V6.md, https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Reference/Server.md
---

# Migration Guide V6

Target: Fastify 6.0.0-rc.0, a **prerelease** (release candidate). It is installed with `fastify@next`, while `fastify` installs v5 (npm dist-tags checked 2026-12-26). Pre-release APIs and behavior may change before 6.0.0. The other pages of this skill describe v5.

## Signature / Usage

`schemaController.validatorOptions` in 6.0.0-rc.0, replacing the v5 top-level `ajv` option:

```js
const fastify = require('fastify')({
  schemaController: {
    validatorOptions: {
      customOptions: {
        removeAdditional: 'all' // Refer to [ajv options](https://ajv.js.org/options.html#removeadditional)
      },
      plugins: [
        require('ajv-merge-patch'),
        [require('ajv-keywords'), 'instanceof']
        // Usage: [plugin, pluginOptions] - Plugin with options
        // Usage: plugin - Plugin without options
      ],
      onCreate: (ajv) => {
        // Modify the ajv instance as you need.
        ajv.addFormat('myFormat', (data) => typeof data === 'string')
      }
    }
  }
})
```

`schemaController.serializerOptions`, replacing the v5 top-level `serializerOpts` option:

```js
const fastify = require('fastify')({
  schemaController: {
    serializerOptions: {
      rounding: 'ceil'
    }
  }
})
```

## Options / Props

| Change | v5 (5.12.10) | v6 (6.0.0-rc.0) | Source | Reference page |
| --- | --- | --- | --- | --- |
| Node.js versions | 20, 22 (v5 row of the v5.12.10 LTS page; see [lts](../getting-started/lts.md)) | 24, 26 (v6 row of the rc.0 LTS page) | [#6904](https://github.com/fastify/fastify/pull/6904) | [lts](../getting-started/lts.md) |
| `ajv` factory option | top-level `ajv` | removed (`FST_ERR_AJV_OPT_REMOVED`); use `schemaController.validatorOptions` | [#7273](https://github.com/fastify/fastify/pull/7273) | [factory-options](../server/factory-options.md) |
| `disableRequestLogging` / `requestIdLogLabel` | deprecated top-level options (`FSTDEP023` / `FSTDEP024`) | removed; pass them to `LogController`. Silently ignored in rc.0 | [#6913](https://github.com/fastify/fastify/pull/6913), [#6912](https://github.com/fastify/fastify/pull/6912) | [log-controller](../errors-logging/log-controller.md) |
| Top-level router options | deprecated (`FSTDEP022`) | warning and TypeScript types removed; rc.0 still reads them. Use `routerOptions` | [#6908](https://github.com/fastify/fastify/pull/6908) | [router-options](../server/router-options.md) |
| `allowErrorHandlerOverride` default | `true` (`FSTWRN004` on override) | `false` (`FST_ERR_ERROR_HANDLER_ALREADY_SET`) | [#6915](https://github.com/fastify/fastify/pull/6915) | [instance-handlers](../server/instance-handlers.md) |
| `addHttpMethod` on an existing method | warns `FSTDEP025` | throws `FST_ERR_ROUTE_METHOD_ALREADY_SUPPORTED` without `overrideExisting: true` | [#6909](https://github.com/fastify/fastify/pull/6909) | [instance-routing](../server/instance-routing.md) |
| Undeclared response `Content-Type` with a `content` schema | serialized without the schema | `500` `FST_ERR_MISSING_CONTENTTYPE_SERIALIZATION_FN` | [#7132](https://github.com/fastify/fastify/pull/7132) | [response-serialization](../validation-serialization/response-serialization.md) |
| Default validation errors | have a stack trace | no stack trace | [#7057](https://github.com/fastify/fastify/pull/7057) | [schema-error-handling](../validation-serialization/schema-error-handling.md) |
| Error code after start | `FST_ERR_INSTANCE_ALREADY_LISTENING` | `FST_ERR_INSTANCE_ALREADY_STARTED` | [#6098](https://github.com/fastify/fastify/pull/6098) | [fastify-error-codes](../errors-logging/fastify-error-codes.md) |
| `FST_ERR_MAX_PARAM_LENGTH` response `error` label | `Bad Request` (status 414) | `URI Too Long` (status 414) | [#7233](https://github.com/fastify/fastify/pull/7233) | [fastify-error-codes](../errors-logging/fastify-error-codes.md) |
| Custom `SerializerCompiler` without `httpStatus` / `contentType` in `compileSerializationSchema` | receives `null` | receives `undefined` | [#7001](https://github.com/fastify/fastify/pull/7001) | [reply-serialization](../request-reply/reply-serialization.md) |
| TypeScript types | `FastifyPlugin`, `FastifyLoggerInstance`, `FastifyRequestContext`, `FastifyReplyContext`, `ValidationResult`, `ResSerializerReply` | removed | [#6897](https://github.com/fastify/fastify/pull/6897), [#6906](https://github.com/fastify/fastify/pull/6906), [#6920](https://github.com/fastify/fastify/pull/6920), [#6914](https://github.com/fastify/fastify/pull/6914), [#6911](https://github.com/fastify/fastify/pull/6911) | [api-type-system](../typescript/api-type-system.md) |
| `serializerOpts` factory option | top-level `serializerOpts` | removed (`FST_ERR_SERIALIZER_OPTS_REMOVED`); use `schemaController.serializerOptions` | [#7299](https://github.com/fastify/fastify/pull/7299) | [factory-options](../server/factory-options.md) |
| Body content type not listed in `schema.body.content` | parsed, not validated | `415` `FST_ERR_CTP_INVALID_MEDIA_TYPE` | [#7095](https://github.com/fastify/fastify/pull/7095) | [schema-basics](../validation-serialization/schema-basics.md) |
| `content` schema keys | not normalized | normalized to the lowercase essence media type; unusable keys throw `FST_ERR_SCH_CONTENT_INVALID_MEDIA_TYPE` | [#7388](https://github.com/fastify/fastify/pull/7388) | [schema-basics](../validation-serialization/schema-basics.md) |
| `2xx` reply (except `204` / `205`) with no matching response schema | serialized without the schema | `500` `FST_ERR_MISSING_SERIALIZATION_FN` | [#7389](https://github.com/fastify/fastify/pull/7389) | [response-serialization](../validation-serialization/response-serialization.md) |
| `routerOptions.compile` default | `false` | `true` | [#7097](https://github.com/fastify/fastify/pull/7097) | [router-options](../server/router-options.md) |
| Default response serializer | `fast-json-stringify` 7 | `fast-json-stringify` 8 (compiler 6) | [#7394](https://github.com/fastify/fastify/pull/7394) | [response-serialization](../validation-serialization/response-serialization.md) |

## Notes

- The table lists differences between v5.12.10 and the v6.0.0-rc.0 tag. It is compiled from the docs diff, the commits and the release notes, not from the official migration guide, and is not exhaustive.
- Source: https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Reference/Server.md (tag v6.0.0-rc.0, fetched 2026-12-26)
- Source: https://github.com/fastify/fastify/releases/tag/v6.0.0-alpha.0 through v6.0.0-alpha.7 (release notes, fetched 2026-12-23) and https://github.com/fastify/fastify/releases/tag/v6.0.0-rc.0 (fetched 2026-12-26)

### Official migration guide

The text below is the official `docs/Guides/Migration-Guide-V6.md` at tag `v6.0.0-rc.0`. Source: https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Guides/Migration-Guide-V6.md (fetched 2026-12-26)

#### Breaking Changes

##### Content schema keys are normalized to their essence media type

Per-content-type schema maps (`schema.body.content` and
`schema.response[code].content`) are now normalized to their lowercase essence
media type (for example `application/json`) when route schemas are compiled.
Keys written with mixed case, media type parameters, or surrounding whitespace,
such as `Application/JSON`, `application/json; charset=utf-8`, or
` application/json `, now match the same media type as `application/json`. The
route schema object itself is left unchanged.

Previously, non-canonical keys never matched the normalized runtime media type:
body validation could be skipped, and response schemas were not applied.
Fastify now rejects keys that can never match, or that resolve to the same media
type as another key, at startup with
[`FST_ERR_SCH_CONTENT_INVALID_MEDIA_TYPE`](https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Reference/Errors.md#fst_err_sch_content_invalid_media_type):

- keys that are not a valid `type/subtype` media type;
- case-equivalent duplicate keys, such as `application/json` and
  `Application/JSON`;
- wildcard keys in `schema.body.content`, such as `*/*` or `application/*`.
  Response `content` maps still support `*/*` as a catch-all.

The `contentType` passed to custom validator and serializer compilers, and the
keys returned by `request.getValidationFunction('body')`, now use the normalized
essence media type instead of the key as written.

To migrate, use canonical lowercase essence media types as content keys, remove
duplicates and body wildcards, and update custom compilers that switch on the
`contentType` value.

```js
// v6
fastify.post('/', {
  schema: {
    body: {
      content: {
        'application/json': { schema: bodySchema }
      }
    },
    response: {
      200: {
        content: {
          'application/json': { schema: responseSchema }
        }
      }
    }
  }
})
```

See [Validation and Serialization](https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Reference/Validation-and-Serialization.md)
for details.

## Related

- [migration-v5](./migration-v5.md)
- [installation](../getting-started/installation.md)

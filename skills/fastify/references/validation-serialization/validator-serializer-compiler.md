---
source: https://fastify.dev/docs/latest/Reference/Validation-and-Serialization/
---

# Validator and Serializer Compilers

`setValidatorCompiler` and `setSerializerCompiler` let an application swap out the default Ajv / fast-json-stringify compilers for a custom implementation, or for a different validation library entirely (e.g. joi, yup).

## Signature / Usage

```js
fastify.setValidatorCompiler(({ schema, method, url, httpPart }) => {
  return ajv.compile(schema)
})

fastify.setSerializerCompiler(({ schema, method, url, httpStatus, contentType }) => {
  return data => JSON.stringify(data)
})
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `validatorCompiler({ schema, method, url, httpPart })` | function | Returns a validation function for the given schema/route part |
| `serializerCompiler({ schema, method, url, httpStatus, contentType })` | function | Returns a `data => string` serializer for the given schema/status/content type |

### Using other validation libraries (joi)

```js
const Joi = require('joi')

fastify.setValidatorCompiler(({ schema }) => {
  return (data) => {
    try {
      const { error, value } = schema.validate(data)
      if (error) {
        return { error } // Return the error, do not throw it
      }
      return { value }
    } catch (e) {
      return { error: e }
    }
  }
})

fastify.post('/the/url', {
  schema: {
    body: Joi.object().keys({
      hello: Joi.string().required()
    }).required()
  }
}, handler)
```

### Using other validation libraries (yup)

```js
const yup = require('yup')
const yupOptions = {
  strict: false,
  abortEarly: false,
  stripUnknown: true,
  recursive: true
}

fastify.post('/the/url', {
  schema: {
    body: yup.object({
      age: yup.number().integer().required()
    })
  },
  validatorCompiler: ({ schema, method, url, httpPart }) => {
    return function (data) {
      try {
        const result = schema.validateSync(data, yupOptions)
        return { value: result }
      } catch (e) {
        return { error: e }
      }
    }
  }
}, handler)
```

## Notes

- Custom validators **must return** `{ value }` on success or `{ error }` on failure — never throw — so they work correctly with both sync and async `preValidation` hooks and avoid unhandled promise rejections.
- The `{ value, error }` result convention applies to **synchronous** validator compilers only. An **asynchronous** validator (a compiler that returns a promise, including an Ajv `$async` schema) is treated as pass/fail only: its resolved value is not unwrapped as `{ value, error }`. An async validator must signal failure by rejecting (throwing) and cannot coerce the request part through a resolved `value`. This prevents a payload carrying `value` or `error` keys from replacing the request part or injecting a validation error (per the `[!IMPORTANT]` block in `Validation-and-Serialization.md` v5.12.10).
- All validation errors have a `.statusCode` property set to `400`, which the default error handler uses to set the response status.
- Fastify's error messages (via `schemaErrorFormatter`) are tuned for `ajv`; using a different validation library may produce odd or incomplete messages unless the compiler's errors mimic `ajv`'s shape, or a custom `errorHandler` is used (see Schema Error Handling).
- For per-`httpPart` Ajv customization (`schemaController` / bucket), see [Ajv Configuration](./ajv-configuration.md) and the Server reference's schema controller section (same skill, `server` category).
- Community plugins integrating alternative JSON Schema validators are listed on the official [Ecosystem](https://fastify.dev/docs/latest/Guides/Ecosystem/) page.
- Migration (v5 → v6): the `contentType` passed to custom validator and serializer compilers is the normalized essence media type, not the schema key as written. A custom serializer factory receives `schemaController.serializerOptions` as its second argument. (v6 is a prerelease: 6.0.0-rc.0, installed with `fastify@next`; it may change). Source: https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Guides/Migration-Guide-V6.md and https://github.com/fastify/fastify/blob/v6.0.0-rc.0/docs/Reference/Server.md (fetched 2026-12-26). See [migration-v6](../guides/migration-v6.md).

## Related

- [Ajv Configuration](./ajv-configuration.md)
- [Schema Error Handling](./schema-error-handling.md)
- [Response Serialization](./response-serialization.md)

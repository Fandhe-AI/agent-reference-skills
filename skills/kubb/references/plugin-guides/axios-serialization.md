# plugin-axios: Serialization

The generated client encodes parameters with the OpenAPI `style` / `explode` and encodes / decodes bodies by media type. Each generated operation keeps its parameter styles and content types, so no extra configuration is usually needed.

## Signature / Usage

### Parameter styles

A parameter without `style` / `explode` in the spec uses the default for its location.

The default for query parameters is `form` style. Arrays expand to repeated keys unless the spec says otherwise, and `spaceDelimited` / `pipeDelimited` / `deepObject` change how arrays and objects are folded.

For a query parameter named `id`:

| Style            | `explode` | Input            | Sent             |
| ---------------- | --------- | ---------------- | ---------------- |
| `form` (default) | `true`    | `[3, 4, 5]`      | `id=3&id=4&id=5` |
| `form`           | `false`   | `[3, 4, 5]`      | `id=3,4,5`       |
| `form` (default) | `true`    | `{ a: 1, b: 2 }` | `a=1&b=2`        |
| `spaceDelimited` | `false`   | `[3, 4, 5]`      | `id=3%204%205`   |
| `pipeDelimited`  | `false`   | `[3, 4, 5]`      | `id=3%7C4%7C5`   |
| `deepObject`     | n/a       | `{ a: 1 }`       | `id%5Ba%5D=1`    |

`spaceDelimited` and `pipeDelimited` default to `explode: false`. Spaces inside values are sent as `%20`. With `explode: true`, `spaceDelimited` / `pipeDelimited` go back to repeated keys like `form`. With `allowReserved`, reserved characters stay as they are except `#` / `&` / `+`.

The default for path parameters is `simple` style (the value as is). `label` prefixes `.` and `matrix` prefixes a `;name=` segment. The results below are the serialized segments for a parameter named `id`.

| Style              | `explode` | Input            | Sent              |
| ------------------ | --------- | ---------------- | ----------------- |
| `simple` (default) | `false`   | `[3, 4, 5]`      | `3,4,5`           |
| `label`            | `true`    | `[3, 4, 5]`      | `.3.4.5`          |
| `matrix`           | `true`    | `[3, 4, 5]`      | `;id=3;id=4;id=5` |
| `simple` (default) | `false`   | `{ x: 1, y: 2 }` | `x,1,y,2`         |

Header parameters use `simple` style, and only `explode` can be changed. Values are sent as they are:

| `explode`         | Input                           | Sent                   |
| ----------------- | ------------------------------- | ---------------------- |
| `false` (default) | `'X-Ids': [3, 4]`               | `X-Ids: 3,4`           |
| `false` (default) | `'X-Filter': { role: 'admin' }` | `X-Filter: role,admin` |
| `true`            | `'X-Filter': { role: 'admin' }` | `X-Filter: role=admin` |

Cookie parameters use `form` style or the OpenAPI 3.2 `cookie` style, and are joined into a single `Cookie` header:

| Style            | `explode` | Input                             | Sent                   |
| ---------------- | --------- | --------------------------------- | ---------------------- |
| `form` (default) | `false`   | `{ session: 'abc', ids: [1, 2] }` | `session=abc; ids=1,2` |
| `form`           | `true`    | `{ ids: [1, 2] }`                 | `ids=1; ids=2`         |
| `cookie`         | `true`    | `{ ids: [1, 2] }`                 | `ids=1; ids=2`         |

`form` percent-encodes values. `cookie` sends them as they are, and a value that cannot be sent (such as one containing `;`) throws a `TypeError`.

### Override parameter serialization

To replace a default, override the client's `serializer.query` or `serializer.path`. Functions you omit keep the default:

```typescript
import { client } from './gen/.kubb/client'
import qs from 'qs'

client.setConfig({
  serializer: {
    query: (params) => qs.stringify(params, { arrayFormat: 'brackets' }),
  },
})
```

A serializer set this way runs for all calls. Pass `serializer` to a single call to override only that request.

Kubb writes the serializers the spec needs to `.kubb/serializers/` and lists them in `.kubb/config.ts`. `.kubb/client.ts` passes them to `setConfig`. The core itself has no serializers.

| Key in `serializer` | File                                                                                 | Written for                    |
| ------------------- | ------------------------------------------------------------------------------------ | ------------------------------ |
| `query`             | `query.ts`, or `queryStyles.ts` for a spec with a styled query parameter             | every spec                     |
| `path`              | `path.ts`, plus `pathStyles.ts` for a spec with a `label` or `matrix` path parameter | every spec                     |
| `header`            | `headers.ts`                                                                         | a spec with a header parameter |
| `cookie`            | `cookies.ts`                                                                         | a spec with a cookie parameter |

A call that needs a serializer the spec did not register throws a `TypeError` naming the key, such as `serializer.cookie`. To send such a call, set it on the client. Without `serializer.header`, array or object header values are sent as JSON.

### Built-in media types

| Keys                                                                                     | Encodes                                           | Decodes                                    |
| ---------------------------------------------------------------------------------------- | ------------------------------------------------- | ------------------------------------------ |
| `application/json`, `application/*+json`, `text/json`                                    | JSON                                              | JSON                                       |
| `text/*`                                                                                 | a string                                          | text                                       |
| `multipart/form-data`, `application/x-www-form-urlencoded`                               | `FormData` or `URLSearchParams` from an object    | `FormData`                                 |
| `application/octet-stream`, `application/pdf`, `image/*`, `audio/*`, `video/*`           | a `Blob` as is                                    | `Blob`                                     |
| `text/event-stream`, `application/jsonl`, `application/x-ndjson`, `application/json-seq` |                                                   | text, or item by item with `client.stream` |
| `*/*`                                                                                    | JSON for objects, strings and binary bodies as is | JSON, or text when the body is not JSON    |

`.kubb/client.ts` registers form media types only when the document has a body of that type, and stream media types only for streams. `multipartFormData` is in `.kubb/mediaTypes/formData.ts` and `urlencoded` in `.kubb/mediaTypes/urlencoded.ts`. Stream media types are `streamMediaTypes` in `.kubb/sse.ts`.

Keys can be patterns. The runtime lowercases the type and drops parameters, then tries an exact match, a suffix such as `application/*+json`, a wildcard such as `text/*`, and `*/*`, in that order. Write your own keys in lowercase.

### Encode request bodies

When an operation declares only one request content type, Kubb sets it on the generated function, so you pass only the body. For an operation that accepts several, specify `contentType` on the call. A body without a content type is sent as `application/json` unless it is already encoded.

Encoded bodies (`FormData` / `URLSearchParams` / `Blob` / `ArrayBuffer` / typed arrays / streams / string) pass through unchanged under any built-in media type. A string under a JSON media type is JSON-encoded.

XML / YAML / CSV media types have no built-in handler, and sending an object under them throws a `TypeError`. Pass an already encoded body as a string, or register a media type. The generated body type is a schema such as `Pet`, so a string body needs a cast: `body: xml as unknown as AddPetBodyXml`.

### Add a media type

Register a handler per media type with `mediaTypes`. `encode` receives a context with the body and the full `contentType` and returns a body axios can send. `decode` receives the `Response`, so binary formats can read the bytes:

```typescript
import { client } from './gen/.kubb/client'
import { XMLBuilder, XMLParser } from 'fast-xml-parser'

client.setConfig({
  mediaTypes: {
    'application/xml': {
      encode: (body) => new XMLBuilder().build(body),
      decode: async (response) => new XMLParser().parse(await response.text()),
    },
  },
})
```

Handlers are merged per key in this order: built-ins, earlier `setConfig` calls, then the client side when passed to a single call. Even an entry with only `decode` still encodes through the next match, such as `*/*`.

Streaming formats add `stream` and read the 2xx body item by item. The runtime validates each item:

```typescript
client.setConfig({
  mediaTypes: {
    'multipart/mixed': { stream: (body, { contentType }) => readParts(body, boundaryOf(contentType)) },
  },
})
```

### Decode responses

For each response `Content-Type`, the runtime decodes the body after axios has read it as bytes. A native axios response interceptor on `getAxiosInstance()` sees those bytes, so use `client.interceptors.response` to see the decoded body. The media type is in the result's `contentType`, and for an operation that returns several, `switch (result.contentType)` narrows `data`.

- A 2xx response without `Content-Type` is decoded as the media type the call requested with `contentType.response`, then as `*/*`
- 204 / 205 / 304 responses, `HEAD` requests and empty bodies give `data: undefined`
- Invalid JSON under a JSON media type throws `ValidationError` (formerly `ParseError`). Catch it, or register a lenient `application/json` handler

To skip the lookup for one call, set `parseAs` to `'json'` / `'text'` / `'blob'` / `'arrayBuffer'` / `'stream'`. It applies only to 2xx bodies. For an operation whose success content is binary only, Kubb sets `parseAs: 'blob'`:

```typescript
const { data } = await getReport({ path: { id: '123' }, parseAs: 'text' })
```

Generated types follow the return values of the built-in media types. A response read as text, such as `application/xml` / `application/yaml` / `text/csv`, is typed `string` even if the document gives an object schema. A vendor type such as `application/vnd.github.object` parses a JSON body, so it keeps the schema type. A registered media type changes the value but not its type, so narrow or cast `data`:

```typescript
const result = await getPetById({ path: { petId: 1 }, contentType: { response: 'application/xml' } })
if (result.contentType === 'application/xml') {
  const pet = result.data as unknown as Pet
}
```

[Server-sent events](https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/server-sent-events) covers stream media types and `client.stream`.

### Validate responses

Enable `validator` on the client plugin and register `pluginZod` in the same config. It is disabled by default:

```typescript
import { pluginAxios } from '@kubb/plugin-axios'

pluginAxios({ validator: 'zod' })
```

To set it per direction:

```typescript
pluginAxios({ validator: { request: 'zod', response: 'zod' } })
```

`'zod'` validates success response bodies and error bodies. `request` validates the request body before sending. Kubb passes the matching schema to each generated call, and the runtime parses the decoded body with it. A mismatch throws `ValidationError` carrying the schema's `issues`.

## Notes

- For a `FormData` body, the runtime removes the `Content-Type` header, and the transport sets it with the multipart boundary
- The examples set [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) on the adapter, so `int64` ids such as `petId` become `number`. The default is `bigint`, and calls then pass `1n`
- With the adapter default `integerType: 'bigint'`, a `format: int64` field is typed `bigint`, but `JSON.parse` returns a `number`. Set `integerType: 'number'` on `adapterOas`, or enable `validator: 'zod'`, which converts the field to `bigint`. Either way `JSON.parse` loses precision above `Number.MAX_SAFE_INTEGER`, so declare exact 64-bit ids as strings in the document
- `mediaTypes` / `parseAs` can also be passed per call
- Default content types: when neither the call nor the response gives a content type, the generated call sends the first request content type the operation declares, and a 2xx response without `Content-Type` is decoded as the call's `contentType.response`, then `*/*`
- A `bigint` request body is sent as a JSON number. A value outside the safe integer range throws a `TypeError` instead of losing precision. To send it another way, register a media type
- Parameter validation: when `validator` checks `params`, the call sends the values returned by `<operation>PathSchema` / `QuerySchema` / `HeadersSchema` / `CookiesSchema`. Codec params such as `Date` become their wire form, path / query keys the spec does not declare (such as cache busters) are removed, undeclared headers pass through, declared headers match case-insensitively, and client-level `headers` are also checked but `auth` values are not. Combine codecs with `pluginZod({ inferred: 'codec' })`
- Error body validation: with `validator` enabled, a non-2xx body is checked against the schema for that status, then a range such as `5xx`, then `default`, and stays unchecked if nothing matches. An error body that does not match the schema throws `ValidationError` instead of `ResponseError`
- XML / YAML / CSV have no built-in encoder, so sending an object under those media types throws a `TypeError`. Pass an encoded string cast to the body type (`body: xml as unknown as AddPetBodyXml`) or add a media type. These responses are typed `string` even for an object schema
- For `parseAs: 'stream'`, see the server-sent events page
- Migration (5.x → 6.0): `codecs` is now `mediaTypes`, `serialize` is now `encode`, and `deserialize` is now `decode` (receiving the `Response`; read the body yourself with `await response.text()`); `serializer.body` is removed (move a custom body serializer into a `mediaTypes` entry); `responseType` on a call is replaced by `parseAs`; `defaultQuerySerializer` / `defaultPathSerializer` / `applyHeaderStyles` are now `serializeQuery` / `serializePath` / `serializeHeaders`, `serializer.header` and `serializer.cookie` are new keys, and `setConfig({ serializer })` merges per key; `formMediaTypes` is gone (form media types live in `.kubb/mediaTypes/`) (6.0.0 CHANGELOG and migrate-to-v6)
- Migration (5.x → 6.0): behavior changes that compile without errors — an object query parameter without a `style` goes out as `name=odie&age=3` rather than `filter[name]=odie` (set `style: deepObject` to keep brackets), an array or object header without a `style` goes out as `X-Ids: 3,4` rather than JSON, a space in a query value goes out as `%20` rather than `+`, `spaceDelimited` / `pipeDelimited` default `explode` to `false`, a `style: cookie` parameter goes out without percent-encoding (a value it cannot send, such as one containing `;`, throws a `TypeError`), `body: null` goes out as the JSON document `null`, and an empty body is `undefined` for every media type including text (migrate-to-v6, Behavior changes)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/serialization (`@kubb/plugin-axios@6.8.4`, `packages/plugin-axios/docs/guides/serialization.md` at tag `@kubb/plugin-axios@6.8.4` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10)

## Related

- [axios-server-sent-events](./axios-server-sent-events.md)
- [axios-calling-operations](./axios-calling-operations.md)
- [axios-error-handling](./axios-error-handling.md)
- [fetch-serialization](./fetch-serialization.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)

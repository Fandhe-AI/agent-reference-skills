# plugin-axios: Serialization

## Signature / Usage

Configure how the generated Axios client serializes OpenAPI parameters and encodes request and response bodies by media type. Each generated call carries its parameter styles and content types, so most specs need no setup.

### Parameter styles

A parameter without `style` or `explode` uses its location's default. Query and path examples use a parameter named `id`:

| Location | Style              | `explode`         | Input                             | Sent                   |
| -------- | ------------------ | ----------------- | --------------------------------- | ---------------------- |
| Query    | `form` (default)   | `true`            | `[3, 4, 5]`                       | `id=3&id=4&id=5`       |
| Query    | `form`             | `false`           | `[3, 4, 5]`                       | `id=3,4,5`             |
| Query    | `form` (default)   | `true`            | `{ a: 1, b: 2 }`                  | `a=1&b=2`              |
| Query    | `spaceDelimited`   | `false`           | `[3, 4, 5]`                       | `id=3%204%205`         |
| Query    | `pipeDelimited`    | `false`           | `[3, 4, 5]`                       | `id=3%7C4%7C5`         |
| Query    | `deepObject`       | n/a               | `{ a: 1 }`                        | `id%5Ba%5D=1`          |
| Path     | `simple` (default) | `false`           | `[3, 4, 5]`                       | `3,4,5`                |
| Path     | `simple` (default) | `false`           | `{ x: 1, y: 2 }`                  | `x,1,y,2`              |
| Path     | `label`            | `true`            | `[3, 4, 5]`                       | `.3.4.5`               |
| Path     | `matrix`           | `true`            | `[3, 4, 5]`                       | `;id=3;id=4;id=5`      |
| Header   | `simple`           | `false` (default) | `'X-Ids': [3, 4]`                 | `X-Ids: 3,4`           |
| Header   | `simple`           | `false` (default) | `'X-Filter': { role: 'admin' }`   | `X-Filter: role,admin` |
| Header   | `simple`           | `true`            | `'X-Filter': { role: 'admin' }`   | `X-Filter: role=admin` |
| Cookie   | `form` (default)   | `false`           | `{ session: 'abc', ids: [1, 2] }` | `session=abc; ids=1,2` |
| Cookie   | `form`             | `true`            | `{ ids: [1, 2] }`                 | `ids=1; ids=2`         |
| Cookie   | `cookie`           | `true`            | `{ ids: [1, 2] }`                 | `ids=1; ids=2`         |

- Query: `spaceDelimited` and `pipeDelimited` default `explode` to `false`, and with `explode: true` repeat the key like `form`. A space in a value goes out as `%20`. With `allowReserved`, reserved characters stay as they are, except `#`, `&`, and `+`.
- Header: values go out as they are.
- Cookie: all cookies join one `Cookie` header. `form` percent-encodes values. The OpenAPI 3.2 `cookie` style sends values as they are, and one it cannot send, such as one with `;`, throws a `TypeError`.

### Override parameter serialization

Set `query`, `path`, `header`, or `cookie` in `serializer` to replace that serializer, on the client or on one call. Other keys keep theirs:

```typescript
import qs from 'qs'
import { client } from './gen/.kubb/client'

client.setConfig({
  serializer: { query: (params) => qs.stringify(params, { arrayFormat: 'brackets' }) },
})
```

Kubb writes the default serializers to `.kubb/serializers/`:

| Key      | File                                                    | Written for               |
| -------- | ------------------------------------------------------- | ------------------------- |
| `query`  | `query.ts`, or `queryStyles.ts` for styled params       | every spec                |
| `path`   | `path.ts`, plus `pathStyles.ts` for `label` or `matrix` | every spec                |
| `header` | `headers.ts`                                            | a spec with header params |
| `cookie` | `cookies.ts`                                            | a spec with cookie params |

A call that needs an unregistered serializer throws a `TypeError` that names it, such as `serializer.cookie`. Without `serializer.header`, an array or object header value goes out as JSON.

### Built-in media types

| Keys                                                                                     | Encodes                                           | Decodes                                                                                                                                           |
| ---------------------------------------------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `application/json`, `application/*+json`, `text/json`                                    | JSON                                              | JSON                                                                                                                                              |
| `text/*`                                                                                 | a string as is                                    | text                                                                                                                                              |
| `multipart/form-data`, `application/x-www-form-urlencoded`                               | `FormData` or `URLSearchParams` from an object    | `FormData`                                                                                                                                        |
| `application/octet-stream`, `application/pdf`, `image/*`, `audio/*`, `video/*`           | a `Blob` as is                                    | `Blob`                                                                                                                                            |
| `text/event-stream`, `application/jsonl`, `application/x-ndjson`, `application/json-seq` |                                                   | text, or item by item with [`client.stream`](./axios-server-sent-events.md#stream-with-the-client) |
| `*/*`                                                                                    | JSON for objects, strings and binary bodies as is | JSON, or text when the body is not JSON                                                                                                           |

The runtime matches the lower-cased type without its parameters: the exact type, then a suffix such as `application/*+json`, then a wildcard such as `text/*`, then `*/*`. Write your own keys in lower case.

`.kubb/config.ts` registers the form types only when the spec has a form body, and the stream types only when an operation streams. To send a type the spec does not declare, [add a media type](#add-a-media-type).

### Encode request bodies

A generated call sends the first request content type the operation declares. Set `contentType` on the call to pick another. A body without a content type goes out as `application/json`, unless it is already encoded.

- An encoded body goes out as is: `FormData`, `URLSearchParams`, `Blob`, `ArrayBuffer`, typed arrays, streams, and strings. Under a JSON media type, a string is JSON-encoded.
- For a `FormData` body, the runtime removes `Content-Type`, so the transport sets it with the multipart boundary.
- XML, YAML, and CSV have no built-in encoder, so an object under one throws a `TypeError`. Pass the encoded string, cast to the body type (`body: xml as unknown as AddPetBodyXml`), or add a media type.
- A web `ReadableStream` body goes through the axios fetch adapter, because the http and XHR adapters cannot send one. An `options.adapter` on the call is always kept, and one on `getAxiosInstance()` is kept unless it equals axios's default adapter list.
- A `bigint` goes out as a JSON number. A value outside the safe-integer range throws a `TypeError` instead of losing precision, so register a media type to send it another way.

### Add a media type

Register a handler under its media type in `mediaTypes`. `encode` gets the body and a context with the full `contentType`, and returns a body axios can send. `decode` gets the `Response`, so a binary format can read bytes:

```typescript
import { XMLBuilder, XMLParser } from 'fast-xml-parser'
import { client } from './gen/.kubb/client'

client.setConfig({
  mediaTypes: {
    'application/xml': {
      encode: (body) => new XMLBuilder().build(body),
      decode: async (response) => new XMLParser().parse(await response.text()),
    },
  },
})
```

A handler replaces the entry under the same key, in the built-ins, earlier `setConfig` calls, or, on one call, the client's. An entry with only `decode` still encodes through the next match, such as `*/*`.

A streaming format adds `stream`, which reads a 2xx body item by item. The runtime validates each item:

```typescript
client.setConfig({
  mediaTypes: { 'multipart/mixed': { stream: (body, { contentType }) => readParts(body, boundaryOf(contentType)) } },
})
```

### Decode responses

Axios reads every body as bytes, so native axios response interceptors see bytes. Use `client.interceptors.response` for the decoded body. The runtime decodes each body by the response `Content-Type`. A 2xx body without one decodes as the call's `contentType.response`, then `*/*`. A check on `result.contentType` narrows `data`.

| Response                                             | `data`                                                                                  |
| ---------------------------------------------------- | --------------------------------------------------------------------------------------- |
| 204, 205, or 304, a `HEAD` request, or an empty body | `undefined`                                                                             |
| Invalid JSON under a JSON media type                 | Throws a `ValidationError`. Catch it, or register a lenient `application/json` handler. |
| 2xx with `parseAs` set on the call                   | Read as `'json'`, `'text'`, `'blob'`, `'arrayBuffer'`, or `'stream'`.                   |
| Every success content type is binary                 | A `Blob`, because Kubb sets `parseAs: 'blob'`.                                          |

A vendor type such as `application/vnd.github.object` keeps its schema type. XML, YAML, and CSV responses are typed `string`, even with an object schema. A media type you register changes the value but not the type, so cast `data`:

```typescript
if (result.contentType === 'application/xml') {
  const pet = result.data as unknown as Pet
}
```

> [!NOTE]
> With the adapter's default [`integerType: 'bigint'`](../adapters/adapter-oas.md#integertype), an `int64` field is typed `bigint`, but `JSON.parse` returns a `number`. Set `integerType: 'number'`, or turn on [`validator: 'zod'`](../plugins/plugin-axios.md#validator), which converts the field. `JSON.parse` loses precision above `Number.MAX_SAFE_INTEGER` either way, so declare an exact 64-bit ID as a string.

## Notes

- Migration (5.x → 6.0): `codecs` is now `mediaTypes`, `serialize` is now `encode`, and `deserialize` is now `decode` (receiving the `Response`; read the body yourself with `await response.text()`); `serializer.body` is removed (move a custom body serializer into a `mediaTypes` entry); `responseType` on a call is replaced by `parseAs`; `defaultQuerySerializer` / `defaultPathSerializer` / `applyHeaderStyles` are now `serializeQuery` / `serializePath` / `serializeHeaders`, `serializer.header` and `serializer.cookie` are new keys, and `setConfig({ serializer })` merges per key; `formMediaTypes` is gone (form media types live in `.kubb/mediaTypes/`) (6.0.0 CHANGELOG and migrate-to-v6)
- Migration (5.x → 6.0): behavior changes that compile without errors — an object query parameter without a `style` goes out as `name=odie&age=3` rather than `filter[name]=odie` (set `style: deepObject` to keep brackets), an array or object header without a `style` goes out as `X-Ids: 3,4` rather than JSON, a space in a query value goes out as `%20` rather than `+`, `spaceDelimited` / `pipeDelimited` default `explode` to `false`, a `style: cookie` parameter goes out without percent-encoding (a value it cannot send, such as one containing `;`, throws a `TypeError`), `body: null` goes out as the JSON document `null`, and an empty body is `undefined` for every media type including text (migrate-to-v6, Behavior changes)
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: For a `FormData` body, the runtime removes the `Content-Type` header, and the transport sets it with the multipart boundary
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: With the adapter default `integerType: 'bigint'`, a `format: int64` field is typed `bigint`, but `JSON.parse` returns a `number`. Set `integerType: 'number'` on `adapterOas`, or enable `validator: 'zod'`, which converts the field to `bigint`. Either way `JSON.parse` loses precision above `Number.MAX_SAFE_INTEGER`, so declare exact 64-bit ids as strings in the document
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: `mediaTypes` / `parseAs` can also be passed per call
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: Default content types: when neither the call nor the response gives a content type, the generated call sends the first request content type the operation declares, and a 2xx response without `Content-Type` is decoded as the call's `contentType.response`, then `*/*`
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: A `bigint` request body is sent as a JSON number. A value outside the safe integer range throws a `TypeError` instead of losing precision. To send it another way, register a media type
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: Parameter validation: when `validator` checks `params`, the call sends the values returned by `<operation>PathSchema` / `QuerySchema` / `HeadersSchema` / `CookiesSchema`. Codec params such as `Date` become their wire form, path / query keys the spec does not declare (such as cache busters) are removed, undeclared headers pass through, declared headers match case-insensitively, and client-level `headers` are also checked but `auth` values are not. Combine codecs with `pluginZod({ inferred: 'codec' })`
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: Error body validation: with `validator` enabled, a non-2xx body is checked against the schema for that status, then a range such as `5xx`, then `default`, and stays unchecked if nothing matches. An error body that does not match the schema throws `ValidationError` instead of `ResponseError`
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: XML / YAML / CSV have no built-in encoder, so sending an object under those media types throws a `TypeError`. Pass an encoded string cast to the body type (`body: xml as unknown as AddPetBodyXml`) or add a media type. These responses are typed `string` even for an object schema
- Carried over from the previous revision of this page (`@kubb/plugin-axios@6.8.4`), not re-checked against the current docs: For `parseAs: 'stream'`, see the server-sent events page
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/serialization (`packages/plugin-axios/docs/guides/serialization.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)

## Related

- [axios-server-sent-events](./axios-server-sent-events.md)
- [axios-calling-operations](./axios-calling-operations.md)
- [axios-error-handling](./axios-error-handling.md)
- [fetch-serialization](./fetch-serialization.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)

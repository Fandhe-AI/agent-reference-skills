# plugin-fetch: Serialization

Configure how the generated Fetch client serializes OpenAPI parameters and encodes request and response bodies by media type.

## Signature / Usage

Each generated call carries its parameter styles and content types, so most specs need no setup.

### Parameter styles

A parameter without `style` or `explode` in the spec uses its location's default.

#### Query

For a query parameter named `id`:

| Style            | `explode` | Input            | Sent             |
| ---------------- | --------- | ---------------- | ---------------- |
| `form` (default) | `true`    | `[3, 4, 5]`      | `id=3&id=4&id=5` |
| `form`           | `false`   | `[3, 4, 5]`      | `id=3,4,5`       |
| `form` (default) | `true`    | `{ a: 1, b: 2 }` | `a=1&b=2`        |
| `spaceDelimited` | `false`   | `[3, 4, 5]`      | `id=3%204%205`   |
| `pipeDelimited`  | `false`   | `[3, 4, 5]`      | `id=3%7C4%7C5`   |
| `deepObject`     | n/a       | `{ a: 1 }`       | `id%5Ba%5D=1`    |

`spaceDelimited` and `pipeDelimited` default `explode` to `false`. A space in a value goes out as `%20`.

#### Path

For a path parameter named `id`, the segment that replaces `{id}`:

| Style              | `explode` | Input            | Sent              |
| ------------------ | --------- | ---------------- | ----------------- |
| `simple` (default) | `false`   | `[3, 4, 5]`      | `3,4,5`           |
| `simple` (default) | `false`   | `{ x: 1, y: 2 }` | `x,1,y,2`         |
| `label`            | `true`    | `[3, 4, 5]`      | `.3.4.5`          |
| `matrix`           | `true`    | `[3, 4, 5]`      | `;id=3;id=4;id=5` |

#### Header

Headers use the `simple` style, and only `explode` varies. Values go out as they are.

| `explode`         | Input                           | Sent                   |
| ----------------- | ------------------------------- | ---------------------- |
| `false` (default) | `'X-Ids': [3, 4]`               | `X-Ids: 3,4`           |
| `false` (default) | `'X-Filter': { role: 'admin' }` | `X-Filter: role,admin` |
| `true`            | `'X-Filter': { role: 'admin' }` | `X-Filter: role=admin` |

#### Cookie

Cookies use the `form` style, or the OpenAPI 3.2 `cookie` style, joined into one `Cookie` header.

| Style            | `explode` | Input                             | Sent                   |
| ---------------- | --------- | --------------------------------- | ---------------------- |
| `form` (default) | `false`   | `{ session: 'abc', ids: [1, 2] }` | `session=abc; ids=1,2` |
| `form`           | `true`    | `{ ids: [1, 2] }`                 | `ids=1; ids=2`         |
| `cookie`         | `true`    | `{ ids: [1, 2] }`                 | `ids=1; ids=2`         |

`form` percent-encodes values. `cookie` sends them as they are, and a value it cannot send, such as one with `;`, throws a `TypeError`.

See also [Delimited styles and allowReserved](#delimited-styles-and-allowreserved).

### Override parameter serialization

Set `query`, `path`, `header`, or `cookie` in `serializer` to replace that serializer, on the client or on one call. Other keys keep theirs:

```typescript
import qs from 'qs'
import { client } from './gen/.kubb/client'

client.setConfig({
  serializer: { query: (params) => qs.stringify(params, { arrayFormat: 'brackets' }) },
})
```

[Serializer files](#serializer-files) lists the file Kubb writes for each key.

### Built-in media types

| Keys                                                                                     | Encodes                                           | Decodes                                                                                                                                           |
| ---------------------------------------------------------------------------------------- | ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `application/json`, `application/*+json`, `text/json`                                    | JSON                                              | JSON                                                                                                                                              |
| `text/*`                                                                                 | a string as is                                    | text                                                                                                                                              |
| `multipart/form-data`, `application/x-www-form-urlencoded`                               | `FormData` or `URLSearchParams` from an object    | `FormData`                                                                                                                                        |
| `application/octet-stream`, `application/pdf`, `image/*`, `audio/*`, `video/*`           | a `Blob` as is                                    | `Blob`                                                                                                                                            |
| `text/event-stream`, `application/jsonl`, `application/x-ndjson`, `application/json-seq` |                                                   | text, or item by item with [`client.stream`](./fetch-server-sent-events.md) |
| `*/*`                                                                                    | JSON for objects, strings and binary bodies as is | JSON, or text when the body is not JSON                                                                                                           |

The runtime matches the lower-cased type without its parameters: the exact type, then a suffix such as `application/*+json`, then a wildcard such as `text/*`, then `*/*`. Write your own keys in lower case.

### Encode request bodies

To pick a request content type, set `contentType` on the call. A body without a content type goes out as `application/json`, unless it is already encoded.

- Every built-in media type sends an encoded body as is: `FormData`, `URLSearchParams`, `Blob`, `ArrayBuffer`, typed arrays, streams, and strings. Under a JSON media type, a string is JSON-encoded.
- For a `FormData` body, the runtime removes `Content-Type`, so the transport sets it with the multipart boundary.
- XML, YAML, and CSV have no built-in encoder, so an object under one throws a `TypeError`. Pass the encoded string, cast to the body type (`body: xml as unknown as AddPetBodyXml`), or add a media type.

See also [Default content types](#default-content-types) and [`bigint` request bodies](#bigint-request-bodies).

### Add a media type

Register a handler under its media type in `mediaTypes`. `encode` gets the body and a context with the full `contentType`, and returns what `fetch` can send. `decode` gets the `Response`, so a binary format can read bytes:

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

For how handlers combine, see [Media type merge order](#media-type-merge-order). A streaming format adds `stream`, which reads a 2xx body item by item. The runtime validates each item:

```typescript
client.setConfig({
  mediaTypes: { 'multipart/mixed': { stream: (body, { contentType }) => readParts(body, boundaryOf(contentType)) } },
})
```

### Decode responses

The runtime decodes each body by the response `Content-Type`. A `switch (result.contentType)` narrows `data` for an operation that returns several media types.

| Response                                             | `data`                                                                                  |
| ---------------------------------------------------- | --------------------------------------------------------------------------------------- |
| 204, 205, or 304, a `HEAD` request, or an empty body | `undefined`                                                                             |
| Invalid JSON under a JSON media type                 | Throws a `ValidationError`. Catch it, or register a lenient `application/json` handler. |
| 2xx with `parseAs` set on the call                   | Read as `'json'`, `'text'`, `'blob'`, `'arrayBuffer'`, or `'stream'`.                   |

See also [Default content types](#default-content-types) and [Binary and vendor responses](#binary-and-vendor-responses).

XML, YAML, and CSV responses are typed `string`, even with an object schema. A media type you register changes the value but not the type, so cast `data`:

```typescript
const result = await getPetById({ path: { petId: 1 }, contentType: { response: 'application/xml' } })
if (result.contentType === 'application/xml') {
  const pet = result.data as unknown as Pet
}
```

> [!NOTE]
> With the adapter's default [`integerType: 'bigint'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype), an `int64` field is typed `bigint`, but `JSON.parse` returns a `number`. Set `integerType: 'number'`, or turn on [`validator: 'zod'`](https://kubb.dev/extensions/kubb-labs/plugin-fetch/options#validator), which converts the field. `JSON.parse` loses precision above `Number.MAX_SAFE_INTEGER` either way, so declare an exact 64-bit ID as a string.

### Less common cases

#### Delimited styles and allowReserved

For a [query parameter](#parameter-styles):

- With `explode: true`, `spaceDelimited` and `pipeDelimited` repeat the key, like `form`.
- With `allowReserved`, reserved characters stay as they are, except `#`, `&`, and `+`.

#### Serializer files

Kubb writes these files to `.kubb/serializers/` and registers them in `.kubb/config.ts`:

| Key in `serializer` | File                                                           | Written for                    |
| ------------------- | -------------------------------------------------------------- | ------------------------------ |
| `query`             | `query.ts`, or `queryStyles.ts` with a styled query parameter  | every spec                     |
| `path`              | `path.ts`, plus `pathStyles.ts` with a `label` or `matrix` one | every spec                     |
| `header`            | `headers.ts`                                                   | a spec with a header parameter |
| `cookie`            | `cookies.ts`                                                   | a spec with a cookie parameter |

A call that needs an unregistered serializer throws a `TypeError` that names it, such as `serializer.cookie`. Without `serializer.header`, an array or object header value goes out as JSON.

#### Form and stream media types

`.kubb/config.ts` registers the form and stream types from [Built-in media types](#built-in-media-types) only when the spec uses them. `.kubb/client.ts` passes that config to `setConfig`.

- A form type, from `.kubb/mediaTypes/formData.ts` or `.kubb/mediaTypes/urlencoded.ts`, needs a body of that type.
- The stream types, `streamMediaTypes` from `.kubb/sse.ts`, need an operation that streams.

To send a type the spec does not declare, [add a media type](#add-a-media-type).

#### Default content types

When a call or a response leaves out the content type:

- A generated call sends the first request content type the operation declares.
- A 2xx response without a `Content-Type` decodes as the call's `contentType.response`, then as `*/*`.

#### `bigint` request bodies

A `bigint` in a request body goes out as a JSON number. A value outside the safe-integer range throws a `TypeError` instead of losing precision, so register a media type to send it another way.

#### Media type merge order

A handler replaces the entry under the same media type key, both in the built-ins and in earlier `setConfig` calls. A handler passed on one call replaces the client's. An entry with only `decode` still encodes through the next match, such as `*/*`.

#### Binary and vendor responses

When every success content type is binary, Kubb sets `parseAs: 'blob'`, so `data` is a `Blob` whatever its media type. The generated types follow what the built-in media types return. A vendor type such as `application/vnd.github.object` keeps its schema type.

#### Parameter validation

When [`validator`](https://kubb.dev/extensions/kubb-labs/plugin-fetch/options#validator) checks `params`, the call sends what each `<operation>PathSchema`, `QuerySchema`, `HeadersSchema`, or `CookiesSchema` returns:

- A codec param such as a `Date` goes out in its wire form.
- Path and query keys the spec does not declare, such as a cache-buster, are stripped.
- Undeclared headers pass through, and declared ones match in any casing. Client-level `headers` are checked too, and `auth` values are not.

With codecs, pair `request` and `params` with [`pluginZod({ inferred: 'codec' })`](https://kubb.dev/extensions/kubb-labs/plugin-zod/options#inferred), so the request types accept domain values such as a `Date`. To skip the checks, [turn validation off at runtime](./fetch-error-handling.md#turn-validation-off-at-runtime).

#### Error body validation

With `validator` on, a non-2xx body is checked against the schema of its status, then its range such as `5xx`, then `default`. Without a match, it stays unchecked. An error body that fails its schema throws a `ValidationError` instead of the `ResponseError`, also with `throwOnError: false`. The `ValidationError` keeps the response `status`. To recover, see [Validation failures](./fetch-error-handling.md#validation-failures).

## Notes

- The 6.8.4 guide drops the 6.0.1 "Validate responses" section and moves the `validator` description to "Parameter validation" and "Error body validation". The parameter-style table is merged with the equivalent table of the old [client-write-your-client](./client-write-your-client.md), and this table (the `Sent` column) is authoritative
- Migration (5.x → 6.0): `codecs` is now `mediaTypes`, `serialize` is now `encode`, and `deserialize` is now `decode` (receiving the `Response`; read the body yourself with `await response.text()`); `serializer.body` is removed (move a custom body serializer into a `mediaTypes` entry); `responseType` on a call is replaced by `parseAs`; `defaultQuerySerializer` / `defaultPathSerializer` / `applyHeaderStyles` are now `serializeQuery` / `serializePath` / `serializeHeaders`, `serializer.header` and `serializer.cookie` are new keys, and `setConfig({ serializer })` merges per key; `formMediaTypes` is gone (form media types live in `.kubb/mediaTypes/`) (6.0.0 CHANGELOG and migrate-to-v6)
- Migration (5.x → 6.0): behavior changes that compile without errors — an object query parameter without a `style` goes out as `name=odie&age=3` rather than `filter[name]=odie` (set `style: deepObject` to keep brackets), an array or object header without a `style` goes out as `X-Ids: 3,4` rather than JSON, a space in a query value goes out as `%20` rather than `+`, `spaceDelimited` / `pipeDelimited` default `explode` to `false`, a `style: cookie` parameter goes out without percent-encoding (a value it cannot send, such as one containing `;`, throws a `TypeError`), `body: null` goes out as the JSON document `null`, and an empty body is `undefined` for every media type including text (migrate-to-v6, Behavior changes)
- Migration (6.0 → 6.3): `ParseError` is renamed `ValidationError` (`error.name` is now `'ValidationError'`; `ParseError` stays exported as a deprecated alias), and a `ValidationError` thrown inside a call carries `status`, `method`, `direction`, and `source` (`@kubb/plugin-fetch` 6.3.0 CHANGELOG). Since 6.6.0 a JSON Lines record that is not valid JSON throws a `ValidationError` instead of a `SyntaxError` (6.6.0 CHANGELOG)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-fetch/guides/serialization (text of the `@kubb/plugin-fetch@6.8.4` tag, `packages/plugin-fetch/docs/guides/serialization.md`; the live kubb.dev page was ahead of the tag when retrieved 2026-12-10)

## Related

- [fetch-server-sent-events](./fetch-server-sent-events.md)
- [fetch-calling-operations](./fetch-calling-operations.md)
- [fetch-error-handling](./fetch-error-handling.md)
- [axios-serialization](./axios-serialization.md)
- [fetch-migrate-to-v6](./fetch-migrate-to-v6.md)

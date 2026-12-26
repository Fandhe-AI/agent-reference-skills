# plugin-axios: Migrate to v6

## Signature / Usage

Upgrade `@kubb/plugin-axios` from v5 to v6, which runs on the shared client core from `@kubb/plugin-client` with axios as the transport.

Code that only calls the generated functions, SDK classes, or hooks needs a regenerate. Code that configures `client`, adds interceptors or media types, streams, or writes a transport needs the edits below.

### Upgrade steps

#### Upgrade the packages

v6 needs Kubb 5.27.1 or later:

```bash
npm install --save-dev kubb@latest @kubb/plugin-axios@6
```

#### Regenerate

This rewrites `.kubb/` and the operation files:

```bash
npx kubb generate
```

#### Run the type checker

Most breaking changes show up as compile errors:

```bash
npx tsc --noEmit
```

#### Fix each error

Use [What to change](#what-to-change), then check the [behavior changes](#behavior-changes).

### What to change

| You used                                                                         | Now                                                                                                                                                                                   |
| -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `@kubb/plugin-axios/templates/axios.ts`                                          | `@kubb/plugin-axios/templates/client.ts`. Types only.                                                                                                                                 |
| `@kubb/plugin-axios/templates/core.ts`, `serializers.ts`, or `standardSchema.ts` | `@kubb/plugin-client/templates/*`. Types only. Runtime values such as `client` still come from `.kubb/client.ts`.                                                                     |
| A `transport` that returns `{ data, status, ... }`                               | Return a web `Response`, such as `Response.json({ id: 1 })`, or `{ webResponse, request, response }`. Response interceptors get a `DecodedResponse`, the shape `TransportResult` had. |
| `client.interceptors.error` handlers that read `status`                          | Narrow with `ResponseError.is` first. They also get network errors (`AxiosError`), aborts, and validation errors.                                                                     |
| `AxiosOptions`                                                                   | `NativeOptions`, the same type: `AxiosRequestConfig`.                                                                                                                                 |
| `client.interceptors` handlers that read axios objects                           | See [Interceptors](#interceptors).                                                                                                                                                    |
| An axios instance as `transport`                                                 | `createAxiosTransport(instance)`                                                                                                                                                      |
| `defaultTransport.defaults`                                                      | `getAxiosInstance().defaults`. `defaultTransport` is now a function.                                                                                                                  |
| `validateStatus`                                                                 | Removed. The client splits success from error by status.                                                                                                                              |
| `AxiosTransport`, `InterceptorChannel`, `InterceptorFn`                          | `AxiosTransport` and `InterceptorChannel` are removed. `InterceptorFn` is now the core's `InterceptorFn<T>`, next to `createClientCore`, `ClientInstance`, and `Interceptors`.        |
| `defaultQuerySerializer`, `defaultPathSerializer`, `applyHeaderStyles`           | `serializeQuery` (or `serializeStyledQuery`), `serializePath` (plus `serializeStyledPath` for `label` or `matrix`), `serializeHeaders`.                                               |
| `codecs`, `Codec`, `Deserializer`, `ContentBodySerializer`, `BodySerializer`     | `mediaTypes` and `MediaType`. See [Media types](#media-types).                                                                                                                        |
| `serializer.body`, `defaultBodySerializer`, `isDefaultJsonBody`                  | A `mediaTypes` entry, or `defaultMediaTypes`.                                                                                                                                         |
| `responseType`, `ResponseType`, `ResponseTypeMap`, `resolveResponseType`         | `parseAs` and `ParseAs`, or a media type.                                                                                                                                             |
| `formMediaTypes`                                                                 | `multipartFormData` and `urlencoded`, written to `.kubb/mediaTypes/` when the spec has a form body.                                                                                   |
| `CallResult`, `isStreamed`, `getResponseContentType`                             | Removed. Read `result.contentType`.                                                                                                                                                   |
| `toEventStream`, `EventStreamCall`, `EventStreamResult`                          | `client.stream` and `StreamResult`. See [Streams](#streams).                                                                                                                          |
| `ServerSentEvent`, `TypedEvent`, or `StreamResult` from `.kubb/sse.ts`           | Import them from `.kubb/client.ts`.                                                                                                                                                   |
| A `…Status2XX` type, or a `'2XX'` key                                            | Lower case. See [Status ranges](./client-migrate-to-v6.md#status-ranges).                                                              |
| `clients/payment/` for tag `payment` with `parent: store`                        | `clients/store/payment/`. To keep one folder per tag, pass `group: { type: 'tag', name: ({ group }) => group }`.                                                                      |
| `types/Point.ts` for operation `point` next to schema `Point`                    | `types/PointOperation.ts`, whenever a schema file has the same name, in any case.                                                                                                     |
| `new pet(config)` with `sdk` and `group: { type: 'tag' }`                        | `new PetClient(config)`. Files and root class fields, such as `pet`, stay the same.                                                                                                   |
| `clientGenerator` from `@kubb/plugin-axios`                                      | Removed. Build on `setupClient` and `clientDependencies` from `@kubb/plugin-client`.                                                                                                  |

### Interceptors

`client.interceptors` handlers now get the core objects: `ResolvedRequest`, `DecodedResponse`, and the error. Rewrite them as [Add interceptors](./axios-interceptors.md) shows, or move each handler, unchanged, to `getAxiosInstance()`. Native response interceptors see the raw bytes, not the decoded body.

```diff
- client.interceptors.request.use((config) => {
+ getAxiosInstance().interceptors.request.use((config) => {
    config.headers.set('X-Request-ID', crypto.randomUUID())
    return config
  })
```

### Media types

`serialize(body, contentType)` becomes `encode(body, context)`, with the type in `context.contentType`. `decode(response, context)` gets the `Response`, so read the body yourself. A key can be a pattern, such as `text/*`.

```diff
- client.setConfig({ codecs: { 'application/xml': { deserialize: (raw) => parseXml(raw as string) } } })
+ client.setConfig({ mediaTypes: { 'application/xml': { decode: async (response) => parseXml(await response.text()) } } })
```

### Streams

`client.stream` returns the stream directly. `StreamResult` and `UnwrappedStreamResult` take the responses record and the full event type, so wrap a payload in `ServerSentEvent`. A `TypedEvent<…>` stays as is:

```diff
- const { stream } = await toEventStream(client({ method: 'GET', url: '/events', responseType: 'stream' }), { shape: 'data' })
+ const { stream } = await client.stream({ method: 'GET', url: '/events', eventShape: 'data' })
- let result: EventStreamResult<PetEvent>
+ let result: StreamResult<StreamPetsResponses, true, ServerSentEvent<PetEvent>>
```

An operation whose only success type is JSON Lines returns a `StreamResult` with one parsed item per line. A stream response that declares headers returns `StreamResultWithHeaders`, or `UnwrappedStreamResultWithHeaders` with `returnType: 'data'`.

### Behavior changes

These compile, so check them by hand:

| Area      | v5                                                                  | v6                                                                                                                                                                              |
| --------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Client    | `client.interceptors.request` handlers ran in reverse, as in axios. | They run in registration order.                                                                                                                                                 |
| Client    | A child from `createClient()` got its own `axios.create()`.         | It inherits the `transport` of `client`.                                                                                                                                        |
| Requests  | A path or operation with its own `servers` used `baseURL`.          | It calls its own server, unless the call sets `baseURL`. See [Set the base URL](./axios-base-url.md). |
| Requests  | An object query parameter without `style`: `filter[name]=odie`.     | `name=odie`. Set `style: deepObject` to keep the brackets.                                                                                                                      |
| Requests  | An array or object header without `style` went out as JSON.         | `X-Ids: 3,4`                                                                                                                                                                    |
| Requests  | A space in a query value: `+`.                                      | `%20`                                                                                                                                                                           |
| Requests  | `spaceDelimited` and `pipeDelimited` repeated the key.              | `explode` defaults to `false`: `ids=1%7C2`.                                                                                                                                     |
| Requests  | A `style: cookie` value was percent-encoded.                        | Sent as is. A value with `;` throws a `TypeError`.                                                                                                                              |
| Responses | An aborted call or stream rejected with axios's `CanceledError`.    | It rejects with the signal's reason.                                                                                                                                            |
| Responses | Invalid JSON under a JSON media type became a string.               | Throws a `ValidationError`.                                                                                                                                                     |

Also new in v6:

- Requests: `body: null` is sent as JSON `null`. A stream call sends `Accept: text/event-stream`, or its JSON Lines type. An auth requirement with several schemes sends all of them.
- Responses: an empty body is `undefined` for every media type. A failed call without a body has `{ status, statusText }` as `error`. Results and `ResponseError` carry the response `headers`.
- Validation: `ResponseError.data` holds the validated body, and `validator.error` takes a map by status.
- Types: see [Behavior changes](./client-migrate-to-v6.md#behavior-changes) in `@kubb/plugin-client`. A range key such as `4xx` types `status` as its codes, JSON and XML together give `data: Pet | string`, and `result.contentType` is the bare media type.
- Serializers: each has its own file in `.kubb/serializers/`, `setConfig({ serializer })` merges per key, and [`header` and `cookie`](./axios-serialization.md#override-parameter-serialization) are new. A `createClientCore` client gets no serializers, so pass them in its config.
- Servers: `server.index` no longer counts a server without a `url`, and [named servers](./axios-base-url.md) are exported as `servers`.

### Query plugins

`@kubb/plugin-react-query`, `@kubb/plugin-vue-query`, `@kubb/plugin-swr`, and `@kubb/plugin-mcp` work with v5 and v6, so you can upgrade them separately. They skip stream operations.

### Less common cases

#### From 5.12 or earlier

These changed in 5.13 and compile:

- A stream call keeps an adapter set on the call or instance. Only a browser call with the default adapters switches to the fetch adapter.
- A successful stream call with a non-stream body, such as JSON, throws a `TypeError` with the body as its `cause`. One with no body ends as an empty stream.
- An event that does not end with a blank line is dropped, as in browser `EventSource`.

#### SDK root class

With an SDK root class, add interceptors on `api.client`, because the root class shares one client with every tag. See [`sdk`](../plugins/plugin-axios.md#sdk).

## Notes

- Source inconsistency: the "What to change" table marks imports from `@kubb/plugin-client/templates/*` as "Types only", but those templates also export runtime code (for example `createClientCore` in `core.ts`), which a custom client can reuse. Read "Types only" as advice for the generated-client migration: take runtime values such as `client` from `.kubb/client.ts`.
- Migration (5.x → 6.0): `@kubb/plugin-axios` 6.0.0 runs the fetch and axios clients on one core (`@kubb/plugin-client`) with the same interceptors and client factory; `templates/axios.ts` is gone, `AxiosOptions` is now `NativeOptions`, `client.interceptors` handlers get the core objects (native handlers go on `getAxiosInstance().interceptors`), `defaultTransport` becomes a function and an axios instance is wrapped with `createAxiosTransport`, and `validateStatus`, `AxiosTransport`, `InterceptorFn`, and `InterceptorChannel` are gone (6.0.0 CHANGELOG, Major Changes)
- Migration (5.x → 6.0): `returnType: 'plain'` is no longer accepted or offered on `@kubb/plugin-fetch` and `@kubb/plugin-axios` because it generated code that did not typecheck; it stays available on `@kubb/plugin-client` (6.0.1 CHANGELOG)
- Migration (6.0.1 → 6.8.4): the official guide was reorganized into a numbered steps block and a single "What to change" table, with `Stream` and media-type sections unchanged in substance. Error-interceptor snippets in the guide use `ResponseError.is` before reading `status`. Two renamed exports appear in the table: `formMediaTypes` becomes `multipartFormData` and `urlencoded`, written to `.kubb/mediaTypes/`
- Source: https://kubb.dev/extensions/kubb-labs/plugin-axios/guides/migrate-to-v6 (`packages/plugin-axios/docs/guides/migrate-to-v6.md` of `@kubb/plugin-axios@6.10.1`, retrieved 2026-12-26)

## Related

- [axios-calling-operations](./axios-calling-operations.md)
- [axios-serialization](./axios-serialization.md)
- [axios-server-sent-events](./axios-server-sent-events.md)
- [axios-transport](./axios-transport.md)
- [axios-interceptors](./axios-interceptors.md)
- [fetch-migrate-to-v6](./fetch-migrate-to-v6.md)
- [client-migrate-to-v6](./client-migrate-to-v6.md)

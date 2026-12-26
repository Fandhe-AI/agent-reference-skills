# plugin-client: Migrate to v6

## Signature / Usage

Update your client module for `@kubb/plugin-client` 6, which calls `client` with type arguments and streams through `client.stream`.

### Upgrade steps

#### Upgrade the packages

v6 needs Kubb 5.27.1 or later:

```bash
npm install --save-dev kubb@latest @kubb/plugin-client@6
```

#### Update your client module

Apply each row of [What to change](#what-to-change) that fits it.

#### Regenerate and type-check

The type check reports a missing export or field:

```bash
npx kubb generate
npx tsc --noEmit
```

### What to change

| Your client module                                                   | Section                                                      |
| -------------------------------------------------------------------- | ------------------------------------------------------------ |
| Exports a `client` without type arguments                            | [A generic client call](#a-generic-client-call)              |
| Exports `toEventStream` or `EventStreamResult`                       | [A stream method](#a-stream-method-instead-of-toeventstream) |
| Declares `responseType`, or lacks `contentType` or `cookies`         | [New fields](#new-fields-on-the-request-config)              |
| Reads `security` entries as single schemes                           | [Security requirements](#security-requirements)              |
| Uses a `…Status2XX` type or a `'2XX'` key                            | [Status ranges](#status-ranges)                              |
| Groups by tag, and OpenAPI 3.2 tags set `parent`                     | [Tag folders](#tag-folders)                                  |
| Meets `servers` on a path or operation, or XML, YAML, CSV, or binary | [Behavior changes](#behavior-changes), which compile         |
| Wants `.unwrap()` or the body alone (optional)                       | [Return type](#return-type)                                  |

### A generic client call

A generated function calls `client<TResponses, ThrowOnError>(config)`:

```typescript [src/client.ts]
export const client = <TResponses, ThrowOnError extends boolean = true>(config: RequestConfig) =>
  send(config) as Promise<RequestResult<TResponses, ThrowOnError>>
```

### A stream method instead of toEventStream

A streamed operation calls `client.stream<TResponses, ThrowOnError, TItem>(config)`. Remove `toEventStream` and `EventStreamResult`, then [add a stream method](./client-streaming.md#add-a-stream-method) and export `StreamResult`, `SuccessOf`, `TypedEvent`, and `ServerSentEvent`.

### New fields on the request config

Add these fields to `RequestConfig`:

```typescript
export type RequestConfig = {
  // ...
  contentType?: string | { request?: string; response?: string }
  parseAs?: 'json' | 'text' | 'blob' | 'arrayBuffer' | 'stream' // replaces responseType
  eventShape?: 'event' | 'data' // Server-Sent Events only
  rawData?: boolean | Array<string> // Server-Sent Events only
  cookies?: object // `in: cookie` values. Join them into a `Cookie` header on the server.
  styles?: object // style, explode, allowReserved, and contentType per parameter
}
```

Browsers ignore a script-set `Cookie` header. For the OpenAPI 3.2 `cookie` style, see [Cookie parameters with the cookie style](./client-write-your-client.md).

### Security requirements

An entry is an array when one requirement needs several schemes, such as an API key and a session cookie. Send all or none. `oauth2` now also passes `flows` and `metadataUrl`, and `openIdConnect` passes `url`. The [`Auth` type](./client-write-your-client.md) declares them all.

### Status ranges

Status ranges are now lower case, and an upper-case `'2XX'` key is ignored. Rename imports such as `ListPetsStatus4XX` to `ListPetsStatus4xx`, and any range keys you wrote in a responses record or `validator.error` map.

### Tag folders

With `group: { type: 'tag' }`, a tag whose OpenAPI 3.2 `parent` is `store` now writes to `store/payment/`, not `payment/`. One relative `importPath` cannot serve both depths, so keep one folder per tag with `group.name`, or use a package name or alias:

```typescript
pluginClient({ importPath: '../../../client', group: { type: 'tag', name: ({ group }) => group } })
```

### Behavior changes

These compile, so check them by hand:

| Change                                                                                                                          | Your client                                                                  |
| ------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| A path or operation with its own `servers` passes it as `baseURL`.                                                              | Use `config.baseURL` when set.                                               |
| XML, YAML, and CSV are `string`. Image, audio, video, PDF, and `application/octet-stream` are `Blob`, even with `type: string`. | Read a `Blob` for `parseAs: 'blob'`, sent when every success type is binary. |
| A JSON Lines-only operation returns a `StreamResult`.                                                                           | Parse one item per line in `client.stream`.                                  |
| A `2xx` key is a success, and an exact code such as `200` wins over a range.                                                    | Nothing, unless you read the responses record yourself.                      |

### Return type

The new [`returnType`](../plugins/plugin-client.md#returntype) defaults to `'plain'`, so existing code keeps working. `'full'` and `'data'` import extra helpers from your module.

## Notes

- Migration (5.x → 6.0): a generated function now calls `client<TResponses, ThrowOnError>(config)` (make `client` generic) and streams through `client.stream`; `toEventStream` and `EventStreamResult` are removed; `RequestConfig` gains `contentType`, `parseAs` (replacing `responseType`), `eventShape`, `rawData`, `cookies`, and `styles`; a `security` entry may be an array of schemes and `oauth2` / `openIdConnect` entries carry `flows` / `metadataUrl` / `url`; status ranges are written in lower case (`ListPetsStatus4xx`); with `group: { type: 'tag' }` a tag whose `parent` is `store` writes to `store/payment/`; `returnType` is new and defaults to `'plain'` (6.0.0 CHANGELOG and migrate-to-v6)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-client/guides/migrate-to-v6 (`packages/plugin-client/docs/guides/migrate-to-v6.md` of `@kubb/plugin-client@6.9.2`, retrieved 2026-12-26)

## Related

- [client-write-your-client](./client-write-your-client.md)
- [client-streaming](./client-streaming.md)
- [client-calling-operations](./client-calling-operations.md)
- [client-authentication](./client-authentication.md)
- [client-validate-requests-and-responses](./client-validate-requests-and-responses.md)
- [fetch-migrate-to-v6](./fetch-migrate-to-v6.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)

# plugin-client: Migrate to v6

Update your client module for `@kubb/plugin-client` 6, which calls your client with type arguments and streams through `client.stream`.

## Signature / Usage

### What to change

| Your code                                                                       | What to do                                                                                                                                |
| ------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| Exports a `client` that takes no type arguments                                 | Make it [generic](#a-generic-client-call).                        |
| Exports `toEventStream` or `EventStreamResult`                                  | Add a [stream method](#a-stream-method-instead-of-toeventstream). |
| Declares `responseType` on `RequestConfig`, or lacks `contentType` or `cookies` | Add the [new fields](#new-fields-on-the-request-config).          |
| Reads `security` entries as single schemes                                      | Handle [arrays and the new fields](#security-requirements).       |
| Imports a `…Status2XX` type, or writes a `'2XX'` key                            | Write [ranges in lower case](#status-ranges).                     |
| Groups by tag in an OpenAPI 3.2 document whose tags set `parent`                | Update the [import paths](#tag-folders).                          |
| Has `servers` on a path or operation, or reads XML, YAML, CSV, or binary bodies | It compiles. Check the [behavior changes](#behavior-changes).     |
| Wants `.unwrap()` or a call that resolves to the body                           | Optional. Set [`returnType`](#return-type).                       |

### Upgrade steps

1. Upgrade `kubb` and `@kubb/plugin-client` together. v6 needs Kubb 5.19.0 or later:

   ```bash
   npm install --save-dev kubb@latest @kubb/plugin-client@6
   ```

2. Update your client module per the sections below.
3. Regenerate with `npx kubb generate`.
4. Run `npx tsc --noEmit`. `tsc` reports a missing export or field as an error in the generated files.

### A generic client call

A generated function calls `client<TResponses, ThrowOnError>(config)`:

```typescript
export const client = <TResponses, ThrowOnError extends boolean = true>(config: RequestConfig) =>
  send(config) as Promise<RequestResult<TResponses, ThrowOnError>>
```

### A stream method instead of toEventStream

A Server-Sent Events or JSON Lines operation calls `client.stream<TResponses, ThrowOnError, TItem>(config)`. Remove `toEventStream` and `EventStreamResult`, add `stream` to `client`, and export `StreamResult`, `SuccessOf`, `TypedEvent`, and `ServerSentEvent`:

```typescript
export type StreamResult<TResponses, ThrowOnError extends boolean = true, TEvent = ServerSentEvent<SuccessOf<TResponses>>> = {
  stream: AsyncGenerator<TEvent>
  response: Response
}

export function client<TResponses, ThrowOnError extends boolean = true>(config: RequestConfig) {
  return send<TResponses, ThrowOnError>(config)
}

client.stream = async <TResponses, ThrowOnError extends boolean = true, TEvent = ServerSentEvent<SuccessOf<TResponses>>>(
  config: RequestConfig,
): Promise<StreamResult<TResponses, ThrowOnError, TEvent>> => {
  // send the request and parse the body into TEvent values
}
```

[Stream Server-Sent Events and JSON Lines](./client-streaming.md) lists every stream field.

### New fields on the request config

Add these fields to `RequestConfig`, or the generated functions fail to compile:

```typescript
export type RequestConfig = {
  // ...
  contentType?: string | { request?: string; response?: string }
  // Replaces `responseType`. Binary downloads pass 'blob'.
  parseAs?: 'json' | 'text' | 'blob' | 'arrayBuffer' | 'stream'
  // Server-Sent Events only.
  eventShape?: 'event' | 'data'
  rawData?: boolean | Array<string>
  // Name and value pairs for `in: cookie` parameters. Join them into a `Cookie` header on the server.
  cookies?: object
  // `style`, `explode`, `allowReserved`, and `contentType` per parameter, grouped by location.
  styles?: object
}
```

> [!NOTE]
> Browsers ignore a script-set `Cookie` header and send their own cookies. See [Cookie parameters with the cookie style](https://kubb.dev/extensions/kubb-labs/plugin-client/guides/write-your-client#cookie-parameters-with-the-cookie-style) for the OpenAPI 3.2 `cookie` style.

### Security requirements

An entry is an array when one requirement needs several schemes together, such as an API key and a session cookie. Send all of them, or skip the entry. `oauth2` now also passes `flows` and `metadataUrl`, and `openIdConnect` passes `url`:

```typescript
export type Auth = {
  type: string
  scheme?: string
  name?: string
  in?: string
  scopes?: Array<string>
  flows?: Record<string, Record<string, string>>
  metadataUrl?: string
  url?: string
}
```

### Status ranges

Generated names and keys write status ranges in lower case, and an upper-case key such as `'2XX'` is no longer read. Rename the imports and any range keys you wrote in a responses record or `validator.error` map:

```diff
- import type { ListPetsStatus4XX } from './gen/types/ListPets'
+ import type { ListPetsStatus4xx } from './gen/types/ListPets'
```

### Tag folders

With `group: { type: 'tag' }`, a tag whose OpenAPI 3.2 `parent` is `store` now writes to `store/payment/`, not `payment/`. One relative `importPath` cannot serve both depths, so pass `group.name` to keep one folder per tag, or set `importPath` to a package name or alias:

```typescript
pluginClient({ importPath: '../../../client', group: { type: 'tag', name: ({ group }) => group } })
```

### Behavior changes

These compile, so check them by hand:

| Change                                                                                                                          | What your client must do                                                                               |
| ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| A path or operation with its own `servers` passes that server as `baseURL`.                                                     | Use `config.baseURL` when set.                                                                         |
| A `2xx` key is a success, and an exact code such as `200` wins over a range before it.                                          | Nothing, unless you read the responses record by hand.                                                 |
| XML, YAML, and CSV responses are typed `string`. Image, audio, video, PDF, and `application/octet-stream` responses are `Blob`. | Read a `Blob` when the call passes `parseAs: 'blob'`, which it does when every success type is binary. |
| An operation whose only success type is JSON Lines returns a `StreamResult`.                                                    | Parse one item per line in `client.stream`.                                                            |

### Return type

`returnType` is new and defaults to `'plain'`, so existing code keeps working. `'full'` adds `.unwrap()`, and `'data'` resolves to the body when `throwOnError` is `true`. `'full'` and `'data'` both import extra helpers from your module. See [returnType](https://kubb.dev/extensions/kubb-labs/plugin-client/options#returntype).

## Notes

- Requires `kubb` 5.19.0 or later (stated in the official upgrade steps; the 6.0.1 guide said 5.18.4).
- Migration (5.x → 6.0): a generated function now calls `client<TResponses, ThrowOnError>(config)` (make `client` generic) and streams through `client.stream`; `toEventStream` and `EventStreamResult` are removed; `RequestConfig` gains `contentType`, `parseAs` (replacing `responseType`), `eventShape`, `rawData`, `cookies`, and `styles`; a `security` entry may be an array of schemes and `oauth2` / `openIdConnect` entries carry `flows` / `metadataUrl` / `url`; status ranges are written in lower case (`ListPetsStatus4xx`); with `group: { type: 'tag' }` a tag whose `parent` is `store` writes to `store/payment/`; `returnType` is new and defaults to `'plain'` (6.0.0 CHANGELOG and migrate-to-v6)
- The 6.7.11 guide adds `rawData` (for Server-Sent Events) to `RequestConfig` and shortens the `returnType` section and the stream details, deferring to [client-streaming](./client-streaming.md) and `@kubb/plugin-client/templates/core.ts`. For the exports that `returnType` `'full'` / `'data'` requires, see the table in [client-write-your-client](./client-write-your-client.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-client/guides/migrate-to-v6 (text of the `@kubb/plugin-client@6.7.11` tag, `packages/plugin-client/docs/guides/migrate-to-v6.md`; the live kubb.dev page was ahead of the tag when retrieved 2026-12-10)

## Related

- [client-write-your-client](./client-write-your-client.md)
- [client-streaming](./client-streaming.md)
- [client-calling-operations](./client-calling-operations.md)
- [client-authentication](./client-authentication.md)
- [client-validate-requests-and-responses](./client-validate-requests-and-responses.md)
- [fetch-migrate-to-v6](./fetch-migrate-to-v6.md)
- [axios-migrate-to-v6](./axios-migrate-to-v6.md)

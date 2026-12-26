# @kubb/plugin-mcp

## Signature / Usage

The MCP plugin turns each operation in your OpenAPI spec into an MCP tool for AI assistants. Each tool validates input with `@kubb/plugin-zod` schemas and calls the operation's client function.

### Setup

- Add `@kubb/plugin-zod`, one client plugin (`@kubb/plugin-fetch`, `@kubb/plugin-axios`, `@kubb/plugin-ky`, or `@kubb/plugin-client`), and `@kubb/plugin-ts`, which `pluginZod({ inferred: 'codec' })` can replace. Leave `sdk` unset on the client plugin.
- Install `@modelcontextprotocol/server` v2 and `zod` 4.2 or later v4 in the server app. Add `axios` or `ky` for `@kubb/plugin-axios` or `@kubb/plugin-ky`.
- Install `tsx`, or let `npx tsx` in `.mcp.json` download it.

### Options worth knowing

| Option                                                                      | Default  | What it does                                                                        |
| --------------------------------------------------------------------------- | -------- | ----------------------------------------------------------------------------------- |
| [`client`](#client) | Detected | Picks one of several registered client plugins.                                     |
| [`exclude`](../reference/plugin-options.md#exclude)     | `[]`     | Skips operations an MCP client cannot call, such as one with a binary request body. |
| [`output.path`](../reference/plugin-options.md#output)  | `'mcp'`  | Must name a folder for the server files.                                            |

[Streaming operations](../plugin-guides/mcp-server.md#streaming-operations) get no tool.

### Example

Here the tools call the Petstore API through `@kubb/plugin-fetch`. Next to the handlers, the plugin writes:

- `server.ts`, which registers the tools and exports `startServer()`
- `start.ts`, which serves them over stdio
- `.mcp.json`, a client entry named after `info.title`

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginMcp } from '@kubb/plugin-mcp'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [
    pluginTs(),
    pluginZod(),
    pluginFetch({ baseURL: 'https://petstore.swagger.io/v2' }),
    pluginMcp(),
  ],
})
```

```json [src/gen/mcp/.mcp.json]
{
  "mcpServers": {
    "Swagger Petstore": { "type": "stdio", "command": "npx", "args": ["tsx", "./src/gen/mcp/start.ts"] }
  }
}
```

Next, [run the server](../plugin-guides/mcp-server.md) and connect an MCP client.

## Options / Props

Pass these options to `pluginMcp()`. It also takes the shared [`group`](../reference/plugin-options.md#group), [`include`](../reference/plugin-options.md#include), [`exclude`](../reference/plugin-options.md#exclude), [`override`](../reference/plugin-options.md#override), and [`macros`](../reference/plugin-options.md#macros) options with their shared defaults.

| Option                                                                    | Purpose                                                                              | Default                                      |
| ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ | -------------------------------------------- |
| [`output`](../reference/plugin-options.md#output)     | Where handlers are written.                                                          | `{ path: 'mcp', barrel: { type: 'named' } }` |
| [`client`](#client)                                                       | Registered client plugin the handlers call.                                          | Detected                                     |
| [`resolver`](../reference/plugin-options.md#resolver) | Customize generated names and file paths. See [resolver members](#resolver-members). | `resolverMcp`                                |

> [!IMPORTANT]
> Keep `output.path` a folder name, such as the default `'mcp'`. The plugin writes `server.ts`, `start.ts`, and `.mcp.json` at its root, which single-file output (`output.mode: 'file'`, or a `path` with an extension) cannot hold. With `group`, only the handlers move into subfolders.

### Option details

#### client

The client plugin the handlers call. Set `client` only when several client plugins are registered, because Kubb detects a lone one. Set transport options such as `baseURL` on that plugin, or in your own client module with `'client'`. See [Tool calls and results](../plugin-guides/mcp-server.md#tool-calls-and-results).

|          |                                          |
| -------- | ---------------------------------------- |
| Type     | `'fetch' \| 'axios' \| 'ky' \| 'client'` |
| Required | `false`                                  |

Value `'fetch'`:

Calls [`@kubb/plugin-fetch`](./plugin-fetch.md).

Value `'axios'`:

Calls [`@kubb/plugin-axios`](./plugin-axios.md).

Value `'ky'`:

Calls [`@kubb/plugin-ky`](https://kubb.dev/extensions/kubb-labs/plugin-ky).

Value `'client'`:

Calls [`@kubb/plugin-client`](./plugin-client.md).

> [!WARNING]
> The build fails when no client plugin is registered, when several are registered and `client` is unset, or when `client` names a plugin that is not registered.

### Resolver members

`resolver` takes one patch or an array of patches, merged over `resolverMcp` from left to right. Besides the shared `name`, `file`, and `imports` members of [`resolver`](../reference/plugin-options.md#resolver), `resolverMcp` has these:

```typescript [Partial override]
type ResolverMcpPatch = {
  handler?: {
    name?(node: OperationNode): string  // → 'showPetByIdHandler'
  }
  tool?: {
    name?(node: OperationNode): string  // → 'showPetById'
  }
}
```

## Notes

- Migration (v4 → v5): handlers take the grouped `*Options` and the MCP `ServerContext`, delegate to the generated client operation, and read `res.data`. `paramsCasing` was removed
- Migration (5.5.1 → 5.9.11): in 5.6.0, `mcpGenerator` / `serverGenerator` were removed and the `mcpOperation` / `serverOperations` templates are registered with `addTemplate` (the output is the same). In 5.6.2, strings from the OpenAPI document are escaped and generated code for real specs that failed to compile was fixed. Tool names become names the MCP client accepts. Operations excluded by the client plugin are not registered in `server.ts` (5.9.0). A successful response without a body (such as 204) returns an empty text content instead of `undefined`. `@kubb/plugin-ky` was added and `client: 'ky'` can be specified. A client with `importPath` also works. `kubb add` / `kubb init` / `kubb update` add the `zod` that generated code imports to package.json. Kubb `^5.27.1` is required (`@kubb/plugin-mcp` CHANGELOG.md)
- Migration (v4 → v5): `contentType` / `paramsCasing` / `generators` were removed, and `transformers.name` was replaced by `resolver`.
- Migration (5.9.11 → 5.9.15): `pluginValibot({ inferred: true })` provides operation types, so `pluginFetch`, `pluginAxios`, `pluginKy` and the query plugins work without `pluginTs()` (#1753) (5.9.15).
- Carried over from the previous revision of this page (`@kubb/plugin-mcp@5.9.11`), not re-checked against the current docs: Each handler passes grouped `{ path, query, headers, body }`. It always passes `throwOnError: true`, so a non-2xx response is thrown and becomes a tool error regardless of the client's `throwOnErrorDefault`
- Carried over from the previous revision of this page (`@kubb/plugin-mcp@5.9.11`), not re-checked against the current docs: Handlers follow the client's `returnType`. With `'full'` (the default) or the normal result of `@kubb/plugin-client`, the success body is read from `res.data`, and with `'data'` the resolved result is used as the tool response body
- Carried over from the previous revision of this page (`@kubb/plugin-mcp@5.9.11`), not re-checked against the current docs: The `args` path in `.mcp.json` is the path of `start.ts` relative to Kubb's `root`. If the MCP client starts from another folder, use an absolute path, or point to your own entry so you can do setup before `startServer()`. Copy the server entry of the generated `.mcp.json` to the `.mcp.json` your MCP client reads (the project root for Claude Code)
- Carried over from the previous revision of this page (`@kubb/plugin-mcp@5.9.11`), not re-checked against the current docs: MCP clients send JSON and cannot send files, so exclude operations with a binary request body using `exclude`
- Carried over from the previous revision of this page (`@kubb/plugin-mcp@5.9.11`), not re-checked against the current docs: In the tool list, an `int64` field is shown as an integer and a binary field as an untyped value (`bigint` and `Blob` have no JSON Schema shape). No tool is generated for an operation whose response is streamed, such as `text/event-stream` or JSON Lines (a tool returns a single JSON result)
- Carried over from the previous revision of this page (`@kubb/plugin-mcp@5.9.11`), not re-checked against the current docs: For details, see [mcp-server](../plugin-guides/mcp-server.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-mcp/overview (`packages/plugin-mcp/docs/overview.md` of `@kubb/plugin-mcp@5.9.15`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-mcp/options (`packages/plugin-mcp/docs/options.md` of `@kubb/plugin-mcp@5.9.15`, retrieved 2026-12-26)

## Related

- [@kubb/plugin-zod](./plugin-zod.md)
- [@kubb/plugin-fetch](./plugin-fetch.md)
- [@kubb/plugin-axios](./plugin-axios.md)

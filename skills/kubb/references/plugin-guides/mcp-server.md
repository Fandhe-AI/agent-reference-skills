# plugin-mcp: Server

Generate and start an MCP server from an OpenAPI spec, and connect to it from Claude Code or Claude Desktop. Each operation is registered as a typed tool.

## Signature / Usage

### Generate the server

Register `pluginTs`, `pluginZod`, and one client plugin next to `pluginMcp`, then run `kubb generate`. Kubb detects a lone client plugin.

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'
import { pluginAxios } from '@kubb/plugin-axios'
import { pluginMcp } from '@kubb/plugin-mcp'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [
    pluginTs({ output: { path: 'types', mode: 'directory' } }),
    pluginZod(),
    pluginAxios({ baseURL: 'https://petstore.swagger.io/v2' }),
    pluginMcp({ output: { path: 'mcp', mode: 'directory' } }),
  ],
})
```

The plugin writes one handler per operation, plus `server.ts`, `start.ts`, and `.mcp.json` in `src/gen/mcp/`.

### Install the runtime

Install the runtime dependencies and a TypeScript runner:

```shell
npm install @modelcontextprotocol/server@^2 zod@^4.2 axios@^1.20.0
npm install -D tsx
```

### Start the server

Run the generated entry from the project root:

```shell
npx tsx src/gen/mcp/start.ts
```

The server reads MCP messages from stdin, prints nothing on startup, and logs transport errors to stderr. Press `Ctrl+C` to stop it. An MCP client starts the server itself, so you need not keep it running.

### Connect Claude Code

Claude Code reads `.mcp.json` from the project root. Copy the generated `mcpServers` entry into it.

`src/gen/mcp/.mcp.json`:

```json
{
  "mcpServers": {
    "Swagger Petstore": {
      "type": "stdio",
      "command": "npx",
      "args": ["tsx", "./src/gen/mcp/start.ts"]
    }
  }
}
```

The server name comes from `info.title` in your spec. The `args` path is relative to the Kubb `root`, not to the `.mcp.json` folder, because MCP clients start the command from their own working directory.

### What the tools look like

`server.ts` registers one tool per operation:

| Tool field  | Comes from                                                                                                                        |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------- |
| Name        | The `operationId`, with each character outside `a-z`, `A-Z`, `0-9`, `_` and `-` replaced by `_`, cut at 64 characters             |
| Title       | The operation `summary`                                                                                                           |
| Description | The operation `description`, or one built from the method and path: `Make a GET request to /pets/{petId}`                         |
| Input       | The Zod schemas of the parameters and the request body                                                                            |
| Output      | The success body, as `{ data: body }` structured content and as the JSON text of `body`. A success with no body gives empty text. |

MCP clients reject other tool names, so `pets.list/v2` becomes `pets_list_v2`. When two operations get the same name, the later one gets a `_2` suffix, then `_3`.

A non-2xx response throws, and the assistant sees a tool error. See [Tool calls and results](https://kubb.dev/extensions/kubb-labs/plugin-mcp/guides/server#tool-calls-and-results) and [Streaming operations](https://kubb.dev/extensions/kubb-labs/plugin-mcp/guides/server#streaming-operations), which get no tool.

### Claude Desktop

Claude Desktop does not start servers from your project folder, so its entry needs an absolute path to `start.ts`. First generate the server and install the runtime as above.

#### Register the server

Open Claude Desktop's `Settings → Developer → Edit Config`. This opens `claude_desktop_config.json`, on macOS under `~/Library/Application Support/Claude/` and on Windows under `%APPDATA%\Claude\`.

Copy the entry from `src/gen/mcp/.mcp.json` into its `mcpServers` object, next to any existing servers, and make the `args` path absolute:

`macOS`:

```json
{
  "mcpServers": {
    "Swagger Petstore": {
      "type": "stdio",
      "command": "npx",
      "args": ["tsx", "/absolute/path/to/project/src/gen/mcp/start.ts"]
    }
  }
}
```

`Windows`:

```json
{
  "mcpServers": {
    "Swagger Petstore": {
      "type": "stdio",
      "command": "npx",
      "args": ["tsx", "C:\\path\\to\\project\\src\\gen\\mcp\\start.ts"]
    }
  }
}
```

In Windows JSON paths, escape each backslash as `\\`.

#### Use the generated tools

Quit Claude Desktop completely and reopen it. Open `Manage connectors`, select your server, and check that the tools match your operations. Ask Claude to run one, and review its request before you approve the API call.

### Use your own entry file

To run setup code first, such as loading environment variables, import `startServer` from `server.ts` in your own entry file, and point `args` at it instead of `start.ts`.

`mcp.ts`:

```typescript
import { startServer } from './src/gen/mcp/server'

startServer()
```

### Select a client

With several client plugins, set [`client`](https://kubb.dev/extensions/kubb-labs/plugin-mcp/options#client), and give each client plugin its own output folder so their files do not overwrite each other.

```typescript
import { pluginAxios } from '@kubb/plugin-axios'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginMcp } from '@kubb/plugin-mcp'

const clients = [
  pluginAxios({ output: { path: 'clients-axios', mode: 'directory' } }),
  pluginFetch({ output: { path: 'clients-fetch', mode: 'directory' } }),
  pluginMcp({ output: { path: 'mcp', mode: 'directory' }, client: 'axios' }),
]
```

Add these entries next to `pluginTs` and `pluginZod` in `plugins`. The handlers then import from `clients-axios`.

### Less common cases

#### Tool calls and results

Set transport options such as `baseURL` on the client plugin. With `client: 'client'`, set them in your own client module, because `pluginClient` takes no `baseURL`.

Each handler calls the client function with:

- The grouped `path`, `query`, `headers`, `body`, and `cookies` options the operation has.
- The MCP cancellation signal.
- `throwOnError: true`, so a non-2xx response throws as a tool error, whatever the client's `throwOnErrorDefault`.

The tool response body depends on the client's `returnType`:

| Client `returnType`                                                         | Tool response body       |
| --------------------------------------------------------------------------- | ------------------------ |
| `'full'` (the client default), or the plain result of `@kubb/plugin-client` | `res.data`               |
| `'data'`                                                                    | The resolved call result |

In the tool list, an `int64` field shows as an integer and a binary field as a value without a type, because `bigint` and `Blob` have no JSON Schema form.

#### Streaming operations

Operations that stream their response, such as `text/event-stream` or JSON Lines, get no tool, because a tool returns one JSON result.

## Notes

- The `@kubb/mcp` package and the `kubb mcp` command were removed in kubb 5.32.0 (kubb core changelog #4895). The MCP server on this page is a different thing generated by `@kubb/plugin-mcp`; it does not use `kubb mcp`
- For MCP client-side configuration (`.mcp.json` etc.) see the `anthropic-claude-code-extend` skill; for the MCP specification see the `mcp-spec` skill. This page covers the side that generates an MCP server from OpenAPI
- Source: https://kubb.dev/extensions/kubb-labs/plugin-mcp/guides/server (`@kubb/plugin-mcp@5.9.11`, kubb-labs/plugins tag `@kubb/plugin-mcp@5.9.11`, retrieved 2026-12-10)

## Related

- [plugin-mcp](../plugins/plugin-mcp.md)
- [plugin-zod](../plugins/plugin-zod.md)

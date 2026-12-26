# plugin-mcp: Server

## Signature / Usage

Generate an MCP server from your OpenAPI spec and connect Claude Code or Claude Desktop to its tools.

### Generate the server

Register `pluginTs`, `pluginZod`, and one client plugin next to `pluginMcp`, then run `kubb generate`.

```typescript [kubb.config.ts]
plugins: [
  pluginTs({ output: { path: 'types', mode: 'directory' } }),
  pluginZod(),
  pluginAxios({ baseURL: 'https://petstore.swagger.io/v2' }),
  pluginMcp({ output: { path: 'mcp', mode: 'directory' } }),
],
```

The plugin writes one handler per operation, plus `server.ts`, `start.ts`, and `.mcp.json` in `src/gen/mcp/`.

### Install the runtime

Install the runtime and a TypeScript runner:

```shell [Terminal]
npm install @modelcontextprotocol/server@^2 zod@^4.2 axios@^1.20.0
npm install -D tsx
```

### Start the server

To try it, run this from the project root:

```shell [Terminal]
npx tsx src/gen/mcp/start.ts
```

It reads MCP messages from stdin, prints nothing on startup, and logs transport errors to stderr. Stop it with `Ctrl+C`. An MCP client starts the server itself.

### Connect Claude Code

Claude Code reads `.mcp.json` from the project root. Copy the `mcpServers` entry of the generated `src/gen/mcp/.mcp.json`, named after `info.title` in your spec, into it. The `args` path is relative to the Kubb `root`, not to the `.mcp.json` folder, because MCP clients start the command from their own working directory.

### What the tools look like

`server.ts` registers one tool per operation:

| Tool field  | Comes from                                                                                                            |
| ----------- | --------------------------------------------------------------------------------------------------------------------- |
| Name        | The `operationId`, with each character outside `a-z`, `A-Z`, `0-9`, `_` and `-` replaced by `_`, cut at 64 characters |
| Title       | The operation `summary`                                                                                               |
| Description | The operation `description`, or `Make a GET request to /pets/{petId}` built from the method and path                  |
| Input       | Zod schemas of the parameters and request body                                                                        |
| Output      | The success body, as `{ data: body }` structured content and as JSON text. A success with no body gives empty text.   |

MCP clients reject other tool names, so `pets.list/v2` becomes `pets_list_v2`. A later operation with the same name gets a `_2` suffix, then `_3`.

### Claude Desktop

Claude Desktop does not start servers from your project folder, so its entry needs an absolute `start.ts` path.

#### Register the server

`Settings → Developer → Edit Config` opens `claude_desktop_config.json`, on macOS under `~/Library/Application Support/Claude/` and on Windows under `%APPDATA%\Claude\`. Copy the `src/gen/mcp/.mcp.json` entry into its `mcpServers` object, next to existing servers, with an absolute `args` path:

```json [macOS]
"args": ["tsx", "/absolute/path/to/project/src/gen/mcp/start.ts"]
```

```json [Windows]
"args": ["tsx", "C:\\path\\to\\project\\src\\gen\\mcp\\start.ts"]
```

In Windows JSON paths, escape each backslash as `\\`.

#### Use the generated tools

Restart Claude Desktop and check in `Manage connectors` that your server lists your operations as tools. Review each request before you approve the API call.

### Use your own entry file

To run setup code first, such as loading environment variables, call `startServer()` from `server.ts` in your own entry file and point `args` at it.

### Select a client

With several client plugins, set [`client`](../plugins/plugin-mcp.md#client) and give each client plugin its own output folder, or their files clash:

```typescript [kubb.config.ts]
pluginAxios({ output: { path: 'clients-axios', mode: 'directory' } }),
pluginFetch({ output: { path: 'clients-fetch', mode: 'directory' } }),
pluginMcp({ output: { path: 'mcp', mode: 'directory' }, client: 'axios' }),
```

The handlers then import from `clients-axios`.

### Less common cases

#### Tool calls and results

Set transport options such as `baseURL` on the client plugin, or with `client: 'client'` in your own client module, because `pluginClient` takes no `baseURL`. Each handler passes the client function the operation's grouped `path`, `query`, `headers`, `body`, and `cookies` options, the MCP cancellation signal, and `throwOnError: true`. A non-2xx response then throws as a tool error, whatever the client's `throwOnErrorDefault`.

The tool response body is `res.data` with the client default `returnType: 'full'` and with `@kubb/plugin-client`'s plain result. With `returnType: 'data'`, it is the resolved call result.

In the tool list, an `int64` field shows as an integer and a binary field as untyped, because `bigint` and `Blob` have no JSON Schema form.

#### Streaming operations

Operations that stream their response, such as `text/event-stream` or JSON Lines, get no tool, because a tool returns one JSON result.

## Notes

- The `@kubb/mcp` package and the `kubb mcp` command were removed from Kubb (5.32.0, core changelog #4895). The server on this page is a different thing: `@kubb/plugin-mcp` generates it, and it does not use `kubb mcp`.
- Distinction: this page covers generating an MCP server from OpenAPI. For MCP client configuration (`.mcp.json` and so on) see the `anthropic-claude-code-extend` skill; for the MCP specification see the `mcp-spec` skill.
- Source: https://kubb.dev/extensions/kubb-labs/plugin-mcp/guides/server (`packages/plugin-mcp/docs/guides/server.md` of `@kubb/plugin-mcp@5.9.15`, retrieved 2026-12-26)

## Related

- [plugin-mcp](../plugins/plugin-mcp.md)
- [plugin-zod](../plugins/plugin-zod.md)

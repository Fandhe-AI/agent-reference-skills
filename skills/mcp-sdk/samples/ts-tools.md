---
source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/examples/tools/server.ts
---

# Tools server and client over stdio and HTTP (TypeScript)

One server binary that serves typed tools over stdio or Streamable HTTP, and a client that lists the tools, calls them and asserts the results.

## Signature / Usage

### `server.ts`

Adapted (not in the official docs): the private `@mcp-examples/shared` helper is replaced with inline argument parsing, and the Hono route forwards the parsed body.

```ts
/**
 * Tools primitive — start here.
 *
 * Register tools with `McpServer.registerTool`: typed input via any
 * Standard-Schema-with-JSON library (Zod here), inferred output schema +
 * `structuredContent` from `outputSchema`, `annotations` for behavioral hints
 * (`readOnlyHint`, `destructiveHint`). One binary, either transport.
 */
import { serve } from '@hono/node-server';
import { createMcpHonoApp } from '@modelcontextprotocol/hono';
import type { CallToolResult } from '@modelcontextprotocol/server';
import { createMcpHandler, McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import type { Context } from 'hono';
import * as z from 'zod/v4';

function buildServer(): McpServer {
    const server = new McpServer({ name: 'tools-example', version: '1.0.0' });

    // A read-only tool with typed input and inferred structured output.
    server.registerTool(
        'calc',
        {
            title: 'Calculator',
            description: 'Apply an arithmetic operation to two numbers',
            inputSchema: z.object({
                op: z.enum(['add', 'sub', 'mul']).describe('the operation to apply'),
                a: z.number().describe('left operand'),
                b: z.number().describe('right operand')
            }),
            outputSchema: z.object({ op: z.string(), result: z.number() }),
            annotations: { readOnlyHint: true, idempotentHint: true },
            // Icons a client may render in its UI. `src` is required;
            // `mimeType`, `sizes`, and `theme` are optional hints.
            icons: [{ src: 'https://example.test/calc.svg', mimeType: 'image/svg+xml', sizes: ['any'] }]
        },
        async ({ op, a, b }) => {
            const result = op === 'add' ? a + b : op === 'sub' ? a - b : a * b;
            const structuredContent = { op, result };
            return { content: [{ type: 'text', text: `${a} ${op} ${b} = ${result}` }], structuredContent };
        }
    );

    // A plain string-returning tool (no structuredContent).
    server.registerTool(
        'echo',
        { description: 'Echoes the input', inputSchema: z.object({ text: z.string() }) },
        async ({ text }): Promise<CallToolResult> => ({ content: [{ type: 'text', text }] })
    );

    return server;
}

const transport = process.argv.includes('--http') ? 'http' : 'stdio';
const port = Number(process.env.PORT ?? 3000);

if (transport === 'stdio') {
    void serveStdio(buildServer);
    console.error('[server] serving over stdio');
} else {
    const handler = createMcpHandler(buildServer);
    // `createMcpHonoApp()` binds the endpoint behind localhost host/origin
    // validation by default, matching the framework factories' defaults.
    const app = createMcpHonoApp();
    app.all('/mcp', (c: Context) => handler.fetch(c.req.raw, { parsedBody: c.get('parsedBody') }));
    serve({ fetch: app.fetch, port, hostname: '127.0.0.1' }, () => {
        console.error(`[server] listening on http://127.0.0.1:${port}/mcp`);
    });
}
```

### `client.ts`

Adapted (not in the official docs): the private `@mcp-examples/shared` helpers are replaced with inline code, and the client always negotiates with `mode: 'auto'`.

```ts
/**
 * Drives the tools example: list, inspect schemas + annotations, call,
 * assert structured output, assert an unknown tool errors.
 */
import { strict as check } from 'node:assert';
import { fileURLToPath } from 'node:url';

import { Client, StreamableHTTPClientTransport } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const transport = process.argv.includes('--http') ? 'http' : 'stdio';
const url = `http://127.0.0.1:${process.env.PORT ?? 3000}/mcp`;

const client = new Client(
    { name: 'tools-example-client', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto' } }
);

await (transport === 'stdio'
    ? client.connect(new StdioClientTransport({ command: 'npx', args: ['-y', 'tsx', fileURLToPath(new URL('server.ts', import.meta.url))] }))
    : client.connect(new StreamableHTTPClientTransport(new URL(url))));

const list = await client.listTools();
const names = new Set(list.tools.map(t => t.name));
check.ok(names.has('calc') && names.has('echo'), 'tools/list should contain calc and echo');

const calc = list.tools.find(t => t.name === 'calc')!;
check.equal(calc.annotations?.readOnlyHint, true);
const required = (calc.inputSchema as { required?: string[] }).required ?? [];
check.ok(required.includes('op') && required.includes('a') && required.includes('b'));
check.ok(calc.outputSchema, 'calc should publish an outputSchema');
check.equal(calc.icons?.[0]?.src, 'https://example.test/calc.svg', 'calc should advertise its icons over the wire');

const result = await client.callTool({ name: 'calc', arguments: { op: 'add', a: 2, b: 3 } });
check.equal((result.structuredContent as { result?: number } | undefined)?.result, 5);
check.equal((result.structuredContent as { op?: string } | undefined)?.op, 'add');

const echo = await client.callTool({ name: 'echo', arguments: { text: 'hi' } });
check.equal(echo.content?.[0]?.type === 'text' ? echo.content[0].text : '', 'hi');
check.equal(echo.structuredContent, undefined);

// An unknown tool should be a tool error (isError) or a wire error — either is acceptable.
let unknownFailed = false;
try {
    const r = await client.callTool({ name: 'nope', arguments: {} });
    unknownFailed = !!r.isError;
} catch {
    unknownFailed = true;
}
check.ok(unknownFailed, 'calling an unknown tool should fail');

await client.close();
```

### Run it

In a project with `"type": "module"`:

Adapted (not in the official docs): commands for this page.

```sh
npm install @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/hono @hono/node-server hono@4 zod@4
npm install --save-dev tsx

# Over stdio, the client starts the server itself:
npx tsx client.ts

# Over HTTP, use two terminals:
npx tsx server.ts --http
npx tsx client.ts --http
```

## Notes

- Adapted: the original imports argument parsing (and, in the client, `check` and `siblingPath`) from `@mcp-examples/shared`, a private package of the SDK repository (`examples/shared/src/args.ts`). The replacement keeps `--http` and `PORT`, and drops `--port`, `--http <url>` and `--legacy`.
- Adapted: the original route calls `handler.fetch(c.req.raw)`. It also works, because `createMcpHonoApp` parses a clone of the request; forwarding `parsedBody`, as [Serve with Hono](../references/ts-serving/hono.md) does, avoids parsing the body twice.
- The HTTP branch has no authentication. It binds `127.0.0.1` and `createMcpHonoApp()` validates localhost `Host` and `Origin` headers; add authorization before you expose it.
- On stdio, stdout is the protocol channel, so the server logs with `console.error`.
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/examples/tools/server.ts (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/examples/tools/client.ts (pinned to v2.6.0, retrieved 2026-12-23)
- License: Apache-2.0 (contributions not yet relicensed stay under MIT).

## Related

- [Tools](../references/ts-servers/tools.md)
- [Call tools, read resources, get prompts](../references/ts-clients/calling.md)
- [Serve with Hono](../references/ts-serving/hono.md)
- [Test a server](../references/ts-advanced/testing.md)

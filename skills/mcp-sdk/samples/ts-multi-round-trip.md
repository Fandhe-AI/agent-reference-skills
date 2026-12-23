---
source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/examples/mrtr/server.ts
---

# Multi-round-trip tool with confirmation and sign-in (TypeScript)

A tool that asks for a form confirmation and then a URL sign-in by returning `inputRequired(...)`, with a signed `requestState`, and a client that answers through its elicitation handler.

## Signature / Usage

### `server.ts`

Adapted (not in the official docs): the private `@mcp-examples/shared` helper is replaced with inline argument parsing, `env` is encoded in the sign-in URL, a refused confirmation cancels the deployment, and the Hono route forwards the parsed body.

```ts
/**
 * A write-once tool that requests client input with multi-round-trip results
 * (protocol revision 2026-07-28).
 *
 * The `deploy` tool returns `inputRequired(...)` instead of pushing a
 * server→client request: a form-mode elicitation for confirmation, then a
 * URL-mode elicitation for sign-in via `inputRequired.elicitUrl(...)`. The
 * step the tool is waiting for is carried in `requestState`, which the SDK
 * round-trips opaquely (echoed byte-exact by the client; the handler reads
 * the verified payload back via the typed `ctx.mcpReq.requestState<T>()`
 * accessor).
 *
 * `requestState` round-trips through the client and is therefore
 * attacker-controlled input on re-entry. A real server MUST integrity-protect
 * it (e.g. HMAC or AEAD): this example uses the SDK-provided
 * {@linkcode createRequestStateCodec} helper — `mint` HMAC-seals the payload
 * with a per-process key and a TTL, and `verify` is dropped directly into the
 * {@linkcode ServerOptions.requestState} hook so the seam rejects tampered or
 * expired state with a wire-level `-32602` Invalid Params error before the
 * handler runs.
 */
import { serve } from '@hono/node-server';
import { createMcpHonoApp } from '@modelcontextprotocol/hono';
import type { CallToolResult, InputRequiredResult } from '@modelcontextprotocol/server';
import { acceptedContent, createMcpHandler, createRequestStateCodec, inputRequired, inputResponse, McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import type { Context } from 'hono';
import * as z from 'zod/v4';

const CONFIRM_SCHEMA = z.object({ confirm: z.boolean() });

type DeployState = { step: 'confirm' | 'signed-in'; env: string };

// Per-process integrity key for requestState. The 2026-07-28 path serves every
// request from a fresh server instance — the state itself is the only thing
// that survives between rounds — so the key is process-local. A multi-instance
// deployment would load a shared secret here instead.
const stateCodec = createRequestStateCodec<DeployState>({
    key: crypto.getRandomValues(new Uint8Array(32)),
    ttlSeconds: 600
});

function buildServer(): McpServer {
    const server = new McpServer(
        { name: 'mrtr-example-server', version: '1.0.0' },
        { capabilities: { tools: {} }, requestState: { verify: stateCodec.verify } }
    );

    server.registerTool(
        'deploy',
        {
            title: 'Deploy (write-once)',
            description: 'Deploys to the named environment after a confirmation and a sign-in.',
            inputSchema: z.object({ env: z.string() })
        },
        async ({ env }, ctx): Promise<CallToolResult | InputRequiredResult> => {
            // The handler reads the SAME context fields on every entry; what
            // changes between rounds is which input responses have arrived and
            // what (verified) `requestState` was echoed back. The seam-level
            // verify hook has already proven integrity AND decoded the payload
            // by the time the handler runs — the typed accessor returns it.
            const state = ctx.mcpReq.requestState<DeployState>();
            const step = state?.step ?? 'confirm';
            console.error(`[server] tools/call deploy(${env}) step=${step}`);

            if (step === 'confirm') {
                // Ask only while no answer has arrived.
                if (inputResponse(ctx.mcpReq.inputResponses, 'confirm').kind === 'missing') {
                    return inputRequired({
                        inputRequests: {
                            confirm: inputRequired.elicit({ message: `Deploy to ${env}?`, requestedSchema: CONFIRM_SCHEMA })
                        },
                        requestState: await stateCodec.mint({ step: 'confirm', env })
                    });
                }
                // Declined, cancelled, or accepted with `confirm: false`: stop.
                const confirmed = acceptedContent(ctx.mcpReq.inputResponses, 'confirm', CONFIRM_SCHEMA);
                if (confirmed?.confirm !== true) {
                    return { isError: true, content: [{ type: 'text', text: 'deployment cancelled' }] };
                }
                // Move to the URL-mode sign-in step. URL elicitation rides
                // the multi-round-trip flow on this revision — the throw-style
                // UrlElicitationRequiredError of earlier revisions is not
                // available toward 2026-07-28 requests.
                return inputRequired({
                    inputRequests: {
                        auth: inputRequired.elicitUrl({
                            message: 'Sign in to continue',
                            url: `https://example.com/auth?env=${encodeURIComponent(env)}`
                        })
                    },
                    requestState: await stateCodec.mint({ step: 'signed-in', env })
                });
            }

            // step === 'signed-in': the URL-mode elicitation completed out of
            // band — verify the auth response actually arrived.
            const auth = ctx.mcpReq.inputResponses?.['auth'] as { action?: string } | undefined;
            if (auth?.action !== 'accept') {
                return { isError: true, content: [{ type: 'text', text: 'auth response missing or declined' }] };
            }
            return { content: [{ type: 'text', text: `deployed to ${state?.env ?? env}` }] };
        }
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

Adapted (not in the official docs): the private `@mcp-examples/shared` helpers are replaced with inline code, and the client always negotiates with `mode: 'auto'`. Only the automatic half of the original is shown.

```ts
import { strict as check } from 'node:assert';
import { fileURLToPath } from 'node:url';

import type { ClientOptions } from '@modelcontextprotocol/client';
import { Client, StreamableHTTPClientTransport } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const transport = process.argv.includes('--http') ? 'http' : 'stdio';
const url = `http://127.0.0.1:${process.env.PORT ?? 3000}/mcp`;

const connect = async (options: ClientOptions): Promise<Client> => {
    const client = new Client(
        { name: 'mrtr-example-client', version: '1.0.0' },
        { versionNegotiation: { mode: 'auto' }, ...options }
    );
    await (transport === 'stdio'
        ? client.connect(new StdioClientTransport({ command: 'npx', args: ['-y', 'tsx', fileURLToPath(new URL('server.ts', import.meta.url))] }))
        : client.connect(new StreamableHTTPClientTransport(new URL(url))));
    return client;
};

// --- auto-fulfilment (the default) ---
const auto = await connect({ capabilities: { elicitation: { form: {}, url: {} } } });
// The SAME handler a 2025-flow client registers: the auto-fulfilment
// engine dispatches embedded form and URL elicitations through it.
auto.setRequestHandler('elicitation/create', async request => {
    const params = request.params as { mode?: string; message: string; url?: string };
    if (params.mode === 'url') return { action: 'accept' };
    return { action: 'accept', content: { confirm: true } };
});
// callTool returns a plain CallToolResult — the interactive rounds happen
// inside the call.
const autoResult = await auto.callTool({ name: 'deploy', arguments: { env: 'prod' } });
const autoText = autoResult.content?.[0]?.type === 'text' ? autoResult.content[0].text : '';
check.equal(autoText, 'deployed to prod');
await auto.close();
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
- Omitted from `client.ts`: the file header and the second half, which sets `inputRequired: { autoFulfill: false }` and drives the rounds by hand.
- The client accepts every request without asking, because the example runs unattended. A real client shows the message to the user, and opens a URL only after the user agrees.
- Adapted: the original asks again whenever `confirm` is not `true`, so a user who declines sees the same question until the client's round limit fails the call. Here only a missing answer is asked for; a refusal returns `deployment cancelled` ([Read the responses on re-entry](../references/ts-servers/input-required.md#read-the-responses-on-re-entry)).
- Adapted: the original route calls `handler.fetch(c.req.raw)`. It also works, because `createMcpHonoApp` parses a clone of the request; forwarding `parsedBody`, as [Serve with Hono](../references/ts-serving/hono.md) does, avoids parsing the body twice.
- The key is random per process, so a restart or a second instance rejects states already issued. Load a shared secret of at least 32 bytes when you run more than one instance.
- The HTTP branch has no authentication. Add authorization before you expose it.
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/examples/mrtr/server.ts (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/examples/mrtr/client.ts (pinned to v2.6.0, retrieved 2026-12-23)
- License: Apache-2.0 (contributions not yet relicensed stay under MIT).

## Related

- [input_required](../references/ts-servers/input-required.md)
- [Elicitation](../references/ts-servers/elicitation.md)
- [Handle requests from the server](../references/ts-clients/server-requests.md)

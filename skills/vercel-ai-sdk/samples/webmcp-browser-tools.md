---
source: https://ai-sdk.dev/cookbook/next/webmcp-tools
---

# WebMCP Shopping Cart (Browser-Executed Tools)

Let an AI SDK chat read and update a live browser shopping cart with WebMCP: the model runs on the server, while tool calls run in the open browser tab. `createMCPTools` converts the tool definitions sent by the browser into AI SDK tools without `execute` functions.

Setup in a Next.js App Router app (set `OPENAI_API_KEY` in `.env.local`, run `pnpm exec next dev --hostname 127.0.0.1`; WebMCP is experimental: in Chrome enable `chrome://flags/#enable-webmcp-testing` and relaunch, the browser must expose `document.modelContext.getTools` and `executeTool`):

```bash
pnpm add ai @ai-sdk/react @ai-sdk/mcp @ai-sdk/openai zod
```

Expose the site's cart tools in the browser with `document.modelContext.registerTool`: `getCart` (`{}`, reads cart, total and product catalog), `addToCart` (`{ productId, quantity }`), `updateCartItem` (`{ productId, quantity }`, exact quantity, zero removes the item), `removeFromCart` (`{ productId }`). The read and add tools, using the site's existing cart state and update function (`read()` returns the current cart, `write(next)` updates the storefront, `getCartSnapshot` includes the catalog, `setCartQuantity` validates the resulting quantity):

```ts
import { z } from 'zod/v4';

const addInput = z.object({
  productId: z.enum(['t-shirt', 'tote', 'mug']),
  quantity: z.number().int().min(1).max(20),
});

await modelContext.registerTool(
  {
    name: 'getCart',
    description: 'Read the current cart, total in USD, and product catalog.',
    inputSchema: z.toJSONSchema(z.object({})),
    annotations: { readOnlyHint: true },
    execute: async () => getCartSnapshot(read()),
  },
  { signal },
);

await modelContext.registerTool(
  {
    name: 'addToCart',
    description: 'Add a quantity of a catalog product to the cart.',
    inputSchema: z.toJSONSchema(addInput),
    execute: async input => {
      const { productId, quantity } = addInput.parse(input);
      const next = setCartQuantity(
        read(),
        productId,
        read()[productId] + quantity,
      );
      write(next);
      return getCartSnapshot(next);
    },
  },
  { signal },
);
```

Inside a `'use client'` component or hook keep the cart in a ref as well as state, and update the ref synchronously so consecutive tool calls see changes before React renders:

```tsx
import { useCallback, useEffect, useRef, useState } from 'react';
import { initialCart, type Cart } from './cart-tools';

const [cart, setCart] = useState(initialCart);
const cartRef = useRef(cart);
const [ready, setReady] = useState(false);
const [setupError, setSetupError] = useState<string>();
const [input, setInput] = useState('');

const writeCart = useCallback((next: Cart) => {
  cartRef.current = next;
  setCart(next);
}, []);
```

Create the MCP client in an effect after checking browser support, with the experimental transport imported under its plain name (`registerCartTools` is the registration function from the cart tools module of the example):

Adapted (not in the official docs): `useRef` takes an explicit initial value (`undefined`) because React 19 types require an argument.

```tsx
import {
  createMCPClient,
  Experimental_WebMCPTransport as WebMCPTransport,
  type MCPClient,
} from '@ai-sdk/mcp';
import { registerCartTools } from './cart-tools';

const client = useRef<MCPClient | undefined>(undefined);

useEffect(() => {
  const modelContext = document.modelContext;
  if (!modelContext?.getTools || !modelContext.executeTool) return;

  const registration = new AbortController();
  let mcpClient: MCPClient | undefined;

  async function connect() {
    await registerCartTools(
      modelContext,
      () => cartRef.current,
      writeCart,
      registration.signal,
    );
    if (registration.signal.aborted) return;

    mcpClient = await createMCPClient({
      transport: new WebMCPTransport({ modelContext }),
    });
    if (registration.signal.aborted) {
      await mcpClient.close();
      return;
    }
    client.current = mcpClient;
    setReady(true);
  }

  connect().catch(error => {
    if (!registration.signal.aborted) setSetupError(error.message);
  });

  return () => {
    registration.abort();
    void mcpClient?.close();
  };
}, [writeCart]);
```

Convert definitions on the server with `createMCPTools` and pass the resulting tools to both `streamText` and `convertToModelMessages`. This local demo rejects attachments and nonlocal requests (copy the example's `isLocalDevelopmentRequest` guard to the imported path). The API key stays on the server and the tools have no `execute` function: execution belongs to the browser.

```ts
// app/api/chat/webmcp/route.ts
import { createMCPTools, MCPClientError } from '@ai-sdk/mcp';
import { openai } from '@ai-sdk/openai';
import {
  convertToModelMessages,
  createUIMessageStreamResponse,
  safeValidateUIMessages,
  streamText,
  toUIMessageStream,
} from 'ai';
import { isLocalDevelopmentRequest } from '../../code-execution-files/is-local-development-request';

export async function POST(request: Request) {
  if (!isLocalDevelopmentRequest(request)) {
    return new Response('WebMCP is only available in local development.', {
      status: 403,
      headers: { 'Cache-Control': 'no-store' },
    });
  }

  const {
    messages,
    tools: definitions,
  }: {
    messages: unknown;
    tools: unknown;
  } = await request.json();

  if (!Array.isArray(definitions) || definitions.length > 32) {
    return new Response('Invalid browser tool definitions', { status: 400 });
  }

  let tools: ReturnType<typeof createMCPTools>;
  try {
    tools = createMCPTools(definitions);
  } catch (error) {
    if (!MCPClientError.isInstance(error)) throw error;
    return new Response('Invalid browser tool definitions', { status: 400 });
  }

  const validatedMessages = await safeValidateUIMessages({ messages, tools });
  // Reject attachments before conversion can reach the file downloader.
  if (
    !validatedMessages.success ||
    validatedMessages.data.some(
      message =>
        (message.role !== 'user' && message.role !== 'assistant') ||
        message.parts.some(
          part =>
            part.type !== 'text' &&
            (message.role !== 'assistant' ||
              (part.type !== 'step-start' && part.type !== 'dynamic-tool')),
        ),
    )
  ) {
    return new Response('Only text and browser tool results are supported.', {
      status: 400,
    });
  }

  const result = streamText({
    model: openai('gpt-6.2-astra'),
    instructions:
      'Help the user shop. Read the cart and catalog before discussing products or totals. Only change the cart when asked. Use the tools to add, update, and remove items. Keep replies short.',
    messages: await convertToModelMessages(validatedMessages.data, { tools }),
    tools,
    abortSignal: request.signal,
  });

  return createUIMessageStreamResponse({
    stream: toUIMessageStream({ stream: result.stream }),
  });
}
```

In the same client component, discover the current tools before each request, handle model tool calls with the browser client, and return results through `addToolOutput`:

```tsx
import { useChat } from '@ai-sdk/react';
import {
  DefaultChatTransport,
  lastAssistantMessageIsCompleteWithToolCalls,
} from 'ai';

const { messages, sendMessage, addToolOutput, status } = useChat({
  transport: new DefaultChatTransport({
    api: '/api/chat/webmcp',
    async prepareSendMessagesRequest({ messages }) {
      const { tools } = await client.current!.listTools();
      return { body: { messages, tools } };
    },
  }),
  sendAutomaticallyWhen: lastAssistantMessageIsCompleteWithToolCalls,
  async onToolCall({ toolCall }) {
    if (!toolCall.dynamic) return;
    try {
      const output = await client.current!.callTool({
        name: toolCall.toolName,
        arguments: toolCall.input as Record<string, unknown>,
      });
      // Do not await this inside onToolCall.
      addToolOutput({
        tool: toolCall.toolName,
        toolCallId: toolCall.toolCallId,
        output,
      });
    } catch (error) {
      addToolOutput({
        tool: toolCall.toolName,
        toolCallId: toolCall.toolCallId,
        state: 'output-error',
        errorText: error instanceof Error ? error.message : String(error),
      });
    }
  },
});
```

Keep a normal text input so users can ask follow-up questions (`sendAutomaticallyWhen` continues the conversation after tools finish):

```tsx
<form
  onSubmit={event => {
    event.preventDefault();
    if (
      !ready ||
      status === 'submitted' ||
      status === 'streaming' ||
      !input.trim()
    )
      return;
    void sendMessage({ text: input.trim() });
    setInput('');
  }}
>
  <input
    aria-label="Message"
    value={input}
    onChange={event => setInput(event.target.value)}
  />
  <button disabled={!ready || status === 'submitted' || status === 'streaming'}>
    Send
  </button>
</form>
```

## Notes

- Adapted from the official docs: `useRef<MCPClient>()` was changed to `useRef<MCPClient | undefined>(undefined)`; React 19's `useRef` requires an initial argument.
- Source: https://ai-sdk.dev/cookbook/next/webmcp-tools (ai@7.1.4, retrieved 2026-12-10). Added in 7.1.4. The runnable example is `examples/ai-e2e-next/app/chat/webmcp` in the AI SDK repository (cart tools module, browser hook, page).
- The demo keeps cart state in the tab and resets on reload. For deployment replace the local-only guard with authentication and apply your own policies to browser-supplied tool definitions and results. `createMCPTools` and `Experimental_WebMCPTransport` are documented in `references/tools-mcp/create-mcp-tools.md` and `references/tools-mcp/mcp-tools.md`; this is the browser-executed counterpart of `mcp-tools-nextjs-route.md` (server-side MCP clients).

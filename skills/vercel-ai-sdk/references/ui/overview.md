---
source: https://ai-sdk.dev/docs/ai-sdk-ui/overview
---

# AI SDK UI

AI SDK UI is a framework-agnostic toolkit for building interactive chat, completion, and assistant applications. It manages chat streams and UI updates on the frontend through three main hooks: `useChat`, `useCompletion`, and `useObject`.

## Signature / Usage

```tsx
import { useChat } from '@ai-sdk/react';

const { messages, sendMessage } = useChat();
```

### Hooks

| Name | Description |
| --- | --- |
| `useChat` | Real-time streaming of chat messages; manages message, loading, and error state. Input state is managed in your component. |
| `useCompletion` | Handles text completions; manages the prompt input and updates the UI as new completions are streamed. |
| `useObject` | Consumes streamed JSON objects to handle and display structured data. |

### Client UI utilities (`ai/ui`)

In browser or client-component code you may import client-side UI transports, message guards, stream readers and types from `ai/ui` instead of the root `ai` entrypoint. This keeps browser bundles smaller and helps bundlers avoid pulling server-only generation code, `@ai-sdk/gateway` or `@vercel/oidc` into client chunks. Server-only APIs such as `streamText`, `generateText`, `convertToModelMessages` and `DirectChatTransport` remain on `ai`; shared types between `ai` and `ai/ui` are identical.

```tsx
'use client';

import { useChat } from '@ai-sdk/react';
import {
  DefaultChatTransport,
  getToolName,
  isToolUIPart,
  type UIMessage,
} from 'ai/ui';
```

### UI Framework Support

| Framework | useChat | useCompletion | useObject | MCP Apps |
| --- | --- | --- | --- | --- |
| React `@ai-sdk/react` | Yes | Yes | Yes | Yes |
| Vue.js `@ai-sdk/vue` | Yes | Yes | Yes | No |
| Svelte `@ai-sdk/svelte` | Yes (`Chat`) | Yes (`Completion`) | Yes (`StructuredObject`) | No |
| Angular `@ai-sdk/angular` | Yes (`Chat`) | Yes (`Completion`) | Yes (`StructuredObject`) | No |
| SolidJS (community, `kodehort/ai-sdk-solid`) | Yes | Yes | Yes | No |

## Notes

- Official framework examples live in `vercel/ai` under `examples/`: `ai-e2e-next` (Next.js), `nuxt-openai` (Nuxt), `sveltekit-openai` (SvelteKit), `angular` (Angular).
- This skill documents the React hooks (`@ai-sdk/react`).
- Source: https://ai-sdk.dev/docs/ai-sdk-ui/overview (ai@7.1.19, retrieved 2026-12-24)

## Related

- [useChat](./use-chat.md)
- [useCompletion](./use-completion.md)
- [useObject](./use-object.md)
- [Transport](./transport.md)
- [Stream Protocols](./stream-protocol.md)

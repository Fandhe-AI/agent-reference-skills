---
source: https://ai-sdk.dev/docs/ai-sdk-harnesses/ui
---

# Harnesses with AI SDK UI

Harness streams are compatible with AI SDK UI message streams: use `useChat()` on the client and stream a durable `HarnessAgent` from Next.js Route Handlers. The official routes only store `sessionId`, `sandboxId`, and `runId`, so they survive serverless timeouts, page reloads, and background retries.

## Signature / Usage

`next.config.ts`: `withDurableHarnessAgent` generates the `.well-known/harness-agent/v1/flow/route.js` queue handler route at dev startup and build time.

```ts
import { withDurableHarnessAgent } from '@ai-sdk/harness/next';
import type { NextConfig } from 'next';

const nextConfig: NextConfig = {
  serverExternalPackages: [
    '@workflow/world-local',
    '@workflow/world-vercel',
    '@vercel/sandbox',
  ],
};

export default withDurableHarnessAgent(nextConfig);
```

To define the queue route yourself, create `app/.well-known/harness-agent/v1/flow/route.ts` that imports the agent module(s) and exports `POST` from `createDurableHarnessAgentQueueHandler()` (`@ai-sdk/harness/agent`).

`lib/agent.ts` (use `@workflow/world-local` for local development):

```ts
import { HarnessAgent } from '@ai-sdk/harness/agent';
import { claudeCode } from '@ai-sdk/harness-claude-code';
import {
  createVercelNetworkSandboxSession,
  resumeVercelNetworkSandboxSession,
} from '@ai-sdk/sandbox-vercel';
import { createWorld } from '@workflow/world-vercel';

export const world = createWorld();

export const agent = new HarnessAgent({
  id: 'chat-assistant',
  harness: claudeCode,
  world,
  instructions: 'You are a helpful coding assistant.',
  getSandboxSession: async ({ sandboxId }) => {
    try {
      return await resumeVercelNetworkSandboxSession({ sandboxId });
    } catch {
      return createVercelNetworkSandboxSession({ sandboxId });
    }
  },
});
```

`lib/session-store.ts` (replace the map with persistent storage):

```ts
export type StoredSessionData = {
  sessionId: string;
  sandboxId: string;
  runId: string;
};

// Replace this with an actual persistent storage.
const sessions = new Map<string, StoredSessionData>();

export async function loadSessionData(
  chatId: string,
): Promise<StoredSessionData | undefined> {
  return sessions.get(chatId);
}

export async function storeSessionData(
  chatId: string,
  data: StoredSessionData,
): Promise<void> {
  sessions.set(chatId, data);
}
```

`lib/chat-owner.ts` (used by every route below):

Adapted (not in the official docs): records which user owns each chat ID; replace the map with persistent storage that claims an ID atomically and keeps the owner at least as long as its session data and sandbox.

```ts
const owners = new Map<string, string>();

export async function claimChat(
  chatId: string,
  userId: string,
): Promise<boolean> {
  const owner = owners.get(chatId);
  if (owner === undefined) {
    owners.set(chatId, userId);
    return true;
  }
  return owner === userId;
}

export async function isChatOwner(
  chatId: string,
  userId: string,
): Promise<boolean> {
  return owners.get(chatId) === userId;
}
```

`app/api/chat/route.ts`:

Adapted (not in the official docs): requires a signed-in user (`getSession` is your app's auth helper) and rejects a chat ID owned by another user.

```ts
import { getHarnessErrorMessage } from '@ai-sdk/harness/agent';
import {
  convertToModelMessages,
  createUIMessageStreamResponse,
  toUIMessageStream,
  type UIMessage,
} from 'ai';
import { agent } from '@/lib/agent';
import { getSession } from '@/lib/auth';
import { claimChat } from '@/lib/chat-owner';
import { loadSessionData, storeSessionData } from '@/lib/session-store';

export const maxDuration = 800;

export async function POST(request: Request) {
  const user = await getSession();
  if (user == null) {
    return new Response('Unauthorized', { status: 401 });
  }

  const body: {
    id?: string;
    messages: UIMessage[];
  } = await request.json();

  if (!body.id) {
    return new Response('Missing chat ID', { status: 400 });
  }

  if (!(await claimChat(body.id, user.userId))) {
    return new Response('Forbidden', { status: 403 });
  }

  const existing = await loadSessionData(body.id);
  const session =
    existing != null
      ? await agent.createSession(existing)
      : await agent.createSession({
          sessionId: body.id,
          sandboxId: `harness-${body.id}`,
        });

  if (existing == null) {
    await storeSessionData(body.id, {
      sessionId: session.sessionId,
      sandboxId: session.sandboxId,
      runId: session.runId,
    });
  }

  const messages = await convertToModelMessages(body.messages);
  const result = await agent.stream({ session, messages });

  return createUIMessageStreamResponse({
    stream: toUIMessageStream({
      stream: result.stream,
      onError: getHarnessErrorMessage,
      originalMessages: body.messages,
    }),
  });
}
```

`app/page.tsx`:

```tsx
'use client';

import { useChat } from '@ai-sdk/react';
import { DefaultChatTransport } from 'ai';
import { useState } from 'react';

export default function Page() {
  const [input, setInput] = useState('');
  const { error, messages, sendMessage, status } = useChat({
    id: 'example-chat',
    transport: new DefaultChatTransport({
      api: '/api/chat',
    }),
  });

  return (
    <>
      {messages.map(message => (
        <div key={message.id}>
          <strong>{message.role === 'user' ? 'You: ' : 'AI: '}</strong>
          {message.parts.map((part, index) => {
            if (part.type === 'text') {
              return <span key={index}>{part.text}</span>;
            }

            if (part.type.startsWith('tool-') || part.type === 'dynamic-tool') {
              return <pre key={index}>{JSON.stringify(part, null, 2)}</pre>;
            }

            return null;
          })}
        </div>
      ))}

      {error && <div>{error.message}</div>}

      <form
        onSubmit={event => {
          event.preventDefault();
          if (input.trim()) {
            sendMessage({ text: input });
            setInput('');
          }
        }}
      >
        <input
          value={input}
          onChange={event => setInput(event.target.value)}
          disabled={status !== 'ready'}
        />
        <button type="submit" disabled={status !== 'ready'}>
          Send
        </button>
      </form>
    </>
  );
}
```

## Options / Props

### Queue follow-up prompts and steer mid-turn

With a durable `world`, two extra routes let users act while a turn is running: `/api/chat/prompt` queues a follow-up turn, and `/api/chat/steer` redirects the current turn at the next step.

`app/api/chat/prompt/route.ts`:

Adapted (not in the official docs): requires a signed-in user and accepts only the owner of the chat ID.

```ts
import { agent } from '@/lib/agent';
import { getSession } from '@/lib/auth';
import { isChatOwner } from '@/lib/chat-owner';
import { loadSessionData } from '@/lib/session-store';

export async function POST(request: Request) {
  const user = await getSession();
  if (user == null) {
    return new Response('Unauthorized', { status: 401 });
  }

  const { id, prompt }: { id?: string; prompt?: string } = await request.json();
  if (!id || !prompt) {
    return new Response('Missing chat ID or prompt', { status: 400 });
  }

  if (!(await isChatOwner(id, user.userId))) {
    return new Response('Forbidden', { status: 403 });
  }

  const stored = await loadSessionData(id);
  if (stored == null) {
    return new Response('Session not found', { status: 404 });
  }

  const session = await agent.createSession(stored);
  const { submissionId } = await agent.prompt({ session, prompt });
  return Response.json({ submissionId });
}
```

`app/api/chat/steer/route.ts`:

Adapted (not in the official docs): requires a signed-in user and accepts only the owner of the chat ID.

```ts
import { agent } from '@/lib/agent';
import { getSession } from '@/lib/auth';
import { isChatOwner } from '@/lib/chat-owner';
import { loadSessionData } from '@/lib/session-store';

export async function POST(request: Request) {
  const user = await getSession();
  if (user == null) {
    return new Response('Unauthorized', { status: 401 });
  }

  const { id, prompt }: { id?: string; prompt?: string } = await request.json();
  if (!id || !prompt) {
    return new Response('Missing chat ID or prompt', { status: 400 });
  }

  if (!(await isChatOwner(id, user.userId))) {
    return new Response('Forbidden', { status: 403 });
  }

  const stored = await loadSessionData(id);
  if (stored == null) {
    return new Response('Session not found', { status: 404 });
  }

  const session = await agent.createSession(stored);
  const { submissionId } = await agent.steer({ session, prompt });
  return Response.json({ submissionId });
}
```

Call them with `fetch` while `useChat()` is streaming:

```tsx
async function sendWhileStreaming(kind: 'prompt' | 'steer', text: string) {
  await fetch(`/api/chat/${kind}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ id: 'example-chat', prompt: text }),
  });
}

// While `status === 'streaming'`:
// - `sendWhileStreaming('steer', 'Focus only on unit tests.')` redirects the
//   current turn at the next step.
// - `sendWhileStreaming('prompt', 'Now update the README.')` queues a follow-up
//   turn that runs automatically after the current turn finishes.
```

Both routes append to the durable session log, so the open `/api/chat` stream picks up the output without a second stream.

### Non-durable mode

Without `world` there is no queue route. Export a checkpoint with `agent.exportCheckpoint({ session, evict: true })` when the stream finishes and restore it with `createSession({ resumeFrom })`.

`lib/agent.ts`:

```ts
import { HarnessAgent } from '@ai-sdk/harness/agent';
import { claudeCode } from '@ai-sdk/harness-claude-code';
import {
  createVercelNetworkSandboxSession,
  resumeVercelNetworkSandboxSession,
} from '@ai-sdk/sandbox-vercel';

export const agent = new HarnessAgent({
  harness: claudeCode,
  // No world provided, therefore not durable.
  instructions: 'You are a helpful coding assistant.',
  getSandboxSession: async ({ sandboxId }) => {
    try {
      return await resumeVercelNetworkSandboxSession({ sandboxId });
    } catch {
      return createVercelNetworkSandboxSession({ sandboxId });
    }
  },
});
```

`lib/session-store.ts`:

```ts
import type { HarnessAgentNonDurableCheckpoint } from '@ai-sdk/harness/agent';

const checkpoints = new Map<string, HarnessAgentNonDurableCheckpoint>();

export async function loadSessionData(
  chatId: string,
): Promise<HarnessAgentNonDurableCheckpoint | undefined> {
  return checkpoints.get(chatId);
}

export async function storeSessionData(
  chatId: string,
  checkpoint: HarnessAgentNonDurableCheckpoint,
): Promise<void> {
  checkpoints.set(chatId, checkpoint);
}
```

`app/api/chat/route.ts`:

Adapted (not in the official docs): requires a signed-in user (`getSession` is your app's auth helper) and rejects a chat ID owned by another user.

```ts
import { getHarnessErrorMessage } from '@ai-sdk/harness/agent';
import {
  convertToModelMessages,
  createUIMessageStreamResponse,
  toUIMessageStream,
  type UIMessage,
} from 'ai';
import { agent } from '@/lib/agent';
import { getSession } from '@/lib/auth';
import { claimChat } from '@/lib/chat-owner';
import { loadSessionData, storeSessionData } from '@/lib/session-store';

export async function POST(request: Request) {
  const user = await getSession();
  if (user == null) {
    return new Response('Unauthorized', { status: 401 });
  }

  const body: { id?: string; messages: UIMessage[] } = await request.json();
  if (!body.id) {
    return new Response('Missing chat ID', { status: 400 });
  }

  if (!(await claimChat(body.id, user.userId))) {
    return new Response('Forbidden', { status: 403 });
  }

  const chatId = body.id;
  const checkpoint = await loadSessionData(chatId);
  const session = await agent.createSession({
    sessionId: chatId,
    sandboxId: `harness-${chatId}`,
    resumeFrom: checkpoint, // Undefined if it's a new session.
  });

  const messages = await convertToModelMessages(body.messages);
  const result = await agent.stream({ session, messages });

  return createUIMessageStreamResponse({
    stream: toUIMessageStream({
      stream: result.stream,
      onError: getHarnessErrorMessage,
      originalMessages: body.messages,
      onEnd: async () => {
        const nextCheckpoint = await agent.exportCheckpoint({
          session,
          evict: true,
        });
        await storeSessionData(chatId, nextCheckpoint);
      },
    }),
  });
}
```

## Notes

- Stability: harness packages are experimental.
- Security (adapted from the official examples): the official chat, prompt, and steer routes select the session and sandbox from the client-supplied `id` without authentication or an ownership check. The routes here add both; `getSession` from `@/lib/auth` is your app's auth helper and returns `{ userId }` or `null`. The official client uses the fixed id `'example-chat'`, which only its first user can claim, so use a unique, unguessable chat ID per conversation.
- If the World implementation does not encrypt storage by default, configure encryption. When persisting checkpoints, set `WORKFLOW_ENCRYPTION_SECRET` to a 32-byte base64 secret (for example, `openssl rand -base64 32`) shared by all processes that export and resume them.
- With `HarnessV1` adapters the V1 API still applies; see [Migrating from V1 to V2](./harness-migration-v1-to-v2.md).
- Source: https://ai-sdk.dev/docs/ai-sdk-harnesses/ui (ai@7.1.19, retrieved 2026-12-24)
- Distance: HTTP framework integration (hono, fastify, nextjs-app, tanstack-start) is covered by those skills.

## Related

- [HarnessAgent](./harness-agent.md)
- [Harness terminal UI](./harness-terminal-ui.md)
- [useChat](../ui/use-chat.md)

---
source: https://ai-sdk.dev/cookbook/guides/durable-agent-dts
---

# Durable Agent with Azure Durable Task Scheduler

A support agent whose model steps and tool executions run on an Azure Durable Task worker (`ai-sdk-azure-durable-task`), with a Next.js chat that submits runs, shows an approval gate for a demo credit receipt, and reconnects after a page refresh. The example issues demo credit receipts only; no money moves.

Install (Node.js 22.15 or later, npm, Docker, a Next.js App Router app with TypeScript and the `@/*` alias, and `OPENAI_API_KEY` for the worker). The extension is a public preview (version `1.0.1`; a `1.x` number is not General Availability) with peer range `>=6.0.303 <8.0.0`; this example uses SDK 6, so keep the React and provider packages on compatible majors:

```bash
npm install ai@6 @ai-sdk/react@3 @ai-sdk/openai@3 zod pg@8 redis@5 server-only \
  ai-sdk-azure-durable-task \
  @microsoft/durabletask-js @microsoft/durabletask-js-azuremanaged
npm install --save-dev tsx typescript @types/node @types/pg
```

Start the local services. Use this variant, not the basic emulator command: it enables the named task hub `vercel-ai` and binds the unauthenticated emulator to loopback. The dashboard is at http://localhost:8082 and the scheduler endpoint is `http://localhost:8080`. PostgreSQL stores conversation history and pending decisions; Redis stores UI stream events shared by the worker and web app (process-local stores would break recovery across the two processes).

```bash
docker run --name dts-ai -d -e DTS_USE_DYNAMIC_TASK_HUBS=true \
  -p 127.0.0.1:8080:8080 -p 127.0.0.1:8082:8082 \
  mcr.microsoft.com/dts/dts-emulator:latest
docker run --name dts-ai-postgres -d \
  -e POSTGRES_PASSWORD=local-demo-only -e POSTGRES_DB=durable_ai \
  -p 127.0.0.1:5432:5432 postgres:17
docker run --name dts-ai-redis -d -p 127.0.0.1:6379:6379 redis:7
```

Supply these environment variables to both processes (the password is for the isolated local demo only; the worker also needs `OPENAI_API_KEY`, never through a `NEXT_PUBLIC_` variable; a standalone `tsx` worker needs the variables from its shell or process supervisor):

```text
DTS_ENDPOINT=http://localhost:8080
DTS_TASKHUB=vercel-ai
DATABASE_URL=postgresql://postgres:local-demo-only@localhost:5432/durable_ai
REDIS_URL=redis://localhost:6379
```

Shared state module imported by both processes (the application owns the pool and Redis connection; adapter `close()` methods do not close them):

```ts
// lib/durable-state.ts
import pg from 'pg';
import { createClient } from 'redis';
import {
  PostgresHistoryStore,
  PostgresDecisionStore,
} from 'ai-sdk-azure-durable-task/stores/postgres';
import { RedisStreamBroker } from 'ai-sdk-azure-durable-task/streaming/redis';

export const agentName = 'cookbook_support';
export const endpoint = process.env.DTS_ENDPOINT ?? 'http://localhost:8080';
export const taskhub = process.env.DTS_TASKHUB ?? 'vercel-ai';

export async function openState() {
  const scope = { namespace: 'durable-agent-cookbook', tenantId: 'local-demo' };
  const pool = new pg.Pool({ connectionString: process.env.DATABASE_URL! });
  const redis = createClient({ url: process.env.REDIS_URL! });
  pool.on('error', error => console.error('PostgreSQL error', error.message));
  redis.on('error', error => console.error('Redis error', error.message));
  const historyStore = new PostgresHistoryStore({
    ...scope,
    pool,
  });
  const decisionStore = new PostgresDecisionStore({
    ...scope,
    pool,
  });
  const broker = new RedisStreamBroker({
    ...scope,
    client: redis,
    maxLength: 10_000,
  });
  async function close() {
    await Promise.allSettled([
      pool.end(),
      redis.isOpen ? redis.quit() : Promise.resolve(),
    ]);
  }
  try {
    await redis.connect();
    await Promise.all([
      historyStore.initialize(),
      decisionStore.initialize(),
      broker.probe(),
    ]);
    return { historyStore, decisionStore, broker, close };
  } catch (error) {
    await close();
    throw error;
  }
}
```

Define the agent and start the worker. Durable tools receive a stable effect key in `options.durable.idempotencyKey`; the `toolApproval` rule requires approval before issuing a receipt, and the gate can stay parked for up to seven days. Run `npx tsx worker.mts` in a separate terminal and leave it running:

```ts
// worker.mts
import { openai } from '@ai-sdk/openai';
import { z } from 'zod';
import {
  DurableTaskAgent,
  durableTool,
  ToolExecution,
  ToolPolicy,
} from 'ai-sdk-azure-durable-task';
import { createWorker } from 'ai-sdk-azure-durable-task/worker';
import { agentName, endpoint, taskhub, openState } from './lib/durable-state';

const state = await openState();
const settings = {
  model: openai('gpt-4.1-mini'),
  instructions:
    'Help with demo credits. Call credit when asked, then summarize the result.',
  tools: {
    credit: durableTool({
      description:
        'Issue a demo credit receipt after human approval. No money moves.',
      inputSchema: z.object({ amount: z.number().positive().max(500) }),
      policy: new ToolPolicy({ execution: ToolExecution.DURABLE }),
      execute: async ({ amount }, options) => ({
        amount,
        receiptId: `demo-${options.durable.idempotencyKey}`,
      }),
    }),
  },
};
const agent = new DurableTaskAgent({
  name: agentName,
  ...settings,
  historyStore: state.historyStore,
  decisionStore: state.decisionStore,
  streamPublisher: state.broker,
  toolApproval: { credit: 'user-approval' },
  approvalTimeoutMs: 7 * 24 * 60 * 60 * 1000,
});
const service = createWorker({
  endpoint,
  taskhub,
  credential: null,
  register: worker => {
    agent.register(worker);
  },
});
await service.start();

let stopping = false;
async function shutdown() {
  if (stopping) return;
  stopping = true;
  try {
    await service.stop();
  } finally {
    await state.close();
  }
}
process.once('SIGINT', () => {
  void shutdown();
});
process.once('SIGTERM', () => {
  void shutdown();
});
```

To wrap an existing `ToolLoopAgent` instead, replace the `new DurableTaskAgent(...)` definition with the following. For AI SDK releases without a public `ToolLoopAgent.settings` getter, including SDK 6, keep `...settings` explicitly (the wrapper reads public tools but not private model or instruction fields); with an `ai` release that has the getter, `attachDurability` inherits supported settings and `...settings` can be omitted (do not assume the getter exists in older releases). Register the returned durable agent on the worker; `nativeAgent.generate()` / `.stream()` still run without durability.

```ts
import { ToolLoopAgent } from 'ai';
import { attachDurability } from 'ai-sdk-azure-durable-task';

const nativeAgent = new ToolLoopAgent(settings);
const agent = attachDurability(nativeAgent, {
  name: agentName,
  ...settings,
  historyStore: state.historyStore,
  decisionStore: state.decisionStore,
  streamPublisher: state.broker,
  toolApproval: { credit: 'user-approval' },
  approvalTimeoutMs: 7 * 24 * 60 * 60 * 1000,
});
```

Route-side client. Next.js routes are thin Node.js clients only, never Edge: a separate long-lived Node.js worker executes orchestrations, model steps and tools, so do not start workers in route handlers. Only the `/transport` entry point belongs in the browser. The routes below are for a single-user localhost tutorial only (`npm run dev -- --hostname 127.0.0.1`); before deployment add authentication, CSRF protection, tenant-scoped run ownership checks and reviewer authorization to every route.

```ts
// lib/durable-client.ts
import 'server-only';
import { DurableTaskAzureManagedClientBuilder } from '@microsoft/durabletask-js-azuremanaged';
import { createDurableClient } from 'ai-sdk-azure-durable-task/client';
import { agentName, endpoint, taskhub, openState } from './durable-state';

async function connect() {
  const state = await openState();
  const sdk = new DurableTaskAzureManagedClientBuilder()
    .endpoint(endpoint, taskhub, null)
    .build();
  const client = createDurableClient(sdk, {
    name: agentName,
    historyStore: state.historyStore,
    decisionStore: state.decisionStore,
    streamSubscriber: state.broker,
  });
  return { client, sdk, ...state };
}
let connection: ReturnType<typeof connect> | undefined;
export function getDurableClient() {
  return (connection ??= connect().catch(error => {
    connection = undefined;
    throw error;
  }));
}
```

Submit a chat turn (text only; the receipt binds retries to the same submitted content):

```ts
// app/api/runs/route.ts
import { createHash } from 'node:crypto';
import { z } from 'zod';
import { bindRunReceipt } from 'ai-sdk-azure-durable-task/client';
import { getDurableClient } from '@/lib/durable-client';

export const runtime = 'nodejs';
export const dynamic = 'force-dynamic';
const hash = (value: string) =>
  createHash('sha256').update(value).digest('hex');

export async function POST(request: Request) {
  const { prompt, threadId } = z
    .object({
      prompt: z.string().min(1).max(16_000),
      threadId: z.string().min(1).max(200),
    })
    .parse(await request.json());
  const key = request.headers.get('idempotency-key');
  if (!key || key.length > 200) {
    return Response.json(
      { error: 'A stable idempotency-key is required' },
      { status: 400 },
    );
  }
  const instanceId = `support-${hash(threadId)}`;
  const turnId = hash(key);
  const { client, historyStore } = await getDurableClient();
  await bindRunReceipt(historyStore, `${instanceId}:${turnId}`, prompt);
  const handle = await client.runSession(prompt, {
    instanceId,
    threadId,
    turnId,
    reuseExisting: true,
  });
  return Response.json(
    {
      instanceId: handle.instanceId,
      turnId: handle.turnId,
    },
    { status: 202 },
  );
}
```

Reconnect the stream (a reader timeout or disconnect does not cancel the durable session):

```ts
// app/api/runs/[id]/stream/route.ts
import { getDurableClient } from '@/lib/durable-client';

export const runtime = 'nodejs';
export const dynamic = 'force-dynamic';
export const maxDuration = 300;

export async function GET(
  request: Request,
  { params }: { params: Promise<{ id: string }> },
) {
  const { id } = await params;
  const query = new URL(request.url).searchParams;
  const cursor = Number(query.get('cursor') ?? '0');
  if (!Number.isSafeInteger(cursor) || cursor < 0) {
    return Response.json({ error: 'Invalid cursor' }, { status: 400 });
  }
  const { client } = await getDurableClient();
  return client
    .reconnect(id, {
      turnId: query.get('turnId') ?? undefined,
    })
    .toUIMessageStreamResponse({
      cursor,
      signal: request.signal,
      readerTimeoutSeconds: 240,
      resolvedApprovalToken: query.get('resolvedApprovalToken') ?? undefined,
      resolvedApprovalTokens: query.get('resolvedApprovalTokens')?.split(','),
    });
}
```

Accept an approval for the exact displayed gate (a run ID alone is not permission to approve):

```ts
// app/api/runs/[id]/decisions/route.ts
import { z } from 'zod';
import { getDurableClient } from '@/lib/durable-client';

export const runtime = 'nodejs';
const decision = z
  .object({
    approvalToken: z.string().min(1).max(64),
    approved: z.boolean(),
    reason: z.string().max(2000).optional(),
  })
  .strict();

export async function POST(
  request: Request,
  { params }: { params: Promise<{ id: string }> },
) {
  const { id } = await params;
  const input = decision.parse(await request.json());
  await (await getDurableClient()).client.approvePending(id, input);
  return Response.json({ accepted: true }, { status: 202 });
}
```

Expose run status with the persisted pending decision so the application can display its full input before approval:

```ts
// app/api/runs/[id]/route.ts
import { getDurableClient } from '@/lib/durable-client';

export const runtime = 'nodejs';
export const dynamic = 'force-dynamic';

export async function GET(
  _request: Request,
  { params }: { params: Promise<{ id: string }> },
) {
  const { id } = await params;
  const { client, sdk } = await getDurableClient();
  if (!(await sdk.getOrchestrationState(id, false))) {
    return Response.json({ error: 'Run not found' }, { status: 404 });
  }
  const handle = client.reconnect(id);
  return Response.json(
    {
      instanceId: id,
      status: await handle.customStatus(),
      pendingDecision: await handle.pendingDecision(),
    },
    { headers: { 'cache-control': 'private, no-store' } },
  );
}
```

Connect `useChat` and persist both messages and the complete transport cursor; `resume: true` reconnects instead of scheduling a replacement run:

Adapted (not in the official docs): the run identity (`instanceId` / `turnId`) is saved at once in a separate `sessionStorage` entry with the position reset to 0, while messages and the advancing cursor are saved together only while no response is streaming, so a reload mid-turn reconnects to the running turn and replays it from 0 without a cursor ahead of the saved messages. The submitted user message is also saved at send time in a `:pending` entry, restored on reload only when a run identity exists, and removed by the next idle snapshot.

```tsx
// app/page.tsx
'use client';

import { useEffect, useRef, useState, type FormEvent } from 'react';
import { useChat } from '@ai-sdk/react';
import {
  isToolUIPart,
  lastAssistantMessageIsCompleteWithApprovalResponses,
  type UIMessage,
} from 'ai';
import {
  DurableChatTransport,
  type DurableUiCursor,
} from 'ai-sdk-azure-durable-task/transport';

type Cache = {
  id: string;
  messages: UIMessage[];
  cursors?: Record<string, DurableUiCursor>;
};
const cacheKey = 'durable-support-chat';
const runKey = `${cacheKey}:run`;
const pendingKey = `${cacheKey}:pending`;

export default function Page() {
  const [cache, setCache] = useState<Cache | null>(null);
  useEffect(() => {
    const saved = sessionStorage.getItem(cacheKey);
    const next: Cache = saved
      ? JSON.parse(saved)
      : { id: crypto.randomUUID(), messages: [] };
    // A run started after the last idle snapshot is known only by identity:
    // reconnect to it and replay from position 0.
    const runs: Record<string, DurableUiCursor> = JSON.parse(
      sessionStorage.getItem(runKey) ?? '{}',
    );
    const run = runs[next.id];
    const known = next.cursors?.[next.id];
    if (
      run &&
      (known?.instanceId !== run.instanceId || known?.turnId !== run.turnId)
    ) {
      next.cursors = { ...next.cursors, [next.id]: run };
      // The user message sent for that run is not in the idle snapshot yet.
      const pending: Record<string, string> = JSON.parse(
        sessionStorage.getItem(pendingKey) ?? '{}',
      );
      if (pending[next.id]) {
        next.messages = [
          ...next.messages,
          {
            id: crypto.randomUUID(),
            role: 'user',
            parts: [{ type: 'text', text: pending[next.id] }],
          },
        ];
      }
    }
    setCache(next);
  }, []);
  return cache ? <Chat cache={cache} /> : <p>Loading chat…</p>;
}

function Chat({ cache }: { cache: Cache }) {
  const [input, setInput] = useState('');
  const [responding, setResponding] = useState(false);
  const [actionError, setActionError] = useState<string>();
  const cursors = useRef<Record<string, DurableUiCursor>>(
    cache.cursors ?? {},
  );
  const [transport] = useState(
    () =>
      new DurableChatTransport({
        api: '/api/runs',
        storage: {
          get: id => cursors.current[id],
          set: (id, cursor) => {
            const previous = cursors.current[id];
            cursors.current[id] = cursor;
            if (
              previous?.instanceId !== cursor.instanceId ||
              previous?.turnId !== cursor.turnId
            ) {
              sessionStorage.setItem(
                runKey,
                JSON.stringify({ [id]: { ...cursor, cursor: 0 } }),
              );
            }
          },
        },
      }),
  );
  const chat = useChat({
    id: cache.id,
    messages: cache.messages,
    transport,
    resume: true,
    sendAutomaticallyWhen: lastAssistantMessageIsCompleteWithApprovalResponses,
  });
  const { messages, status, error, sendMessage } = chat;
  const busy = status === 'submitted' || status === 'streaming';
  useEffect(() => {
    if (busy) return;
    sessionStorage.setItem(
      cacheKey,
      JSON.stringify({
        id: cache.id,
        messages,
        cursors: { ...cursors.current },
      }),
    );
    sessionStorage.removeItem(pendingKey);
  }, [cache.id, messages, busy]);
  const waiting = messages.some(message =>
    message.parts.some(
      part => isToolUIPart(part) && part.state === 'approval-requested',
    ),
  );

  async function approve(id: string, approved: boolean) {
    setResponding(true);
    setActionError(undefined);
    try {
      await chat.stop();
      await chat.addToolApprovalResponse({ id, approved });
    } catch (error) {
      setActionError(
        error instanceof Error ? error.message : 'Approval failed',
      );
    } finally {
      setResponding(false);
    }
  }
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!input.trim() || busy || waiting || responding) return;
    const text = input.trim();
    setInput('');
    setActionError(undefined);
    sessionStorage.setItem(pendingKey, JSON.stringify({ [cache.id]: text }));
    try {
      await sendMessage({ text });
    } catch (error) {
      setActionError(error instanceof Error ? error.message : 'Message failed');
    }
  }
  return (
    <main>
      <h1>Durable support agent</h1>
      {messages.map(message => (
        <article key={message.id}>
          <strong>{message.role}</strong>
          {message.parts.map((part, index) => {
            if (part.type === 'text') return <p key={index}>{part.text}</p>;
            if (!isToolUIPart(part)) return null;
            return (
              <div key={part.toolCallId}>
                <pre>{JSON.stringify(part.input, null, 2)}</pre>
                {part.state === 'approval-requested' && (
                  <>
                    <button
                      disabled={responding}
                      onClick={() => void approve(part.approval.id, true)}
                    >
                      Approve
                    </button>
                    <button
                      disabled={responding}
                      onClick={() => void approve(part.approval.id, false)}
                    >
                      Deny
                    </button>
                  </>
                )}
                {part.state === 'output-available' && (
                  <pre>{JSON.stringify(part.output, null, 2)}</pre>
                )}
                {part.state === 'output-denied' && (
                  <p>Tool execution denied.</p>
                )}
                {part.state === 'output-error' && <p>{part.errorText}</p>}
              </div>
            );
          })}
        </article>
      ))}
      {(actionError || error) && (
        <p role="alert">{actionError ?? error?.message}</p>
      )}
      <form onSubmit={submit}>
        <input
          aria-label="Message"
          value={input}
          onChange={event => setInput(event.target.value)}
        />
        <button disabled={busy || waiting || responding || !input.trim()}>
          Send
        </button>
      </form>
    </main>
  );
}
```

At-least-once execution: durable activities execute at least once, so a worker can mutate an external system and crash before recording success. For a real credit API use an idempotent mutation and keep the approval rule (the downstream service must atomically deduplicate by that key and return the original result for repeated attempts; a header alone is not an exactly-once guarantee):

```ts
const credit = durableTool({
  inputSchema: z.object({ amount: z.number().positive().max(500) }),
  policy: new ToolPolicy({ execution: ToolExecution.DURABLE }),
  execute: async ({ amount }, options) => {
    const response = await fetch(process.env.CREDIT_API_URL!, {
      method: 'POST',
      headers: {
        'content-type': 'application/json',
        'idempotency-key': options.durable.idempotencyKey,
      },
      body: JSON.stringify({ amount }),
    });
    if (!response.ok) throw new Error(`Credit API failed: ${response.status}`);
    return response.json();
  },
});
```

## Notes

- Source: https://ai-sdk.dev/cookbook/guides/durable-agent-dts (ai@7.1.19, retrieved 2026-12-24; only the links to the reference page changed since 7.1.4, to `/providers/adapters/azure-durable-task`). Added in 7.1.4; the guide is written against AI SDK 6 and the preview package `ai-sdk-azure-durable-task` (peer range `>=6.0.303 <8.0.0`); the package is not part of the AI SDK and was not verified here. Reference: `references/workflow-harnesses/azure-durable-task.md`.
- Try interruption and recovery: start DTS, PostgreSQL, Redis, the worker and Next.js; ask "Issue a demo credit for 150."; wait for the approval buttons and inspect the parked run in the DTS dashboard; stop the worker with Ctrl+C and refresh the browser (the pending gate remains); restart `npx tsx worker.mts` with the same configuration; approve the displayed operation to get the demo receipt and summary; a further message joins the same durable conversation.
- The extension uses committed-step streaming: model output is published after the model checkpoint commits, not as each provider token arrives; refreshing replays retained UI events and does not rerun committed model steps. Stopping the chat reader before sending approval avoids a race with an SSE connection still closing at the gate; it does not stop the durable run.
- `sessionStorage` survives a refresh in the same tab, not closing it. In production persist messages server-side, scope all cache keys to the signed-in user and tenant, and clear them on sign-out; with no message cache, reset the stream cursor to zero and rebuild from retained events. The per-tool effect key (`options.durable.idempotencyKey`) is distinct from the submission's `idempotency-key` header, which deduplicates scheduling a turn; approval authorizes an operation but does not make its effects exactly once.
- Adapted from the official guide: the guide's code saves the cursor immediately in the transport `storage.set` callback while `messages` are saved afterwards in a separate `useEffect`, so a reload in between could resume from a cursor ahead of the saved messages and miss unsaved output. Here `set` updates an in-memory ref and, only when `instanceId` / `turnId` changes, saves that identity with `cursor: 0` in a separate entry; the effect writes messages and the advancing cursors as one snapshot only when `status` is not `submitted` / `streaming`. On load a run absent from the snapshot is restored from position 0 (so a reload right after sending still reconnects with `resume: true`), otherwise the consistent snapshot wins. The submitted user message is also written at send time to a separate `:pending` entry; on load it is appended to the restored messages only when a run identity exists for that chat (a reload before the run started drops it), and the idle snapshot that now contains it removes the entry. In production persist messages server-side so they are saved together with the cursor.
- Move to production: use Azure Managed Durable Task Scheduler instead of the emulator (`credential: null` is emulator-only) with the endpoint and Azure credentials on both client and worker; run the worker as a supervised long-lived Node.js service with graceful shutdown; use shared persistent PostgreSQL and Redis with TLS, tenant isolation, backups and retention covering approval and reconnection windows (the local Docker commands configure no durable volumes or production security); add authenticated ownership checks to submission, status, streaming and decisions and require reviewer permissions for approval; handle invalid input, expired stream cursors (HTTP 410), stale approval tokens and receipt conflicts explicitly; keep compatible worker versions for in-flight runs, configure session limits and retention, and call a session handle's `finish()` when the conversation is closed.

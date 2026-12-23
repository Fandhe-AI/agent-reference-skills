---
source: https://ai-sdk.dev/cookbook/next/compact-agent-context-with-summaries
---

# Compact Agent Context with Summaries

A `ToolLoopAgent` appends every tool call and tool result to its message history, so a long run can outgrow the context window. This recipe compacts the history between steps by replacing older messages with a summary once the context crosses a token threshold. Helpers (all work on `ModelMessage[]`): `tokenUsage` (real context size), `splitMessages` (cut without separating a tool call from its result), `extractSummary` / `createSummaryMessage` (update one summary instead of stacking them), `validateModelMessages` (check the rewritten history before the provider does).

## Agent that reads large tool results (`ai/agent.ts`)

```ts
import { anthropic } from '@ai-sdk/anthropic';
import { ToolLoopAgent, isStepCount, tool } from 'ai';
import { readFileSync } from 'node:fs';
import { z } from 'zod';

const chapters = readFileSync('data/guide.md', 'utf-8')
  .split(/^(?=#### Chapter)/m)
  .slice(1);

const readChapter = tool({
  description: `Read one chapter of the web development guide. There are ${chapters.length} chapters.`,
  inputSchema: z.object({
    chapter: z.number().int().min(1).max(chapters.length),
  }),
  execute: async ({ chapter }) => chapters[chapter - 1],
});

export const agent = new ToolLoopAgent({
  model: anthropic('claude-sonnet-5-5'),
  instructions:
    'You are a research assistant. Read one chapter per step. ' +
    'Write down the key points of each chapter before you read the next one.',
  tools: { readChapter },
  stopWhen: isStepCount(30),
});
```

## Summarize older messages (`ai/agent.ts`)

`keepRecentExchanges: 2` keeps the last two exchanges verbatim. A single agent run has one user message, so `keepCurrentTurn: false` lets `splitMessages` move earlier steps into `older`; the original user message then becomes part of `older`, so the summary instructions must tell the model to keep the user's request.

```ts
import {
  createSummaryMessage,
  extractSummary,
  generateText,
  splitMessages,
  type ModelMessage,
} from 'ai';

async function summarizeOlderMessages(messages: ModelMessage[]) {
  const { system, custom, older, recent } = splitMessages({
    messages,
    keepRecentExchanges: 2,
    keepCurrentTurn: false,
  });

  if (older.length === 0) return messages;

  const { summary: previousSummary, messages: toSummarize } =
    extractSummary(older);

  const { text } = await generateText({
    model: anthropic('claude-haiku-5-5'),
    instructions:
      'Summarize the conversation so that the assistant can continue its task. ' +
      'Keep the request of the user and every finding the assistant needs to answer it.',
    messages: [
      ...(previousSummary ? [previousSummary] : []),
      ...toSummarize,
      { role: 'user', content: 'Write the updated summary.' },
    ],
  });

  return [...system, ...custom, createSummaryMessage(text), ...recent];
}
```

## Data part for the client (`ai/agent.ts`)

```ts
import type { InferUITools, UIMessage } from 'ai';

const tools = { readChapter };

export type AgentUIMessage = UIMessage<
  never,
  { compaction: { messagesBefore: number; messagesAfter: number } },
  InferUITools<typeof tools>
>;
```

## Compact in prepareStep (`ai/agent.ts`)

`messages` returned from `prepareStep` become the history for that step and all later steps. `usage.last?.inputTokens` is the context size of the previous step. `tokenUsage` holds the usage of one run and `writer` belongs to one stream, so create the agent per request.

```ts
import {
  ToolLoopAgent,
  isStepCount,
  tokenUsage,
  validateModelMessages,
  type UIMessageStreamWriter,
} from 'ai';

const COMPACT_AFTER_TOKENS = 8000;

export function createAgent(writer: UIMessageStreamWriter<AgentUIMessage>) {
  const usage = tokenUsage();

  return new ToolLoopAgent({
    model: anthropic('claude-sonnet-5-5'),
    instructions:
      'You are a research assistant. Read one chapter per step. ' +
      'Write down the key points of each chapter before you read the next one.',
    tools,
    stopWhen: isStepCount(30),
    onStepEnd: usage.onStepEnd,
    prepareStep: async ({ messages }) => {
      if ((usage.last?.inputTokens ?? 0) < COMPACT_AFTER_TOKENS) return;

      const compacted = await summarizeOlderMessages(messages);

      const checked = validateModelMessages({
        messages: compacted,
        previousMessages: messages,
      });

      if (!checked.valid) {
        throw new Error(checked.issues.map(issue => issue.message).join('\n'));
      }

      writer.write({
        type: 'data-compaction',
        data: {
          messagesBefore: messages.length,
          messagesAfter: compacted.length,
        },
      });

      return { messages: checked.messages };
    },
  });
}
```

`COMPACT_AFTER_TOKENS` is `8000` only so compaction shows within a short run; in production set it close to the context window of your model.

## Route handler (`app/api/chat/route.ts`)

```ts
import { createAgent, type AgentUIMessage } from '@/ai/agent';
import {
  createAgentUIStream,
  createUIMessageStream,
  createUIMessageStreamResponse,
} from 'ai';

export async function POST(request: Request) {
  const { messages } = await request.json();

  const stream = createUIMessageStream<AgentUIMessage>({
    execute: async ({ writer }) => {
      writer.merge(
        await createAgentUIStream({
          agent: createAgent(writer),
          uiMessages: messages,
        }),
      );
    },
  });

  return createUIMessageStreamResponse({ stream });
}
```

## Chat page (`app/page.tsx`)

The UI messages on the client stay complete after a compaction.

```tsx
'use client';

import type { AgentUIMessage } from '@/ai/agent';
import { useChat } from '@ai-sdk/react';
import { useState } from 'react';

export default function Chat() {
  const [input, setInput] = useState('');
  const { messages, sendMessage } = useChat<AgentUIMessage>();

  return (
    <div>
      {messages.map(message => (
        <div key={message.id}>
          <strong>{message.role}:</strong>
          {message.parts.map((part, index) => {
            switch (part.type) {
              case 'text':
                return <span key={index}>{part.text}</span>;
              case 'tool-readChapter':
                return (
                  <div key={index}>Read chapter {part.input?.chapter}</div>
                );
              case 'data-compaction':
                return (
                  <div key={index}>
                    Context compacted: {part.data.messagesBefore} messages into{' '}
                    {part.data.messagesAfter}
                  </div>
                );
            }
          })}
        </div>
      ))}
      <form
        onSubmit={event => {
          event.preventDefault();
          sendMessage({ text: input });
          setInput('');
        }}
      >
        <input value={input} onChange={event => setInput(event.target.value)} />
      </form>
    </div>
  );
}
```

## Notes

- The Anthropic provider reads its API key from the environment; the chapters are read from `data/guide.md`.
- The route handler shown accepts client-supplied `messages` and has no authentication or rate limiting; add both before exposing it.
- With a 22-chapter guide the official run takes 23 steps and compacts twice.
- Source: https://ai-sdk.dev/cookbook/next/compact-agent-context-with-summaries (ai@7.1.19, retrieved 2026-12-24)

## Related

- [Compact Agent Context with prepareStep](./agent-context-compaction.md)
- [Compaction](../references/core/compaction.md)
- [Loop control](../references/agents/loop-control.md)

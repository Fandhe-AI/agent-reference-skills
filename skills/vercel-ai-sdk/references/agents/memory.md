---
source: https://ai-sdk.dev/docs/agents/memory
---

# Memory

Memory lets your agent save information and recall it later. Without memory, every conversation starts fresh. With memory, your agent builds context over time, recalls previous interactions, and adapts to the user.

## Signature / Usage

Anthropic Memory Tool (provider-defined tool; you provide `execute`):

```ts
import { anthropic } from '@ai-sdk/anthropic';
import { ToolLoopAgent } from 'ai';

const memory = anthropic.tools.memory_20250818({
  execute: async action => {
    // `action` contains `command`, `path`, and other fields
    // depending on the command (view, create, str_replace,
    // insert, delete, rename).
    // Implement your storage backend here.
    // Return the result as a string.
  },
});

const agent = new ToolLoopAgent({
  model: 'anthropic/claude-haiku-5.5',
  tools: { memory },
});

const result = await agent.generate({
  prompt: 'Remember that my favorite editor is Neovim',
});
```

### Three Approaches

| Approach | Effort | Flexibility | Provider Lock-in |
| --- | --- | --- | --- |
| Provider-Defined Tools | Low | Medium | Yes |
| Memory Providers | Low | Low | Depends on memory provider |
| Custom Tool | High | High | No |

#### Provider-Defined Tools

Provider-defined tools are tools where the provider specifies the tool's `inputSchema` and `description`, but you provide the `execute` function. The model has been trained to use these tools, which can result in better performance compared to custom tools.

The Anthropic Memory Tool gives Claude a structured interface for managing a `/memories` directory. The tool receives structured commands (`view`, `create`, `str_replace`, `insert`, `delete`, `rename`), each with a `path` scoped to `/memories`. Your `execute` function maps these to your storage backend. Use it when you want memory with minimal implementation effort and are already using Anthropic models; the tradeoff is provider lock-in.

#### Memory Providers

Providers that wrap an external memory service and expose it through the AI SDK's standard interface. Memory storage, retrieval, and injection happen transparently.

| Provider | Package | Notes |
| --- | --- | --- |
| Letta | `@letta-ai/vercel-ai-sdk-provider` | Persistent long-term memory; agent created on Letta's platform (cloud or self-hosted). `lettaCloud()` model, `providerOptions.letta.agent.id`, built-in tools via `lettaCloud.tool('core_memory_append')` etc. |
| Mem0 | `@mem0/vercel-ai-provider` | Memory layer over any supported LLM provider. `createMem0({ provider, mem0ApiKey, apiKey })`; explicit `addMemories` / `retrieveMemories`. |
| Supermemory | `@supermemory/tools` | `supermemoryTools(apiKey)` from `@supermemory/tools/ai-sdk`; gives the model `addMemory` and `searchMemories`. Works with any AI SDK provider. |
| Hindsight | `@vectorize-io/hindsight-ai-sdk`, `@vectorize-io/hindsight-client` | Five tools: `retain`, `recall`, `reflect`, `getMentalModel`, `getDocument`. `createHindsightTools({ client, bankId })`. Self-hosted with Docker or cloud. |
| Redis Agent Memory | `@redis/vercel-ai-sdk` | Managed memory layer combining session history with long-term memories. `createRedisAgentMemory({ serverUrl, storeId, apiKey, model })`; `memory.model({ scope, assistantId })` wraps a configured model, `memory.tools({ scope })` exposes memory tools such as `search_memories` and `create_memories`. |
| Upstash AgentKit | `@upstash/agentkit-ai-sdk` | Long-term memory in Upstash Redis. `createMemoryTools({ userId })` provides `recall_memory` and `save_memory` tools, so the model decides what to save and when to look it up. Recall runs on Upstash Redis Search, so no separate vector database is needed. Works with any AI SDK provider. |
| MongoDB | `@mongodb-developer/vercel-ai-memory` | MongoDB Atlas-backed memory with five tiers: Session, Semantic, Procedural, Episodic, Scratchpad. `createMongoDBMemory({ uri, embedder })`. |
| Membase | `@membaseai/vercel-ai-sdk` | The user's own long-term memory through `membase_search`, `membase_save`, `membase_profile`. Hosted or local engine. |

```ts
import { createMem0 } from '@mem0/vercel-ai-provider';
import { ToolLoopAgent } from 'ai';

const mem0 = createMem0({
  provider: 'openai',
  mem0ApiKey: process.env.MEM0_API_KEY,
  apiKey: process.env.OPENAI_API_KEY,
});

const agent = new ToolLoopAgent({
  model: mem0('gpt-6-astra', { user_id: 'user-123' }),
});

const { text } = await agent.generate({
  prompt: 'Remember that my favorite editor is Neovim',
});
```

```ts
import { createMongoDBMemory } from '@mongodb-developer/vercel-ai-memory';
import { openai } from '@ai-sdk/openai';
import { ToolLoopAgent, isLoopFinished } from 'ai';

// Create the memory instance once at module/server level
const mongodbMemory = createMongoDBMemory({
  uri: process.env.MONGODB_URI!,
  embedder: openai.embedding('text-embedding-3-small'),
});

// Scope to a user and session per request
const agent = new ToolLoopAgent({
  model: openai('gpt-6-astra'),
  tools: mongodbMemory({ userId: 'alice', sessionId: 'sess-001' }),
  stopWhen: isLoopFinished(),
});
```

```ts
import { anthropic } from '@ai-sdk/anthropic';
import { createRedisAgentMemory } from '@redis/vercel-ai-sdk';
import { ToolLoopAgent } from 'ai';

// Create the memory factory once at module/server level
const memory = createRedisAgentMemory({
  serverUrl: process.env.AGENT_MEMORY_URL,
  storeId: process.env.AGENT_MEMORY_STORE_ID,
  apiKey: process.env.AGENT_MEMORY_API_KEY,
  model: anthropic('claude-sonnet-4-5'),
});

// Create a new memory model for each request, scoped to a user and session
const agent = new ToolLoopAgent({
  model: memory.model({
    scope: { userId: 'user-123', sessionId: 'session-456' },
    assistantId: 'assistant',
  }),
});

const result = await agent.generate({
  prompt: 'Remember that my favorite editor is Neovim',
});
```

```ts
__PROVIDER_IMPORT__;
import { createMemoryTools } from '@upstash/agentkit-ai-sdk';
import { ToolLoopAgent } from 'ai';

const agent = new ToolLoopAgent({
  model: __MODEL__,
  tools: createMemoryTools({ userId: 'user-123' }),
});

const result = await agent.generate({
  prompt: 'Remember that my favorite editor is Neovim',
});
```

Membase (`pnpm add @membaseai/vercel-ai-sdk`). Every search result names the Memory it came from, and the model saves only when the user asks:

```ts
__PROVIDER_IMPORT__;
import { membaseTools } from '@membaseai/vercel-ai-sdk';
import { ToolLoopAgent } from 'ai';

const agent = new ToolLoopAgent({
  model: __MODEL__,
  tools: membaseTools({ apiKey: process.env.MEMBASE_API_KEY }),
  instructions: 'You are a helpful assistant with long-term memory.',
});

const result = await agent.generate({
  prompt: 'Remember that my favorite editor is Neovim',
});
```

#### Custom Tool

Building your own memory tool from scratch is the most flexible approach: you control the storage format, the interface, and the retrieval logic, with no provider lock-in and no external dependencies. Two common patterns:

- **Structured actions**: you define explicit operations (`view`, `create`, `update`, `search`) and handle structured input yourself. Safe by design since you control every operation.
- **Bash-backed**: you give the model a sandboxed bash environment to compose shell commands (`cat`, `grep`, `sed`, `echo`) for flexible memory access. More powerful but requires command validation for safety.

## Notes

- Membase: a Membase key is one person's memory. In multi-user apps, call `membaseTools` inside your request handler with the key of the signed-in user, taken from your auth session rather than from the request.
- Redis Agent Memory: the official page installs the package with `pnpm add @redis/vercel-ai-sdk` and describes it as the [`@redis/vercel-ai-sdk`](https://www.npmjs.com/package/@redis/vercel-ai-sdk) package (ai@7.0.173 named it `ai-sdk-redis-agent-memory`). The package wraps a model you have already configured, restores the user's session and recalls relevant long-term memories before each call, and records the conversation afterwards. Recalled memories and restored history are injected as bounded, untrusted context. Set `historyMode: 'application'` if your application already manages conversation history and you only want long-term recall. It requires AI SDK 7 and accepts configured model objects, not model-name strings. Writes are best effort, so use collision-resistant session IDs tied to your authenticated user and serialize requests for the same session. Source: https://ai-sdk.dev/docs/agents/memory (ai@7.1.19, retrieved 2026-12-24)
- Upstash AgentKit: the tools read `UPSTASH_REDIS_REST_URL` and `UPSTASH_REDIS_REST_TOKEN` from the environment by default. `userId` is the only tenant boundary, so take it from your authenticated session. In multi-user apps, call `createMemoryTools` inside your request handler so each request uses the right user. The package requires AI SDK 7. Install with `pnpm add @upstash/agentkit-ai-sdk`. The official page links the Upstash AgentKit provider documentation (`/providers/community-providers/upstash-agentkit`) for chat history, search tools for RAG, rate limiting, and tool caching; that page is not part of this skill. Source: https://ai-sdk.dev/docs/agents/memory (ai@7.1.4, retrieved 2026-12-10). Distinct from upstash (Upstash Redis / QStash product docs).
- Memory providers: the provider controls memory behavior, so you have less visibility into what gets stored and how it is retrieved, and you take on a dependency on an external service.
- The MongoDB integration targets AI SDK v6 (peer dependency `ai: ^6.0.0`) because it relies on v6 APIs such as `ModelMessage`, `ToolLoopAgent`, and `isLoopFinished()`. Session memory supports tool-driven and hook-driven (`prepareCall` + `onEnd`, recommended for production) modes.
- Memory service packages above are third-party / community packages; their APIs are documented only at the level shown on the official page.
- For the full custom memory tool walkthrough, see the official cookbook recipe "Build a Custom Memory Tool" (`/cookbook/guides/custom-memory-tool`).
- Distinct from other skills: provider-defined memory tool details of the raw Anthropic API are covered by anthropic-api-tools-mcp.

## Related

- [ToolLoopAgent](./tool-loop-agent.md)
- [Building Agents](./building-agents.md)

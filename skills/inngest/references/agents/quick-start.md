# Inngest Agents quick start

Define an agent with a model and a tool, run it on the Dev Server, and follow up on the same conversation.

## Signature / Usage

> **Info:** Inngest Agents is an Inngest Labs project: early, moving fast, and shaped by your feedback. [What's Labs?](https://www.inngest.com/docs-markdown/labs)

Build a support agent that looks up orders. Send it a question, see each model call and tool call in the run's trace, then ask a follow-up and see the agent answer with the first question in mind.

### Before you start

You need:

- Node.js 20 or newer.
- An [Anthropic API key](https://console.anthropic.com/).
- The Inngest Dev Server 1.56.0 or newer. `npx inngest-cli@latest` is always new enough.

### 1. Install the packages

```bash
npm install inngest@latest zod @anthropic-ai/sdk
```

The agent APIs are in `inngest/experimental/agents`, from `inngest` 4.28.0. Tool schemas need Zod 4, which is what `npm install zod` installs today.

Set your API key:

```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

### 2. Create the client

`inngest/client.ts`:

```typescript
import { Inngest } from "inngest";
import { createAgents } from "inngest/experimental/agents";

export const inngest = new Inngest({ id: "support" });

export const agents = createAgents(inngest);
```

`createAgents()` returns `agents`, which defines every agent in the app. It adds the inbox middleware itself. An app whose agents use sandboxes also needs `sandboxMiddleware()` from `inngest/experimental` in the client's `middleware`.

### 3. Choose a model

`inngest/models/claude.ts`:

```typescript
import Anthropic from "@anthropic-ai/sdk";
import { anthropic } from "inngest/experimental/agents";

export const claude = anthropic({
  client: new Anthropic(),
  model: "claude-sonnet-5-5",
});
```

`anthropic()` takes your `@anthropic-ai/sdk` client, and `new Anthropic()` reads `ANTHROPIC_API_KEY` from the environment. To use another provider, see [Bring your own model](https://www.inngest.com/docs-markdown/labs/agents/custom-models).

### 4. Add a tool

A tool is a function the model can call. It runs in your app as a durable step.

`inngest/tools/lookupOrder.ts`:

```typescript
import { tool } from "inngest/experimental";
import { z } from "zod";

export const lookupOrder = tool({
  description: "Look up an order by its ID",
  input: z.object({ id: z.string() }),
  run: async ({ id }) => {
    return { id, status: "shipped", eta: "Friday" };
  },
});
```

The model reads `description` and `input` to decide when to call the tool and what to pass. Input that doesn't match the schema is returned to the model as an error, and `run` doesn't run.

### 5. Define the agent

`inngest/agents/support.ts`:

```typescript
import { eventType } from "inngest";
import { z } from "zod";
import { agents } from "../client";
import { claude } from "../models/claude";
import { lookupOrder } from "../tools/lookupOrder";

export const question = eventType("support/question", {
  schema: z.object({ customer: z.string(), text: z.string() }),
});

export const support = agents.agent({
  id: "support",
  triggers: [question],
  thread: (event) => event.data.customer,
  model: claude,
  system: "You answer questions about orders. Keep answers short.",
  tools: { lookupOrder },
});
```

- **Triggers** (line 13): A `support/question` event starts a run. An agent takes the same triggers as any Inngest function. [Agents reference](https://www.inngest.com/docs-markdown/labs/agents/reference#the-definition)

- **Thread** (line 14): Questions from the same customer share one thread, so the model sees the earlier conversation. [Threads](https://www.inngest.com/docs-markdown/labs/agents/threads)

- **Model, prompt, and tools** (lines 15-17): With a model and no handler, the agent sends each message to the model and runs its tool calls until it answers. [Models and the loop](https://www.inngest.com/docs-markdown/labs/agents/models)

### 6. Serve the agent

`inngest/serve.ts`:

```typescript
import { createServer } from "inngest/node";
import { agents, inngest } from "./client";
import "./agents/support";

createServer({
  client: inngest,
  functions: agents.functions(),
}).listen(3000);
```

`agents.functions()` returns every agent you defined, plus the functions that support them. An agent is registered when its file is imported, so import each agent file before you call it. Add your plain Inngest functions to the list beside it. You'll see four functions in the Dev Server. `support` runs the agent, `support-thread` holds its threads, and `support-route` sends each event to its thread. `agents-announce` publishes the cards of every agent in the app. Serve all of them.

Start your app and the Dev Server in two terminals:

```bash
npx tsx inngest/serve.ts
```

```bash
npx inngest-cli@latest dev -u http://localhost:3000/api/inngest
```

### 7. Ask a question

Send a `support/question` event from the Dev Server's **Send event** button, or from code:

`ask.ts`:

```typescript
import { inngest } from "./inngest/client";

await inngest.send({
  name: "support/question",
  data: { customer: "42", text: "Where is order 7?" },
});
```

```bash
npx tsx ask.ts
```

### 8. Inspect the run

Open the Dev Server at [localhost:8288](http://localhost:8288) and select the run. The trace shows each model call and the `lookupOrder` call as its own step. The run's output is the model's answer.

Now send a follow-up for the same customer, such as `"When will it arrive?"`. The new run is on the same thread, so the model knows which order you mean. If you send the follow-up while the first run is still working, it joins that run's inbox instead of starting a second run.

Stop and restart your app between the two questions. The thread's history is held by Inngest, not by your app, so nothing is lost.

### Project layout

Agents, models, tools, and sandboxes are plain exports. An agent imports what it uses, and code that starts an agent imports the agent. Tools, models, and sandboxes don't depend on the client, so several agents can share one.

```text
inngest/
  client.ts
  serve.ts
  events.ts
  models/
    claude.ts
  agents/
    support.ts
  tools/
    lookupOrder.ts
  sandboxes/
  functions/
skills/
  refunds/
    SKILL.md
```

- **Events** can live in one file. Agents trigger on them, and the code that sends events imports the same types.
- **Plain functions**, such as a nightly job, go in `functions/`. They can call `agent.start()`, which works only inside an Inngest function.
- **Skills** are folders with a `SKILL.md`. `skills.folder("./skills")` resolves against the directory your app starts in, so deploy the folder with your app. See [Skills](https://www.inngest.com/docs-markdown/labs/agents/skills).

### Next steps

- [Overview](./overview.md) introduces every concept and walks through three complete agents.
- [Tools](https://www.inngest.com/docs-markdown/labs/agents/tools) shows how to let the agent act, for example by replying to the customer.
- [Models and the loop](https://www.inngest.com/docs-markdown/labs/agents/models) shows how to write a handler that takes over the loop.
- [Agents reference](https://www.inngest.com/docs-markdown/labs/agents/reference#the-definition) lists every field of an agent's definition.

## Notes

- Inngest Agents is an Inngest Labs project: the APIs are experimental and can change between releases.
- Requires `inngest` 4.28.0 or newer (`inngest/experimental/agents`), the Dev Server 1.56.0 or newer, and Zod 4 for tool schemas.
- The npm package `inngest-cli` requires Node 22 or later from 1.58.1 (https://github.com/inngest/inngest/releases/tag/v1.58.1), although this page says Node.js 20 or newer.
- Source: https://www.inngest.com/docs-markdown/labs/agents/quick-start (retrieved 2026-12-24)

## Related

- [Inngest Agents overview](./overview.md)

# Inngest Agents overview

Learn how an agent is put together, then see three complete agents: a support assistant, a pull request reviewer, and a lead that hands work to specialists.

## Signature / Usage

> **Info:** Inngest Agents is an Inngest Labs project: early, moving fast, and shaped by your feedback. Install it with `npm install inngest@latest` (4.28.0 or newer). The API can change between releases. [What's Labs?](https://www.inngest.com/docs-markdown/labs)

An Inngest agent is a durable function that calls a model in a loop. You give it a model, a system prompt, and tools. Inngest starts it from your events, keeps each conversation on its own thread, and delivers new messages to it while it works. Every model call and tool call is a [durable step](https://www.inngest.com/docs-markdown/durable-execution/primitives/step-run), so a crash, a retry, or a deploy never repeats work that already finished.

### What Inngest handles

- **Crashes and deploys don't lose work.** A retry repeats only the step that failed.
- **No timeouts on long tasks.** A run ends when it has nothing left to do, and the thread starts the next one when a message or result arrives, so a conversation can last days.
- **No races between messages.** A thread runs one run at a time. A message that arrives mid-task goes into the working run's inbox instead of starting a second loop.
- **No queues or retry code to write.** Triggers, retries, concurrency, and throttling come from Inngest functions.

### Concepts

You define an agent once. Inngest runs it on many threads, one for each conversation, and each thread has its own inbox, history, and sandbox.

#### What you define

- **Agent.** An Inngest function you define with `agents.agent()`. It starts from the triggers a function takes: events, a cron schedule, or `invoke()`. It either runs the model loop for you or runs a handler you write. Inngest serves up to three functions for each agent: the run, `<id>-thread`, which holds its threads, and `<id>-route`, which sends each trigger's event to its thread. See the [Agents reference](https://www.inngest.com/docs-markdown/labs/agents/reference#the-definition).
- **Model and loop.** The loop sends the thread's history to the model, runs the tools the model asks for, and repeats until the model answers. Each model call and each tool call is its own step. See [Models and the loop](https://www.inngest.com/docs-markdown/labs/agents/models).
- **Tools.** Functions the model can call. A tool runs in your app as a durable step, with your code and your credentials. See [Tools](https://www.inngest.com/docs-markdown/labs/agents/tools).
- **Skills.** Instructions in `SKILL.md` files that the model opens when a task needs them, such as your team's review checklist. See [Skills](https://www.inngest.com/docs-markdown/labs/agents/skills).

#### What each conversation gets

- **Thread.** The conversation an event belongs to, such as a customer, a support ticket, or a pull request. You name it with a function of your event, such as `(event) => event.data.ticket`. A thread keeps the model's history between runs. See [Threads](https://www.inngest.com/docs-markdown/labs/agents/threads).
- **Inbox.** The queue of messages on a thread. Messages that arrive while a run works wait in its inbox and reach the model on its next call, so a correction lands mid-task instead of starting a second run. See [Inboxes](https://www.inngest.com/docs-markdown/labs/agents/inboxes).
- **Run.** One execution of the agent on a thread. A run handles the messages in its inbox and ends. The next message on the thread starts a new run that picks up the same history. `agent.start()` starts a run from code, and works only inside an Inngest function.
- **Sandbox.** An isolated machine for the thread, where the model can run commands, read and edit files, and work in a checked-out repository. It pauses when it hasn't been used for a few minutes, and keeps its files. See [Sandboxes](https://www.inngest.com/docs-markdown/labs/agents/sandboxes).

#### How agents work together

- **Agent teams.** A run can start other agents and message them while they work. Their results arrive as messages, and the thread starts a later run to handle them. See [Agent teams](https://www.inngest.com/docs-markdown/labs/agents/agent-teams).
- **Agent discovery.** Each agent publishes a card that says what it does. Set `discovery: true` on an agent and its model can find the right agent at run time. See [Agent discovery](https://www.inngest.com/docs-markdown/labs/agents/agent-teams#find-agents-with-discovery).

### How a run works

1. **An event arrives.** The agent's `thread` function reads a key from it, such as a ticket ID, and the event joins that thread.
2. **A run picks it up.** If a run is already working on the thread, the event goes into that run's inbox. Otherwise Inngest starts a new run.
3. **The loop works.** The loop calls the model with the thread's history and runs the tools the model asks for. Each call is a step in the run's trace.
4. **Messages land mid-task.** Before each model call, the loop adds any messages that arrived in the inbox.
5. **The run ends.** When the model answers and the inbox is empty, the run saves the history to the thread and ends. The next message on the thread starts a new run with that history.

### Set up the client

Every example on this page uses the client and model file from the [quick start](./quick-start.md#2-create-the-client): `agents` from `createAgents(inngest)`, and `claude` from `inngest/models/claude.ts`. Each agent imports its model from one file, so you change it in one place.

### Example: a support assistant

This agent answers support tickets. It needs no handler: a model, a system prompt, and two tools make a complete agent.

`inngest/events.ts`:

```typescript
import { eventType } from "inngest";
import { z } from "zod";

export const ticketOpened = eventType("ticket/opened", {
  schema: z.object({ ticket: z.string(), text: z.string() }),
});

export const ticketReplied = eventType("ticket/replied", {
  schema: z.object({ ticket: z.string(), text: z.string() }),
});
```

`inngest/agents/support.ts`:

Adapted (not in the official docs): `tools` is a function that binds each tool to the thread's ticket, so the model can't choose the ticket.

```typescript
import { agents } from "../client";
import { ticketOpened, ticketReplied } from "../events";
import { claude } from "../models/claude";
import { lookupOrder } from "../tools/lookupOrder";
import { sendReply } from "../tools/sendReply";

export const support = agents.agent({
  id: "support",
  triggers: [ticketOpened, ticketReplied],
  thread: (event) => event.data.ticket,
  model: claude,
  system: "You answer customer questions about orders. Send each answer with sendReply.",
  tools: ({ thread }) => {
    return { lookupOrder: lookupOrder(thread.key), sendReply: sendReply(thread.key) };
  },
});
```

- **Triggers** (line 9): A new ticket or a customer's reply starts a run, or joins the run already working on that ticket. [Agents reference](https://www.inngest.com/docs-markdown/labs/agents/reference#the-definition)

- **Thread** (line 10): Both events carry the ticket ID, so a follow-up days later lands on the same thread and the model sees the whole conversation. [Threads](https://www.inngest.com/docs-markdown/labs/agents/threads)

- **Model and system prompt** (lines 11-12): With a model and no handler, the agent runs the loop for you: it calls the model, runs the tools it asks for, and repeats until the model answers. [Models and the loop](https://www.inngest.com/docs-markdown/labs/agents/models)

- **Tools** (lines 13-15): Each tool call runs in your app as its own step. If `sendReply` fails, only that call retries, and the customer never gets the same reply twice. [Tools](https://www.inngest.com/docs-markdown/labs/agents/tools)

A tool is a description, an input schema, and a function:

`inngest/tools/lookupOrder.ts`:

Adapted (not in the official docs): returns an order only when it belongs to the ticket's customer.

```typescript
import { tool } from "inngest/experimental";
import { agent } from "inngest/experimental/agents";
import { z } from "zod";
import { helpdesk } from "../lib/helpdesk";
import { orders } from "../lib/orders";

export const lookupOrder = (ticket: string) =>
  tool({
    description: "Look up an order by its ID",
    input: z.object({ id: z.string() }),
    run: async ({ id }) => {
      const customer = await helpdesk.customer(ticket);
      const order = await orders.get(id);

      if (order?.customerId !== customer.id) {
        return agent.toolError(`Order ${id} wasn't found for this customer.`);
      }

      return order;
    },
  });
```

`inngest/tools/sendReply.ts`:

Adapted (not in the official docs): the ticket is bound by the agent, not passed by the model.

```typescript
import { tool } from "inngest/experimental";
import { z } from "zod";
import { helpdesk } from "../lib/helpdesk";

export const sendReply = (ticket: string) =>
  tool({
    description: "Send a reply to the customer on their ticket",
    input: z.object({ body: z.string() }),
    run: async ({ body }) => {
      return await helpdesk.reply(ticket, body);
    },
  });
```

`orders` and `helpdesk` are your own API clients. The [Support assistant recipe](https://www.inngest.com/docs-markdown/labs/agents/recipes/support-assistant) has the complete project.

#### Give a tool several steps

A `tool()` runs as one step. When a tool does several things that can fail separately, such as loading an order, issuing a refund, and emailing a receipt, define it with `tool.group()` and put each part in its own `step.run()`.

`inngest/tools/refundOrder.ts`:

Adapted (not in the official docs): refunds only an order that belongs to the ticket's customer, and takes the ticket from the agent instead of the model.

```typescript
import { step } from "inngest";
import { tool } from "inngest/experimental";
import { agent } from "inngest/experimental/agents";
import { z } from "zod";
import { helpdesk } from "../lib/helpdesk";
import { orders } from "../lib/orders";
import { payments } from "../lib/payments";

export const refundOrder = (ticket: string) =>
  tool.group({
    description: "Refund a delivered order in full and email the customer a receipt",
    input: z.object({ id: z.string() }),
    run: async ({ id }, { idempotencyKey }) => {
      const customer = await step.run("load-customer", async () => {
        return await helpdesk.customer(ticket);
      });

      const order = await step.run("load-order", async () => {
        return await orders.get(id);
      });

      if (order?.customerId !== customer.id) {
        return agent.toolError(`Order ${id} wasn't found for this customer.`);
      }

      if (order.status !== "delivered") {
        return agent.toolError(`Order ${id} hasn't been delivered yet, so it can't be refunded.`);
      }

      const refund = await step.run("issue-refund", async () => {
        return await payments.refund(order.paymentId, order.total, idempotencyKey);
      });

      await step.run("email-receipt", async () => {
        return await helpdesk.reply(ticket, `We refunded ${order.total} for order ${id}.`);
      });

      return { refundId: refund.id, amount: order.total };
    },
  });
```

- **tool.group()** (line 10): The tool has no step of its own. Each `step.run()` inside it is a step in the agent's run. [Tools](https://www.inngest.com/docs-markdown/labs/agents/tools#run-several-steps-in-one-tool)

- **idempotencyKey** (line 13): Stays the same across retries of this tool call. Pass it to APIs that deduplicate writes, so a retry never refunds twice.

- **Stop early** (lines 22-28): Returns an error the model can read and explain to the customer. The steps after it don't run.

- **One step per action** (lines 30-36): If `email-receipt` fails, only the email is retried. The refund already issued is saved and isn't repeated.

- **The result** (line 38): The model sees this value once every step has finished, and never sees the retries.

Add `refundOrder: refundOrder(thread.key)` to the object the agent's `tools` function returns. When a customer asks for a refund, the run looks like this:

The run's steps:

Adapted (not in the official docs): adds the `load-customer` step of the ownership check.

```text
model call        the model asks for refundOrder
load-customer     refundOrder
load-order        refundOrder
issue-refund      refundOrder
email-receipt     refundOrder
model call        the model reads the result
sendReply         the model replies to the customer
```

- **A step inside the tool fails.** Inngest retries that step alone. The model call before the tool, and the tool's finished steps, aren't repeated.
- **Your app restarts in the middle of the tool.** The run continues from the first unfinished step, so `load-order` returns its saved order and the refund isn't issued again.
- **The model calls the tool twice in one run.** Each call runs its own steps. Inngest numbers repeated step IDs, and each call gets its own `idempotencyKey`.

#### Add your own steps

To run your own code before and after the model, write a handler. Here, the handler loads the customer, runs the loop, sends the reply itself, and tells the account manager about enterprise tickets. Each of those is a step, in the same run as the loop's model calls and tool calls.

`inngest/agents/support.ts`:

Adapted (not in the official docs): `lookupOrder` is bound to the thread's ticket.

```typescript
import { agents } from "../client";
import { ticketOpened, ticketReplied } from "../events";
import { helpdesk } from "../lib/helpdesk";
import { claude } from "../models/claude";
import { lookupOrder } from "../tools/lookupOrder";

export const support = agents.agent(
  {
    id: "support",
    triggers: [ticketOpened, ticketReplied],
    thread: (event) => event.data.ticket,
    model: claude,
    system: "You answer customer questions about orders.",
    tools: ({ thread }) => {
      return { lookupOrder: lookupOrder(thread.key) };
    },
  },
  async ({ inbox, loop, step, thread }) => {
    const customer = await step.run("load-customer", async () => {
      return await helpdesk.customer(thread.key);
    });

    for await (const batch of inbox.batches()) {
      const result = await loop(batch);

      await step.run("send-reply", async () => {
        return await helpdesk.reply(thread.key, result.text);
      });

      if (customer.plan === "enterprise") {
        await step.run("notify-account-manager", async () => {
          return await helpdesk.notify(customer.accountManager, thread.key);
        });
      }
    }
  },
);
```

- **A step before the loop** (lines 19-21): Runs once per run. Its result is saved, so a retry later in the run doesn't call the helpdesk again. [step.run](https://www.inngest.com/docs-markdown/durable-execution/primitives/step-run)

- **The loop** (line 24): Each model call and each `lookupOrder` call is its own step. The model no longer needs a `sendReply` tool, because your code sends the answer. [Models and the loop](https://www.inngest.com/docs-markdown/labs/agents/models#write-a-handler)

- **A step after the loop** (lines 26-28): Sends the model's answer. If it fails, only this step retries.

- **Branch on your own data** (lines 30-34): Ordinary `if` statements decide which steps run.

A ticket that needs one order lookup produces this run:

The run's steps:

```text
load-customer             your step
model call                the loop: the model asks for lookupOrder
lookupOrder               the loop: a tool call
model call                the loop: the model answers
send-reply                your step
notify-account-manager    your step, for enterprise customers
```

What happens when something goes wrong, or something new arrives:

- **A step fails.** Inngest retries that step alone. If `send-reply` fails, the retry sends the saved answer. The model isn't called again, and `lookupOrder` doesn't run again.
- **Your app restarts or deploys mid-run.** The run continues from the first unfinished step. Finished steps return their saved results.
- **The customer writes again while the loop works.** If the model hasn't answered yet, the loop adds the message to its next model call, so the answer covers both messages. Otherwise the message waits for the next batch.
- **The customer writes again during `send-reply`.** The message waits in the inbox. When `send-reply` finishes, the `for await` loop takes it as the next batch, and the model, `send-reply`, and `notify-account-manager` run again for it. Inngest numbers repeated step IDs, so reusing `"send-reply"` in a loop is fine.
- **The inbox is empty.** The `for await` loop ends, and so does the run. The next message on the ticket starts a new run, which runs `load-customer` again.

Each step counts toward the run's [step limit](https://www.inngest.com/docs-markdown/durable-execution/limits#platform-limits). Because a run ends when its inbox is empty, a long conversation is spread across many runs.

### Example: a pull request reviewer

This agent reviews each pull request in a sandbox that has the pull request checked out. It runs the tests, follows your team's review checklist, and posts its review. Because it has a handler, you control what happens with each answer.

`inngest/agents/reviewer.ts`:

```typescript
import { skills } from "inngest/experimental/agents";
import { agents } from "../client";
import { prComment, prOpened } from "../events";
import { gh } from "../lib/github";
import { claude } from "../models/claude";
import { checkout } from "../sandboxes/checkout";

export const reviewer = agents.agent(
  {
    id: "pr-reviewer",
    triggers: [prOpened, prComment],
    thread: (event) => String(event.data.pr),
    model: claude,
    system: "You review pull requests on acme/web. Run the tests before you review.",
    sandboxes: { checkout },
    skills: [skills.folder("./skills")],
  },
  async ({ inbox, loop, step, thread }) => {
    for await (const batch of inbox.batches()) {
      const result = await loop(batch);

      await step.run("post-review", async () => {
        return await gh.comment(Number(thread.key), result.text);
      });
    }
  },
);
```

- **One thread per pull request** (lines 11-12): A comment on the pull request lands on the same thread as the review, so "can you look at the tests again?" reaches a model that has the context. [Threads](https://www.inngest.com/docs-markdown/labs/agents/threads)

- **Sandbox** (line 15): The model gets `checkout_run`, `checkout_read`, and `checkout_search` to work on the thread's own machine. The machine pauses a few minutes after the run ends and resumes, files intact, on the next comment. [Sandboxes](https://www.inngest.com/docs-markdown/labs/agents/sandboxes)

- **Skills** (line 16): The model sees each skill's name and description, and opens the full instructions when it needs them. [Skills](https://www.inngest.com/docs-markdown/labs/agents/skills)

- **Inbox** (line 19): Takes the messages waiting on the thread in batches. The loop ends when the inbox is empty, and so does the run. [Inboxes](https://www.inngest.com/docs-markdown/labs/agents/inboxes)

- **loop()** (line 20): Runs the model and its tool calls until it answers, and returns the answer in `result.text`. [Models and the loop](https://www.inngest.com/docs-markdown/labs/agents/models#write-a-handler)

- **Post the review** (lines 22-24): Your own code, in a step, so the review is posted once even if the run retries. [step.run](https://www.inngest.com/docs-markdown/durable-execution/primitives/step-run)

The sandbox checks out the pull request's head with a read-only token and gives the model three of the built-in tools:

`inngest/sandboxes/checkout.ts`:

```typescript
import { secret } from "inngest/experimental";
import { sandbox } from "inngest/experimental/agents";

const { run, read, search } = sandbox.tools;

export const checkout = sandbox({
  id: "checkout",
  repo: ({ thread }) => {
    return {
      url: "https://github.com/acme/web",
      ref: `refs/pull/${thread.key}/head`,
      auth: secret("GITHUB_READ_TOKEN"),
      push: false,
    };
  },
  tools: { run, read, search },
});
```

An app with sandboxes adds `sandboxMiddleware()` to its client:

`inngest/client.ts`:

```typescript
import { Inngest } from "inngest";
import { sandboxMiddleware } from "inngest/experimental";
import { createAgents } from "inngest/experimental/agents";

export const inngest = new Inngest({
  id: "acme",
  middleware: [sandboxMiddleware()],
});

export const agents = createAgents(inngest);
```

The skill is a folder with a `SKILL.md` file:

`skills/review-checklist/SKILL.md`:

```markdown
---
name: review-checklist
description: How we review a pull request. Use before you review any pull request.
---

1. Run the test suite and read any failures first.
2. Check that every changed function has a test.
3. Say what is good about the change as well as what is wrong.
```

The [PR reviewer recipe](https://www.inngest.com/docs-markdown/labs/agents/recipes/pr-reviewer) has the complete project, including the events and the GitHub client.

### Example: a lead and its specialists

Agents can hand work to other agents. Here, a lead agent receives a pull request, finds the specialists that fit it, starts them, and combines their findings into one review. The lead has no code that names the specialists: its model finds them at run time from their cards.

`inngest/agents/specialists.ts`:

```typescript
import { invoke } from "inngest";
import { z } from "zod";
import { agents } from "../client";
import { claude } from "../models/claude";
import { readDiff } from "../tools/readDiff";

const prInput = z.object({ pr: z.number() });

export const securityReviewer = agents.agent({
  id: "security-reviewer",
  triggers: [invoke(prInput)],
  model: claude,
  system: "You review a pull request for security problems. List each one with its file and line.",
  tools: { readDiff },
  card: {
    description: "Reviews a pull request for security problems",
  },
});

export const docsReviewer = agents.agent({
  id: "docs-reviewer",
  triggers: [invoke(prInput)],
  model: claude,
  system: "You check that a pull request updates the docs for every change users will notice.",
  tools: { readDiff },
  card: {
    description: "Checks that a pull request updates the docs it should",
  },
});
```

- **invoke()** (line 11): Types the input that other agents and your code start this agent with. [Agent teams](https://www.inngest.com/docs-markdown/labs/agents/agent-teams)

- **Card** (lines 15-17): What a model reads when it decides which agent to start. Describe the problems the agent handles, in the words a caller would use. [Agent discovery](https://www.inngest.com/docs-markdown/labs/agents/agent-teams#give-an-agent-a-card)

`inngest/agents/lead.ts`:

```typescript
import { agents } from "../client";
import { prReady } from "../events";
import { claude } from "../models/claude";
import { comment } from "../tools/comment";

export const lead = agents.agent({
  id: "review-lead",
  triggers: [prReady],
  thread: (event) => String(event.data.pr),
  model: claude,
  system:
    "Find the reviewers that fit this pull request and start each one. " +
    "When they finish, combine their findings into one review and post it with comment.",
  discovery: true,
  tools: { comment },
});
```

- **Find and start agents** (lines 11-14): `discovery: true` gives the lead `list_agents`, `start_agent`, `message_agent`, and `stop_agent`. Without it the lead can't start anyone. Each specialist's result arrives on the lead's thread as an `agent/finished` message. [Agent discovery](https://www.inngest.com/docs-markdown/labs/agents/agent-teams#find-agents-with-discovery)

When the lead has started agents and ends its turn, its run ends too. The thread keeps track of the open agents and starts a new run when their results arrive, so the lead combines them there. To start an agent from your own code instead, call `securityReviewer.start({ pr: 42 })` inside an Inngest function, and wait for `.result()`. The [Lead and specialists recipe](https://www.inngest.com/docs-markdown/labs/agents/recipes/agent-teams) has the complete project.

### When to use Inngest Agents

| You want to | Use |
| --- | --- |
| Run a model with tools on conversations that last for days, take new messages mid-task, or need a machine per conversation | Inngest Agents |
| Write your own loop around a provider SDK, with full control over every step | A [durable agent](https://www.inngest.com/docs-markdown/durable-execution/durable-agents) built with `step.run()` |
| Call a model once inside a workflow | A plain [Inngest function](https://www.inngest.com/docs-markdown/durable-execution/primitives/step-run) with the call in a step |

Agents are Inngest functions, so an agent and your plain functions can live in the same app. A scheduled function can message an agent's thread, and an agent's tool can send an event that starts a workflow.

### Next steps

- [Quick start](./quick-start.md) runs your first agent on the Dev Server.
- [Threads](https://www.inngest.com/docs-markdown/labs/agents/threads) explains how events become conversations.
- [Recipes](https://www.inngest.com/docs-markdown/labs/agents/recipes) are complete projects to copy.
- [Agents reference](https://www.inngest.com/docs-markdown/labs/agents/reference) lists every option.

## Notes

- Inngest Agents is an Inngest Labs project: the APIs are experimental and can change between releases.
- Adapted: the support assistant's tools take the ticket from `thread.key` instead of the model and check that an order belongs to that ticket's customer (`order.customerId` and `customer.id` stand for your own fields). The `refundOrder` run listing adds the matching `load-customer` step.
- Requires `inngest` 4.28.0 or newer (`inngest/experimental/agents`), the Dev Server 1.56.0 or newer, and Zod 4 for tool schemas.
- inngest@4.28.1: old agent history is trimmed when thread state exceeds 2 MiB. The thread keeps pending messages, the latest context and existing summaries; evicted messages cannot be retrieved. Source: https://github.com/inngest/inngest-js/releases/tag/inngest%404.28.1
- inngest@4.28.1: when `message_agent` continues a completed thread, the specialist's result is returned to the parent agent; messages handled in one run produce one reply per parent. Source: https://github.com/inngest/inngest-js/releases/tag/inngest%404.28.1
- inngest@4.28.0 also added experimental `createObject` and `createFSM` to `inngest/experimental`; the official docs have no page for them. Source: https://github.com/inngest/inngest-js/releases/tag/inngest%404.28.0
- Source: https://www.inngest.com/docs-markdown/labs/agents/overview (retrieved 2026-12-24)

## Related

- [Inngest Agents quick start](./quick-start.md)
- [step.subscribe](../steps/step-subscribe.md)

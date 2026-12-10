# step.subscribe

Receive a stream of events inside a running function, and read them when you're ready.

## Signature / Usage

Inbox middleware is required (`inngest/experimental`); this setup snippet is from the inngest@4.27.0 release notes (https://github.com/inngest/inngest-js/releases/tag/inngest%404.27.0), not from the docs pages below.

```ts
import { Inngest } from "inngest";
import { inboxMiddleware } from "inngest/experimental";

const inngest = new Inngest({
  id: "my-app",
  middleware: [inboxMiddleware()],
});
```

### Guide

[`step.waitForEvent()`](https://www.inngest.com/docs-markdown/durable-execution/primitives/step-waitforevent) waits for one event. `step.subscribe()` opens an inbox that keeps every matching event, in order, while the run works.

It's useful when:

- A run follows something that changes many times, like a pull request's reviews and checks.
- Events can arrive while the run is busy, and none may be missed.
- You want to handle everything that piled up in one go.

> **Callout:** step.subscribe() is experimental in the TypeScript SDK, and the API may change. Run it on the latest Dev Server: on an older one, the run fails at once with an error that says to upgrade. Python and Go don't support it.

#### Watch a pull request

Adapted (not in the official docs): the client is created with `middleware: [inboxMiddleware()]`, which `step.subscribe` needs in inngest@4.27.0 (see Notes).

This function merges a pull request once it is approved and its checks pass.

```typescript
import { eventType, Inngest } from "inngest";
import { inboxMiddleware } from "inngest/experimental";
import { z } from "zod";
import { mergePr } from "./github";

const inngest = new Inngest({
  id: "github-bot",
  middleware: [inboxMiddleware()],
});

const prOpened = eventType("github/pr.opened", {
  schema: z.object({ pr: z.number() }),
});

const prReviewed = eventType("github/pr.reviewed", {
  schema: z.object({ pr: z.number(), approved: z.boolean() }),
});

const prChecked = eventType("github/pr.checked", {
  schema: z.object({ pr: z.number(), passed: z.boolean() }),
});

export const autoMerge = inngest.createFunction(
  { id: "auto-merge", triggers: [prOpened] },
  async ({ event, step }) => {
    await using inbox = step.subscribe("pr-activity", [
      { event: prReviewed, if: "async.data.pr == event.data.pr" },
      { event: prChecked, if: "async.data.pr == event.data.pr" },
    ]);

    let approved = false;
    let passed = false;

    for await (const message of inbox) {
      if (message.is(prReviewed)) {
        approved = message.data.approved;
      }

      if (message.is(prChecked)) {
        passed = message.data.passed;
      }

      if (approved && passed) {
        break;
      }
    }

    await step.run("merge", () => mergePr(event.data.pr));
  },
);
```

- **Open an inbox** (line 26): Events that match from here on are kept. `await using` (TypeScript 5.2 or later) closes the inbox when the function returns. [Close an inbox](#close-an-inbox)

- **Sources** (lines 27-28): An event type plus an optional `if`. In `if`, `async` is the arriving event and `event` is the one that started this run. [Writing expressions](https://www.inngest.com/docs-markdown/durable-execution/guides-and-advanced/writing-expressions)

- **Read in order** (line 34): Takes one message at a time. When nothing is unread, the run sleeps until a message arrives. [Read in batches](#read-in-batches)

- **`is()`** (lines 35, 39): A message is the event as it was sent. With several sources, `message.is()` checks which one it is and types its `data`. [Narrow an event](https://www.inngest.com/docs-markdown/durable-execution/guides-and-advanced/events-and-triggers/event-payloads-and-schemas#narrow-an-event-with-is)

#### Read in batches

Take everything that piled up at once. This digest tells a pull request's owner about new comments at most once an hour.

```typescript
import { notifyOwner } from "./github";

const prCommented = eventType("github/pr.commented", {
  schema: z.object({ pr: z.number(), body: z.string() }),
});

export const commentDigest = inngest.createFunction(
  { id: "comment-digest", triggers: [prOpened] },
  async ({ event, step }) => {
    await using inbox = step.subscribe("comments", {
      event: prCommented,
      if: "async.data.pr == event.data.pr",
    });

    const batches = inbox.batches({ max: 50, timeout: "1d" });

    for await (const batch of batches) {
      await step.run("notify-owner", () => {
        return notifyOwner(event.data.pr, batch);
      });

      await step.sleep("wait-an-hour", "1h");
    }
  },
);
```

- **`batches()`** (line 15): Each batch waits for at least one message, then takes every unread one, up to `max`. The loop ends after a quiet `timeout`, or when the inbox closes. [Reference](https://www.inngest.com/docs-markdown/reference/typescript/v4/functions/step-subscribe#batches-options)

- **Nothing is missed** (line 22): Comments that arrive during the sleep are kept for the next batch.

`nextBatch()` reads one batch, and `drain()` takes every unread message without waiting.

#### More inboxes

Open another inbox inside `autoMerge` for a separate stream:

```typescript
await using comments = step.subscribe("comments", {
  event: prCommented,
  if: "async.data.pr == event.data.pr",
});

const comment = await comments.next({ timeout: "1h" });

if (comment) {
  console.log(comment.data.body);
}
```

- **One inbox per stream** (line 1): Order holds within an inbox, not across inboxes.

- **Typed messages** (line 9): Messages are typed from the inbox's event types, so after `if (comment)`, `comment.data.body` is a `string`. A source given as a name stays `unknown` until you narrow it with `message.is()`.

#### Close an inbox

`close()` stops the inbox's sources, ends any waiting read, and returns the messages it hadn't read.

```typescript
const inbox = step.subscribe("reviews", prReviewed);

const first = await inbox.next({ timeout: "1h" });
const unread = await inbox.close();
```

After `close()`, reads return `undefined` and `drain()` returns `[]`.

#### API

```ts
const inbox = step.subscribe(id, sources);
```

- **`id`**: a stable step ID.
- **`sources`**: one source or an array. A source is an event type, an event name, or `{ event, if }`.
- **Returns** an `Inbox`.

See the [`step.subscribe()` reference](https://www.inngest.com/docs-markdown/reference/typescript/v4/functions/step-subscribe) for every method.

#### Read in the background

With the default [`optimizeParallelism: true`](https://www.inngest.com/docs-markdown/durable-execution/primitives/group-parallel#optimize-parallel-step-performance), a read that keeps waiting beside your steps keeps the run waiting, like `step.waitForEvent()`. Put the foreground work in `group.parallel({ mode: "race" }, ...)`, not the loop, and call `close()` right after the group, before any later step outside it.

```typescript
export const collectComments = inngest.createFunction(
  { id: "collect-comments", triggers: [prOpened] },
  async ({ event, step, group }) => {
    const comments = step.subscribe("comments", {
      event: prCommented,
      if: "async.data.pr == event.data.pr",
    });

    const bodies: string[] = [];

    const reading = (async () => {
      for await (const comment of comments) {
        bodies.push(comment.data.body);
      }
    })();

    await group.parallel({ mode: "race" }, async () => {
      await step.run("merge", () => mergePr(event.data.pr));
      await step.sleep("late-comments", "1h");
    });

    await comments.close();
    await reading;

    await step.run("notify-owner", () => {
      return notifyOwner(event.data.pr, bodies);
    });
  },
);
```

- **Race group** (lines 17-20): Comments that arrive meanwhile reach the loop. [Parallel steps](https://www.inngest.com/docs-markdown/durable-execution/primitives/group-parallel#continue-after-the-first-step-settles)

- **Close right after** (lines 22-23): Closing ends the loop's waiting read, so `reading` settles.

#### Things to know

- **Open before you act.** An inbox receives only events that arrive after it opens, so open it before the step that causes them.
- **Race inside `group.parallel()`.** By default, a plain `Promise.race()` of a read and a step waits for both. Create the read once (`const reply = inbox.next()`) and race it inside [`group.parallel()`](https://www.inngest.com/docs-markdown/durable-execution/primitives/group-parallel#continue-after-the-first-step-settles). A read that loses keeps waiting: race the same `reply` again, or call `close()` before the next step outside the group.
- **One wait, one inbox.** To wait on two streams at once, put their sources in one inbox, like reviews and checks in `autoMerge`.

#### How it works

- Each message is saved as its own step when it arrives, read or not. An event that matches two inboxes is saved in each.
- Opening, `close()` and each batch read cost one step each. A `next()` that receives a message adds none. A `next()` loop over 10 messages is 11 steps, or 12 with `close()`.
- Messages count toward the run's [step and state limits](https://www.inngest.com/docs-markdown/durable-execution/limits#platform-limits). A run that goes over a limit fails with the usual limit error, even while it sleeps.

### Reference

Use `step.subscribe()` to open an inbox inside a run: every matching event that arrives becomes a message, kept in order. For a walkthrough, see [step.subscribe](https://www.inngest.com/docs-markdown/durable-execution/primitives/step-subscribe).

> **Callout:** step.subscribe() is experimental, and the API may change.

#### `step.subscribe(id, sources): Inbox`

- `id` (string): The ID of the step. Opening the inbox is one step.

- `sources` (InboxSources): One source or an array of them. A source is an event name, an eventType(), or an object with `event` (the event to receive) and `if` (an expression the event must match). The arriving event is async and the event that started the run is event, as in step.waitForEvent(). See writing expressions.

```ts
// One source
await using inbox = step.subscribe("reviews", prReviewed);

// Several, filtered to this run's pull request
await using activity = step.subscribe("pr-activity", [
  { event: prReviewed, if: "async.data.pr == event.data.pr" },
  { event: prChecked, if: "async.data.pr == event.data.pr" },
]);
```

`step.subscribe()` returns at once. The inbox receives only events that arrive after it opens, though an event up to 5 seconds older can still match. `await using` (TypeScript 5.2 or later) closes it at the end of the block.

#### `Inbox`

Each inbox has its own sources. For a separate stream, open another inbox with `step.subscribe()`.

A message is the event as it was sent, with `name`, `data`, `id`, `ts` and `v`. It's typed from the inbox's event types. A source given as a name has no schema, so its `data` is `unknown`.

With several sources, narrow a message with `message.is(type)`, which takes one event type or an array. [`eventType.is(message)`](https://www.inngest.com/docs-markdown/reference/typescript/v4/functions/triggers#narrowing-with-is) works too.

Import the types with `import type { Inbox, InboxMessage } from "inngest/experimental"` (the official page says `"inngest"`; see Notes). `InboxMessage<typeof inbox>` is the type of an inbox's messages, for code that handles them outside the loop:

```ts
const kindOf = (message: InboxMessage<typeof activity>) => {
  return message.is(prReviewed) ? "review" : "check";
};
```

##### `next(options?)`

Returns the next unread message, waiting for one if none is unread.

- `timeout` (number | string | Date): How long to wait: milliseconds, a duration such as "30m", or a Date. Returns null if no message arrives in time.

Returns `undefined` once the inbox is closed, even for a read that was already waiting. Two reads return messages in order. A read that loses a race keeps its place for the next message.

##### `nextBatch(options?)`

Returns an array of every unread message, waiting for at least one. Each batch read is one step.

- `max` (number): Takes at most this many messages, oldest first. The rest stays unread.

- `timeout` (number | string | Date): Returns null if no message arrives in time.

Returns `undefined` once the inbox is closed.

##### `drain(options?)`

Returns every unread message without waiting, or `[]`. Takes `max`, like `nextBatch()`. Each `drain()` is one step.

##### `batches(options?)`

Reads batch after batch with `for await`, using `nextBatch()`. Takes `max` and `timeout`. The loop ends when the inbox closes or a wait times out.

```ts
for await (const batch of inbox.batches({ max: 20 })) {
  await step.run("handle-batch", () => handleBatch(batch));
}
```

##### `[Symbol.asyncIterator]()`

Reads one message at a time with `for await`, using `next()`. The loop ends when the inbox closes.

```ts
for await (const message of inbox) {
  await step.run("handle", () => handle(message));
}
```

##### `close()`

Stops the inbox's sources and returns an array of the messages it hadn't read. `close()` is one step.

After `close()`, `next()` and `nextBatch()` return `undefined`, loops end, and `drain()` returns `[]`. The executor takes the cut-off when it handles the close, so a message saved before then is returned if you hadn't read it, and a message that arrives after is dropped.

##### `closed`

`true` once the inbox is closed.

## Notes

- Experimental in the TypeScript SDK (4.27.0+); Python and Go do not support it. On an executor that does not support inboxes (an older Dev Server or Cloud), `step.subscribe` fails at once with an error naming what to upgrade.
- Source inconsistency: the official pages show `step.subscribe(...)` without any setup. In inngest@4.27.0 it exists only when the client has `middleware: [inboxMiddleware()]` (`inboxMiddleware` is exported from `inngest/experimental`; the 4.27.0 release notes and `components/inbox/middleware.d.ts` of the npm package confirm this).
- Source inconsistency: the reference page says to `import type { Inbox, InboxMessage } from "inngest"`. In inngest@4.27.0 the root `index.d.ts` does not export them; `experimental.d.ts` exports `Inbox`, `InboxMessage`, `InboxMessageOf`, `InboxSources`, `ReadOptions`, `BatchOptions`, so use `import type { Inbox, InboxMessage } from "inngest/experimental"`.
- `event.is(types)` and `eventType().is(value)`, used above to narrow messages, are described in [Multiple Triggers and Wildcards](../events/multiple-triggers.md) and [TypeScript Event Types](../events/typescript-event-types.md).
- Source: https://www.inngest.com/docs-markdown/durable-execution/primitives/step-subscribe and https://www.inngest.com/docs-markdown/reference/typescript/v4/functions/step-subscribe (retrieved 2026-12-10)

## Related

- [step.waitForEvent](./step-wait-for-event.md)
- [step.waitForSignal](./step-wait-for-signal.md)
- [Parallel Steps](./parallel-steps.md)
- [Writing Expressions](../events/writing-expressions.md)

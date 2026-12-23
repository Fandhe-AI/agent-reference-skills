# Multiple Triggers and Wildcards

A single function can listen on up to 10 triggers (events and/or cron schedules), and event names support wildcard matching after `/` and `.` separators.

## Signature / Usage

```ts
// Multiple event + cron triggers
inngest.createFunction(
  {
    id: "resync-user-data",
    triggers: [
      { event: "user.created" },
      { event: "user.updated" },
      { cron: "0 5 * * *" }, // every morning at 5 AM
    ],
  },
  async ({ event, step }) => {
    // event.name (or event.is()) to distinguish which trigger fired
  },
);

// Narrow a multi-trigger event with is() (TypeScript SDK 4.27.0+)
inngest.createFunction(
  { id: "sync-ledger", triggers: [orderPaid, orderRefunded] },
  async ({ event }) => {
    if (event.is(orderPaid)) {
      return { credit: event.data.total };
    }

    if (event.is(orderRefunded)) {
      return { refund: event.data.reason };
    }
  },
);

// Wildcard triggers
inngest.createFunction(
  { id: "handle-app-events", triggers: { event: "app/*" } }, // matches app/user.created, app/blog.post.published, etc.
  async ({ event }) => { /* ... */ },
);
```

## Options / Props

| Wildcard Pattern | Matches |
|------------------|---------|
| `app/*` | `app/user.created`, `app/invoice.paid`, ... |
| `app/user.*` | `app/user.created`, `app/user.updated`, ... |
| `app/blog.post.*` | `app/blog.post.published`, `app/blog.post.deleted`, ... |

## Notes

- Maximum 10 triggers per function.
- Wildcards (`*`) are only valid **after** `/` or `.` — not after arbitrary characters and not in the middle of a segment.
- When a function has multiple event triggers, use `event.is()` to narrow the type. It takes one event type or an array. Checking `event.name` works too. Source: https://www.inngest.com/docs-markdown/reference/typescript/v4/functions/triggers (retrieved 2026-12-24)
- Only one execution fires per overlapping cron schedule per second — no duplicate cron runs.
- In the TypeScript SDK 4.27.0+, `event.is(eventTypeOrArray)` narrows `event` and types `event.data` for the matched trigger (see example above); `is()` takes exact event types, not wildcard ones, and does not validate `data`. Source: https://www.inngest.com/docs-markdown/durable-execution/guides-and-advanced/events-and-triggers/event-payloads-and-schemas (retrieved 2026-12-10)
- Wildcard triggers require explicit TypeScript `eventType()` definitions for proper type narrowing.

## Related

- [Event Naming Conventions](./event-naming-conventions.md)
- [Fan-out](./fan-out.md)
- [TypeScript Event Types](./typescript-event-types.md)

# Fan-out and fan-in

Trigger multiple independent functions in parallel by having them all listen on the same event name. No additional configuration required — each function with a matching trigger runs automatically.

## Signature / Usage

```ts
// 1. Send one event
await inngest.send({
  name: "app/user.created",
  data: { userId: "abc123", email: "user@example.com" },
});

// 2. Multiple functions independently consume the same event
export const sendWelcomeEmail = inngest.createFunction(
  { id: "send-welcome-email", triggers: { event: "app/user.created" } },
  async ({ event }) => { /* send email */ },
);

export const createCrmContact = inngest.createFunction(
  { id: "create-crm-contact", triggers: { event: "app/user.created" } },
  async ({ event }) => { /* create CRM entry */ },
);

export const grantTrialAccess = inngest.createFunction(
  { id: "grant-trial-access", triggers: { event: "app/user.created" } },
  async ({ event }) => { /* provision trial */ },
);
```

### Collect the results with fan-in

Fan-in gives one run the results of work that ran in parallel, so later steps in that run can use all of them. Event-based fan-out can't return results, because the code that sends an event can't read the output of the functions the event starts. When you need the results back, run the work as [parallel steps](https://www.inngest.com/docs-markdown/durable-execution/primitives/group-parallel?ref=docs-fan-out) inside one function, or call other functions with [`step.invoke()`](https://www.inngest.com/docs-markdown/durable-execution/primitives/step-invoke?ref=docs-fan-out).

To fan in within one function, start independent `step.run()` calls and wait for them together: `Promise.all()` in TypeScript, `ctx.group.parallel()` in Python, and `group.Parallel()` in Go. Each step stores its own result and retries independently, and the function continues once every result is ready. In Python, use `ctx.group.parallel()` rather than `asyncio.gather()`, which doesn't support Inngest's step execution model.

In this example, a function triggered by `app/user.signed_up` creates a workspace and looks up the user's company at the same time, then uses both results in an onboarding email. Assume your app defines `inngest`, `createWorkspace`, `lookupCompany`, and `sendOnboardingEmail`.

```typescript
export const onboarding = inngest.createFunction(
  { id: "personalize-onboarding", triggers: { event: "app/user.signed_up" } },
  async ({ event, step }) => {
    const [workspace, company] = await Promise.all([
      step.run("create-workspace", () =>
        createWorkspace(event.data.userId)
      ),
      step.run("lookup-company", () =>
        lookupCompany(event.data.email)
      ),
    ]);

    await step.run("send-onboarding-email", () =>
      sendOnboardingEmail(event.data.email, workspace, company)
    );
  }
);
```

Parallel steps work on every host, but how parallel they are depends on where your code runs. On serverless platforms, each step runs in its own execution, with no shared state. On one long-running server, such as an Express process, the parallel steps share that server's single Node.js thread.

To fan in across functions, call them with [`step.invoke()`](https://www.inngest.com/docs-markdown/durable-execution/primitives/step-invoke?ref=docs-fan-out), which starts another Inngest function and waits for its result. The called function runs separately with its own steps and retries. That separation helps when part of the work needs different function settings, or when one function would otherwise go over the [1,000-step limit](https://www.inngest.com/docs-markdown/durable-execution/limits?ref=docs-fan-out).

### Choose the right shape

- **One event, several functions:** Use this pattern when the work has separate owners, retry needs, or destinations. Functions can live in different apps and use different language SDKs.
- **One function, parallel steps:** Keep related results in one run when later steps need them.
- **One run, collected results:** Fan in when one run needs every result before it continues, from parallel steps or from functions called with [`step.invoke()`](https://www.inngest.com/docs-markdown/durable-execution/primitives/step-invoke?ref=docs-fan-out).
- **One function, many items:** Process items in a loop when one run should track the sequence. See [Working with loops](https://www.inngest.com/docs-markdown/durable-execution/guides-and-advanced/patterns/working-with-loops?ref=docs-fan-out).

To fan out from inside an Inngest function, send new events with [`step.sendEvent()`](https://www.inngest.com/docs-markdown/durable-execution/primitives/step-sendevent?ref=docs-fan-out). Use [`step.invoke()`](https://www.inngest.com/docs-markdown/durable-execution/primitives/step-invoke?ref=docs-fan-out) when the caller needs a child function's result. For high-volume fan-out, check [Limits](https://www.inngest.com/docs-markdown/durable-execution/limits?ref=docs-fan-out) and [Flow control](https://www.inngest.com/docs-markdown/durable-execution/flow-control?ref=docs-fan-out) before choosing event and concurrency settings.

## Notes

- Functions run **in parallel** with no coordination overhead.
- A failure in one function does not affect the others.
- Each function has its own retry logic and can be replayed independently.
- Functions across different codebases and programming languages can consume the same event.
- For broadcasting many events from within a function, use `step.sendEvent()` with an array — up to 5,000 events per call.
- Consider setting concurrency limits on receiving functions when fanning out to a large number of events.
- Source: https://www.inngest.com/docs-markdown/durable-execution/guides-and-advanced/patterns/fan-out (fan-in and shape sections retrieved 2026-12-24; TypeScript example only)

## Related

- [Sending Events](./sending-events.md)
- [step.sendEvent](./step-send-event.md)
- [Sending Events from Functions](./sending-events-from-functions.md)
- [Multiple Triggers and Wildcards](./multiple-triggers.md)

---
source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/clients/tasks.md
---

# Tasks (extension)

The [MCP Tasks extension](https://github.com/modelcontextprotocol/ext-tasks) (`io.modelcontextprotocol/tasks`) lets a server answer a tool call with a **task handle** instead of blocking: you poll `tasks/get`, answer `tasks/update`, and stop with `tasks/cancel`. `@modelcontextprotocol/client/ext/tasks` is the client side of that wire, as a [client extension](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/advanced/extensions.md). The server side is [Tasks (extension)](../ts-servers/tasks.md).

## Signature / Usage

### Install the extension

One extension instance serves one client; pass it at construction.

```ts
import { Client } from '@modelcontextprotocol/client';
import { TasksClientExtension } from '@modelcontextprotocol/client/ext/tasks';

const tasks = new TasksClientExtension();
const client = new Client({ name: 'report-client', version: '1.0.0' }, { versionNegotiation: { mode: 'auto' }, capabilities: { elicitation: { form: {} } }, extensions: [tasks] });
await client.connect(transport);
```

The client declares `io.modelcontextprotocol/tasks` in the capabilities envelope of every request — the server refuses task handles to clients that do not — and accepts `resultType: "task"` on `tools/call`, which the plain `client.callTool` cannot describe. Declare the capabilities for the input you can answer, such as `elicitation` above: a task may only ask for what the request that created it declared.

### Call a tool that may become a task

`tasks.callTool` returns a discriminated outcome: a task handle to follow, or the ordinary result for tools that answered synchronously. Use it for every tool call on this client: the server may answer any call with a task, and `client.callTool` then throws without the task id while the work keeps running.

Around the request it does what `client.callTool` does: it mirrors `x-mcp-header` arguments into `Mcp-Param-*` headers and takes the same `toolDefinition` option. It checks `structuredContent` against the tool's `outputSchema` too: on a synchronous result straight away, and on a task's final result when `tasks.get` or `tasks.waitFor` on the same extension sees it completed. A mismatch throws. A task picked up by its id alone, such as after a restart, is not checked, because the client no longer knows which tool started it.

```ts
const outcome = await tasks.callTool({ name: 'send_report', arguments: { to: 'ops' } });
if (outcome.kind === 'result') {
    console.log(outcome.result.content);
} else {
    console.log(outcome.task.taskId, outcome.task.status, outcome.task.pollIntervalMs);
}
```

### Poll to the end

`waitFor` polls `tasks/get` at the server's suggested `pollIntervalMs` until the task is terminal. Every snapshot passes through `onUpdate`, which is where an `input_required` task gets answered. The client's request handlers, such as `elicitation/create`, are not called for a task. A server may still list a request just after you answered it; a key is used once per task, so skip keys you have answered before asking the user again.

```ts
if (outcome.kind !== 'task') throw new Error('expected a task');

const done = await tasks.waitFor(outcome.task.taskId, {
    signal: controller.signal,
    onUpdate: async task => {
        if (task.status === 'input_required') {
            const answers = await askUser(task.inputRequests);
            await tasks.update(task.taskId, answers);
        }
    }
});

switch (done.status) {
    case 'completed':
        console.log(done.result);
        break;
    case 'failed':
        console.error(done.error);
        break;
    case 'cancelled':
        break;
}
```

Aborting the signal stops polling and nothing else. Cancelling the task is a separate, cooperative call: `await tasks.cancel(taskId)` resolves on acknowledgement, and the task may still settle `completed` or `failed`.

### The raw methods

The raw methods are listed under [Options / Props](#options--props).

Each takes the usual `RequestOptions` (`signal`, `timeout`) as a last argument.

## Options / Props

| Method                                 | Wire           | Returns                                                               |
| -------------------------------------- | -------------- | --------------------------------------------------------------------- |
| `tasks.get(taskId)`                    | `tasks/get`    | The `DetailedTask` snapshot: result, error, or input requests inlined |
| `tasks.update(taskId, inputResponses)` | `tasks/update` | Resolves on acknowledgement; partial answers are accepted             |
| `tasks.cancel(taskId)`                 | `tasks/cancel` | Resolves on acknowledgement                                           |

## Notes

- **Warning (Experimental)**: The `@modelcontextprotocol/client/ext/tasks` subpath (and `@modelcontextprotocol/core/ext/tasks`) is experimental: it may change in a minor release while the extensions SEPs settle.
- Omitted: the Recap section.
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/clients/tasks.md (pinned to v2.6.0, retrieved 2026-12-23)

## Related

- [Tasks (extension) (server)](../ts-servers/tasks.md)
- [Call tools, read resources, get prompts](./calling.md)

# Reusable sandbox functions

Wrap a runner in a typed function, and call it like a step from any Inngest function.

## Signature / Usage

A [runner](https://www.inngest.com/docs-markdown/sandboxes/features/run-code) such as `step.sandbox.python()` is a durable step, and `step` is available as a global. So you can wrap a runner in an ordinary function with typed arguments and a typed result, export it, and call it from any function. There's no new API to learn.

### Define the function

```typescript
import { step } from "inngest";
import { z } from "zod";

const Stats = z.object({ mean: z.number(), stdev: z.number() });

export const stats = async (id: string, values: number[]) => {
  return step.sandbox.python(id, `import statistics
return {"mean": statistics.mean(values), "stdev": statistics.stdev(values)}`, {
    input: { values },
    schema: { output: Stats },
  });
};
```

- **Arguments** (line 6): The function's signature types what callers pass. Take an `id`, so each call is a separately named step.

- **The runner** (lines 7-9): Each `input` key becomes a variable in the code, and a top-level `return` sends the result back. [Return a value](https://www.inngest.com/docs-markdown/sandboxes/features/run-code#return-a-value)

- **Output schema** (line 10): Types the result, and fails the step if the returned value doesn't match. [Runner options](https://www.inngest.com/docs-markdown/sandboxes/features/run-code#options)

Set `runtime`, `from`, `tools`, and the other [runner options](https://www.inngest.com/docs-markdown/sandboxes/features/run-code#options) on the runner call inside the function.

### Call it

```typescript
import { stats } from "../sandbox/stats";

const { mean } = await stats("stats", [1, 2, 3, 4]);
```

Each call is a durable step. A non-zero exit code fails the step, as described in [Exit codes and errors](https://www.inngest.com/docs-markdown/sandboxes/features/exit-codes).

## Notes

- Sandboxes are experimental (imported from `inngest/experimental`; TypeScript SDK 4.25.0+); the API can change.
- Uses `step` as a global import (`import { step } from "inngest"`), as in the official example.
- Source: https://www.inngest.com/docs-markdown/sandboxes/features/sandbox-functions (retrieved 2026-12-10)

## Related

- [Run code](./run-code.md)
- [Tools](./tools.md)
- [Exit codes and errors](./exit-codes.md)

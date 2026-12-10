# Exit codes and errors

A failed command stops your function and shows red in the trace. Allow the exit codes you expect.

## Signature / Usage

By default, a command that exits with a code other than `0` fails its step. Some exit codes are answers rather than errors, such as `grep` exiting `1` when nothing matches. Allow those codes, and the command returns normally.

- **Failures stop the run.** A failed `npm ci` fails its step. See [How it works](#how-it-works).
- **Allow the codes you expect.** Treat `grep` exiting `1` as an answer. See [Allow exit codes](#allow-exit-codes).
- **Read why it failed.** Get the command, the exit code, and the end of its output. See [Read the failure](#read-the-failure).
- **The same rule in Inngest CI.** `$` throws, and `$({ exitCodes: "any" })` returns. See [Inngest CI](https://www.inngest.com/docs-markdown/labs/ci/commands).

Adapted (not in the official docs): the `find` command uses the `$` tag so `needle` is passed as an argument instead of being interpreted by the shell, with `--` to stop grep option injection.

```typescript
import { getCommandError } from "inngest/experimental";

await using sb = await step.sandbox.create("review");

await sb.sh("install", "npm ci");

const hit = await sb.$({ exitCodes: [0, 1] })`grep -q -- ${needle} /work/log`;

const probe = await sb.sh("probe", "./flaky-tool", { exitCodes: "any" });

try {
  await sb.sh("lint", "npx eslint .");
} catch (err) {
  const failure = getCommandError(err);
  await step.run("report", () => postComment(failure?.stderrTail));
  throw err;
}
```

- **Throws by default** (line 5): Only exit `0` succeeds. [How it works](#how-it-works)

- **Allow specific codes** (lines 7-9): For `grep`, `1` means no match. `hit.ok` is `false` when it exits `1`. [Allow exit codes](#allow-exit-codes)

- **Inspect it yourself** (line 11): Never throws because of an exit code. [Allow exit codes](#allow-exit-codes)

- **Read what failed** (line 16): The command, its exit code, and the end of its output. [Read the failure](#read-the-failure)

### Allow exit codes

```typescript
const result = await sb.sh("diff", "diff -q a.txt b.txt", { exitCodes: [0, 1] });

const hit = await sb.$({ exitCodes: [0, 1] })`grep ${needle} log`;
```

`exitCodes` works with `sh`, `python`, `typescript`, `run`, `commands.run`, and [`$`](https://www.inngest.com/docs-markdown/sandboxes/features/run-code#the-template).

### Read the failure

```typescript
const fn = inngest.createFunction(
  {
    id: "ci-lint",
    triggers: { event: "repo/pushed" },
    onFailure: async ({ error, step }) => {
      const failure = getCommandError(error);
      // { command, exitCode, stdoutTail, stderrTail, truncated } | undefined
      await step.run("comment", () => postComment(failure?.stderrTail));
    },
  },
  async ({ step }) => {
    await step.sandbox.sh("lint", "npx eslint .");
  },
);
```

For timeouts and capacity errors, `getSandboxError(err)` returns `code`, `retryable`, and `ambiguous`.

### How it works

- A non-zero exit code fails the step without retrying it, so a command such as `npm publish` never runs twice.
- The command's row and its group turn red in the trace, and replays throw the same error.
- A timeout has the code `sandbox_exec_timed_out`. A command whose outcome is unknown has the code `operation_ambiguous`.

## Notes

- Sandboxes are experimental (imported from `inngest/experimental`; TypeScript SDK 4.25.0+); the API can change.
- `getCommandError` and `getSandboxError` are exported from `inngest/experimental`.
- Adapted from the official docs: the first example's `sb.sh("find", `grep -q ${needle} /work/log`, ...)` interpolated `needle` into a raw shell string; it now uses the `$` tag (auto-quoted arguments) with `--`.
- Source: https://www.inngest.com/docs-markdown/sandboxes/features/exit-codes (retrieved 2026-12-10)

## Related

- [Commands](./commands.md)
- [Run code](./run-code.md)
- [Managed lifecycle](./managed-lifecycle.md)
- [Troubleshooting](./troubleshooting.md)

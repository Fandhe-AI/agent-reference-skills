---
source: https://docs.grok.com/build/agents-window/agent-sdk/evals
---

# Evals

An eval sends a fixed input to the real agent and checks which tools ran and what the answer looks
like. To improve an agent and lock each win with an eval, follow [Hillclimbing](./hillclimbing.md).

Evals run real tools unless a case [stubs them](#pin-what-a-tool-returns), so
[guard any writes](#keep-side-effects-out-of-eval-sessions) first.

## Signature / Usage

### Protect a tool decision

The case below passes only if the agent calls the inspection tool and doesn't approve.

```typescript
// evals/readiness.eval.ts
import { defineEval, includes } from "@grok/agent-sdk/evals";

export default defineEval({
  tags: ["smoke"],
  async test(t) {
    await t.send("Is https://github.com/acme/checkout/pull/42 ready to approve?");

    t.succeeded();
    t.calledTool("inspect_pr");
    t.notCalledTool("approve_pr");
    t.check(t.reply, includes(/ready|blocked|approve/i));
  },
});
```

Evals live in `evals/` beside `bot/`. Set how many cases run at once:

```typescript
// evals/evals.config.ts
import { defineEvalConfig } from "@grok/agent-sdk/evals";

export default defineEvalConfig({
  maxConcurrency: 20,
});
```

```bash
agent-sdk eval --dir . --list
agent-sdk eval --dir . --tag smoke
```

## Options / Props

### Check answer shape or quality

When the output has a contract, check its shape:

```typescript
import { matches } from "@grok/agent-sdk/evals";
import { z } from "zod";

const verdict = JSON.parse(t.reply ?? "{}");
t.check(verdict, matches(z.object({ ready: z.boolean(), blockers: z.array(z.string()) })));
```

When correctness depends on meaning, use a judge. [Judges](./reference-evals.md) covers
models and grader options.

```typescript
t.judge.factuality("The lint step failed on src/sidebar.ts.").atLeast(0.8);
```

### Test a conversation

Several `t.send` calls in one case share a session. An assertion on a returned turn checks only that
turn, and an assertion on `t` checks the whole conversation.

```typescript
const first = await t.send("Inspect PR 42.");
first.calledTool("inspect_pr");

const followUp = await t.send("Now summarize only the blockers.");
followUp.usedNoTools();
t.check(followUp.message, includes(/blocker/i));
t.succeeded();
```

### Pin realistic inputs

Seed the files the agent reads instead of depending on your checkout:

```typescript
await t.send("Review pr/diff.patch and report blockers.", {
  workspaceFiles: {
    "pr/diff.patch": [
      "diff --git a/app/routes/search.ts b/app/routes/search.ts",
      "+res.send(`<h1>Results for ${req.query.q}</h1>`);",
    ].join("\n"),
  },
});
```

Save a GitHub pull request's webhook payloads as fixtures:

```bash
agent-sdk github replay https://github.com/acme/checkout/pull/42 \
  --events '*' --dry-run --fixtures-dir fixtures/github
```

[Datasets and fixtures](./reference-evals.md) covers loaders for larger sets.

### Pin what a tool returns

A tool that reads a live system answers differently once that system changes, and the eval's input
changes with it. Pass `stubs` on the first `t.send` to fix the answer for the case:

```typescript
await t.send("Is https://github.com/acme/checkout/pull/42 ready to approve?", {
  stubs: {
    inspect_pr: { output: { ready: false, blockers: ["lint failed on src/sidebar.ts"] } },
  },
});

t.calledTool("inspect_pr");
t.notCalledTool("approve_pr");
t.check(t.reply, includes(/lint/i));
```

The agent still chooses to call `inspect_pr`, but the tool's code doesn't run and the model reads
`output` as the result. Tools the case doesn't name run for real.

To test a failure path, stub an error. The call fails with that message:

```typescript
await t.send("Is https://github.com/acme/checkout/pull/42 ready to approve?", {
  stubs: { inspect_pr: { error: "GitHub returned 502" } },
});

t.notCalledTool("approve_pr");
```

[Send turns in a case](./reference-evals.md) lists the tools a stub can name.

### Run and debug a regression suite

Run one case while you iterate, then the smoke set before review:

```bash
agent-sdk eval --dir . readiness
agent-sdk eval --dir . --tag smoke
```

Each run writes a folder under `evals/` in the project state directory, or under `--artifacts <dir>`
if you pass it. Open `evals/<case-id>.json` in that folder to see a failed case's input, assertions,
tool calls, and final text. Model turns need a
[Grok Build credential](https://docs.grok.com/build/agents-window/agent-sdk/reference/cli#environment-variables).

### Run evals in CI

```bash
# CURSOR_API_KEY comes from the CI secret store.
mkdir -p reports
agent-sdk eval --dir . --json --no-stream \
  --junit reports/evals.xml \
  --artifacts reports/evals \
  > reports/evals.json
```

Run `--tag smoke` on pull requests and the full suite on a schedule. The
[CLI reference](https://docs.grok.com/build/agents-window/agent-sdk/reference/cli#run-evals) covers every flag.

### Keep side effects out of eval sessions

A [stub](#pin-what-a-tool-returns) stops a write only in the case that names the tool. To stop it in
every eval, check the session's purpose where the tool writes. Eval sessions carry
`purpose: "eval"`, so the tool can return the decision without the external action:

```typescript
async execute({ findings }, ctx) {
  if (ctx.session.purpose === "eval") {
    return { posted: false, reason: "eval", count: findings.length };
  }

  return await postFindings(findings);
}
```

The tool call stays in the trajectory, so the eval can still assert that the agent chose to post.

## Notes

- These evals belong to Agent SDK (`agent-sdk eval`); they are distinct from the Grok Build Evals product page and from OpenAI or Anthropic eval tooling.
- Adapted from the official docs: the source CI command redirects to `reports/evals.json` without creating `reports/`; the example adds `mkdir -p reports` before it.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/evals (retrieved 2026-12-23)

## Related

- [Evals reference](./reference-evals.md)
- [Hillclimbing](./hillclimbing.md)
- [CLI](./reference-cli.md)

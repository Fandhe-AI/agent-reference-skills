---
source: https://docs.grok.com/build/agents-window/agent-sdk/evals
---

# Agent SDK evals

Lock an agent's tool decisions into regression checks with `defineEval` and run them locally or in CI.

## Signature / Usage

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

Keep side effects out of eval sessions:

```typescript
async execute({ findings }, ctx) {
  if (ctx.session.purpose === "eval") {
    return { posted: false, reason: "eval", count: findings.length };
  }

  return await postFindings(findings);
}
```

Run in CI:

Adapted (not in the official docs): `mkdir -p reports` creates the output directory first; without it, in a fresh checkout the shell redirect to `reports/evals.json` fails and `agent-sdk eval` never runs.

```bash
# CURSOR_API_KEY comes from the CI secret store.
mkdir -p reports
agent-sdk eval --dir . --json --no-stream \
  --junit reports/evals.xml \
  --artifacts reports/evals \
  > reports/evals.json
```

## Notes

- Evals live in `evals/` beside `bot/` and run real tools, so guard writes first.
- Several `t.send` calls in one case share a session; an assertion on a returned turn checks only that turn.
- Run `--tag smoke` on pull requests and the full suite on a schedule; model turns need a Grok Build credential.
- These evals are for the Grok Build Agent SDK and differ from the OpenAI Evals API and Anthropic evaluation tooling.
- Adapted from the official docs: the source CI command redirects to `reports/evals.json` without creating `reports/`; the example adds `mkdir -p reports` before it.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/evals (retrieved 2026-12-07)

## Related

- [agent-sdk quickstart reference](../references/agent-sdk/quickstart.md)
- [agent-sdk evals reference](../references/agent-sdk/evals.md)
- [agent-sdk reference-evals](../references/agent-sdk/reference-evals.md)

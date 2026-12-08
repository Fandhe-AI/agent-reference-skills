---
source: https://docs.grok.com/build/agents-window/agent-sdk/reference/instructions
---

# Instructions

Instructions are the always-on prompt for every turn. A root agent requires them, and a subagent may inline `instructions` in `agent.ts` instead.

## Signature / Usage

```typescript
// bot/instructions.ts
import { defineInstructions } from "@grok/agent-sdk";

export default defineInstructions({
  markdown: "You are the on-call assistant for the payments team.",
});
```

### Contents

Keep instructions to a few lines that cover identity, when to use each tool, and the output shape. A short version of the quickstart reviewer:

```text
# PR reviewer

You review GitHub pull requests. Be specific and brief.

1. Call `inspect_pr` first. Never judge a change you haven't fetched.
2. Match your review to the complexity it reports.
3. Never approve a draft.

End with one sentence: the verdict and why.
```

## Options / Props

### Authoring forms

| Form | Use it when |
| - | - |
| `bot/instructions.md` | Most agents |
| `bot/instructions.ts` | Generated prompts. Default-export `defineInstructions({ markdown })` or a string |
| `bot/instructions/` | A long prompt split across files, joined in filename order |

## Notes

- The `markdown` string is fixed when the file loads. See [Deployment](./deployment.md) for reading secrets inside a handler.
- Delivery: a local turn sends the instructions, with a short identity section, as the system prompt, and a turn in the cloud includes the same text in the first user message. Nothing is written to the workspace as `AGENTS.md`, but a parent directory's `AGENTS.md` can still reach a local session. See Local cwd in [Agent config](./reference-agent-config.md).
- Name the tools and the decision rule, such as "use X before answering about Y". State the output contract, including length and format, so your [evals](./evals.md) can gate it. Move occasional multi-step workflows into [skills](./reference-skills.md), which load on demand.
- The full reviewer instructions are on the official quickstart page (https://docs.grok.com/build/agents-window/agent-sdk/quickstart); [Quickstart](./quickstart.md) does not reproduce them.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/reference/instructions (retrieved 2026-12-07)

## Related

- [Agent config](./reference-agent-config.md)
- [Skills](./reference-skills.md)
- [Quickstart](./quickstart.md)

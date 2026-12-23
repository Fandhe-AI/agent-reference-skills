---
source: https://ai-sdk.dev/docs/ai-sdk-harnesses/skills
---

# Harness Skills

Skills are reusable instruction bundles (project conventions, workflow guidance, domain procedures) discoverable by the underlying harness runtime. Configure them for a `HarnessAgent` or replace them between turns with `prepareCall`.

## Signature / Usage

```ts
import { HarnessAgent } from '@ai-sdk/harness/agent';
import { claudeCode } from '@ai-sdk/harness-claude-code';
import {
  createVercelNetworkSandboxSession,
  resumeVercelNetworkSandboxSession,
} from '@ai-sdk/sandbox-vercel';
import { createWorld } from '@workflow/world-local';

const agent = new HarnessAgent({
  id: 'refactor-assistant',
  harness: claudeCode,
  world: createWorld(),
  getSandboxSession: async ({ sandboxId }) => {
    try {
      return await resumeVercelNetworkSandboxSession({ sandboxId });
    } catch {
      return createVercelNetworkSandboxSession({ sandboxId });
    }
  },
  skills: [
    {
      name: 'careful-refactors',
      description: 'Make small, low-risk code changes.',
      content:
        'Prefer minimal diffs. Preserve public APIs. Before editing, read references/checklist.md and follow it.',
      files: [
        {
          path: 'references/checklist.md',
          content:
            '# Refactor checklist\n\n- Identify the smallest useful change.\n- Preserve public APIs.\n- Run the narrowest relevant test.',
        },
      ],
    },
  ],
});
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| name | string | Stable identifier for the skill. |
| description | string | Short model-facing summary. |
| content | string | Full instruction content. |
| files | Array<{ path: string; content: string }> | Optional additional text files. Skill-relative POSIX paths (e.g. `reference.md`, `references/codes.md`, `templates/config.json`); reference them from `content`. |

## Notes

- Stability: harness packages are experimental.
- Use skills for reusable instructions available on demand rather than always loaded like `instructions`; use `instructions` for broad agent behavior and current-session priorities.
- Skills can change between turns with `callOptionsSchema` and `prepareCall`; see [HarnessAgent](./harness-agent.md).
- Source: https://ai-sdk.dev/docs/ai-sdk-harnesses/skills (ai@7.1.19, retrieved 2026-12-24)
- Distance: these are AI SDK `HarnessAgent` skill objects passed in code (the format follows agentskills.io). They are not the Skills API (see anthropic-api-tools-mcp) nor Claude Code Agent Skills `SKILL.md` files (see anthropic-claude-code-extend).

## Related

- [HarnessAgent](./harness-agent.md)
- [Harness tools](./harness-tools.md)
- [Harness adapters](./harness-adapters.md)

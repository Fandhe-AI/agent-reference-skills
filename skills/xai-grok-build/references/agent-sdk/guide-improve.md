---
source: https://docs.grok.com/build/agents-window/agent-sdk/guides/improve
---

# Self-improvement

The `improve` extension lets an agent turn "change how you work" into a change to its own source. The agent writes a brief, a Grok Build cloud agent edits a checkout and opens a pull request, and the agent reports the pull request.

## Signature / Usage

Mount Cloud agents with the agent's own repository in `cloud.repos`, then mount `improve` with its source directory.

```typescript
// bot/extensions/cloud.ts
import cursorCloudAgents from "@grok/agent-sdk/extensions/cursor-cloud-agents";

export default cursorCloudAgents({
  cloud: {
    repos: [{ url: "https://github.com/acme/agents", startingRef: "main" }],
    autoCreatePR: true,
  },
});
```

```typescript
// bot/extensions/improve.ts
import improve from "@grok/agent-sdk/extensions/improve";

export default improve({
  repo: "https://github.com/acme/agents",
  path: "agents/concierge",
  ref: "main",
});
```

Ask for one change. Say what to change, how to tell it worked, and what must not change:

> Improve yourself. Stop opening incident replies with a summary. Start with
> the decision, keep the existing evidence bullets, and preserve every current
> eval.

## Options / Props

| Option | Description |
| - | - |
| `repo` | The source repository URL. |
| `path` | The agent's directory in that repository. |
| `ref` | The branch new pull requests target, `main` by default. |
| `notes` | Adds guidance to every brief, such as a required test command. |
| `deploy` | Tells the skill who deploys a merged change and when. |

## Notes

- `improve` adds the `improve__yourself` skill and no tools.
- The agent launches one cloud agent and reports its URL. When the pull request opens, the agent tells you what changed and which checks passed.
- The agent can open a pull request, but it can't merge or deploy. Someone on your team reviews and merges it, and the change goes live on your next deploy. Afterward, repeat the original request to confirm the change.
- Validation checks only the shape of `repo` and `path`, so make sure they match the deployed agent and `cloud.repos`.
- The `improve__yourself` skill is an Agent SDK extension skill, distinct from Claude Code Agent Skills (SKILL.md) and Codex or OpenCode skills.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/guides/improve (retrieved 2026-12-07)

## Related

- [Cloud Agents](./guide-cloud-agents.md)
- Extensions reference (https://docs.grok.com/build/agents-window/agent-sdk/reference/extensions; added to this skill in a later split PR)

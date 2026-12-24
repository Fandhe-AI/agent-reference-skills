---
source: https://dev.meta.ai/docs/muse-code/agents#define-agents-for-a-run
---

# Custom agents with --agents

Define a lower-cost `subagent` in one JSON object and pass it with `--agents` to an interactive, headless or resumed session.

## Signature / Usage

`agents.json`:

```json
{
  "subagent": {
    "description": "Executes one well-defined coding part of a larger plan, such as implementing a module, adding tests or fixing a bug.",
    "prompt": "You receive one part of a larger plan from the lead. Complete that part as the task describes, creating or changing the files it needs. Run the checks the task names. Reply with what you changed and whether the checks pass.",
    "model": "muse-ember-1.1",
    "effort": "medium"
  }
}
```

Interactive session:

```bash
muse --model muse-wonder-1.0 --reasoning-effort high --agents "$(cat agents.json)"
```

Headless run:

```bash
muse exec --model muse-wonder-1.0 --reasoning-effort high --agents "$(cat agents.json)" \
  "Plan the work in PLAN.md, hand each well-defined part to a subagent, and check every result."
```

Resumed session:

```bash
muse resume --last --agents "$(cat agents.json)"
```

## Notes

- `description` and `prompt` are required; `model`, `effort`, `tools` and `disallowedTools` are optional. An unrecognized key makes the definition invalid and the lead cannot spawn it.
- Muse Code does not save the definitions: pass `--agents` on every start, every `muse exec` and every resume. The flag may appear only once per command.
- Agent names use lowercase letters with single hyphens. If the `model` is not in `/models`, the agent runs on the lead's model by default instead of failing.
- An agent can narrow the lead's toolset but not expand it. These are Muse Code agent definitions, separate from Claude Code subagents (anthropic-claude-code-extend), Codex subagents (openai-codex) and OpenCode agents (opencode-usage).
- Source: https://dev.meta.ai/docs/muse-code/agents (retrieved 2026-12-24)

## Related

- [Agent definitions](../references/extending/agent-definitions.md)
- [Replace the default subagent](./replace-default-subagent.md)

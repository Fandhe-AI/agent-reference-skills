---
source: https://dev.meta.ai/docs/muse-code/agents
---

# Custom agents: agent definitions and --agents

An agent definition names a type of subagent and sets its instructions, model, reasoning effort and tools. The lead reads each definition's name and description, and chooses one when it spawns a subagent.

## Signature / Usage

Write definitions as one JSON object. Each key is an agent name, and each value is that agent's definition. This `agents.json` defines a `subagent` on Muse Ember for a lead that plans the work on Muse Wonder:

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

Pass the file's contents with `--agents` every time you start Muse Code.

Interactive session (definitions last until you quit):

```bash
muse --model muse-wonder-1.0 --reasoning-effort high --agents "$(cat agents.json)"
```

Headless run (each `muse exec` is a separate run and needs the flag, including a run that continues a session with `--session-id`):

```bash
muse exec --model muse-wonder-1.0 --reasoning-effort high --agents "$(cat agents.json)" \
  "Plan the work in PLAN.md, hand each well-defined part to a subagent, and check every result."
```

Resumed session (pass the flag again):

```bash
muse resume --last --agents "$(cat agents.json)"
```

## Options / Props

| Field | Required | Value |
| --- | --- | --- |
| `description` | Yes | When to use this agent. The lead reads it to choose an agent, so say what the agent does and what to give it. Up to 4,096 bytes. |
| `prompt` | Yes | The agent's standing instructions, applied to every task it receives. This is where you shape the agent for its objective: what to focus on, what to produce and how to report back. The task the lead writes at spawn time arrives as the agent's input. |
| `model` | No | The model ID the agent runs on. Omit it to use the lead's model. |
| `effort` | No | The agent's reasoning effort: `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max` or `ultra`. The Meta provider doesn't accept `none`. Omit it to use the lead's effort. |
| `tools` | No | An array of the tool names the agent can use. Omit it to give the agent every tool the lead has. |
| `disallowedTools` | No | An array of tool names to remove from the agent's tools. |

## Notes

- Muse Code doesn't save the definitions, so they apply only to the session or run you pass them to. The flag can appear only once per command, so put every definition in the one object.
- Name the agents in your prompt. The lead chooses an agent from its description, and a prompt that says which agent does which step gives you a predictable split.
- Agent names use lowercase letters, with words separated by single hyphens, such as `subagent` or `test-writer`. Muse Code refuses to start when the JSON is malformed, when the top-level value isn't an object, when a name breaks that rule, or when two keys repeat a name.
- An agent can narrow the lead's toolset, but it can't expand it. The [permission boundary](https://dev.meta.ai/docs/muse-code/permissions) that applies to the lead also applies to every agent it spawns.
- A definition with a missing `description` or `prompt`, a field of the wrong type, or an unrecognized key is invalid. Muse Code still starts, but the lead can't spawn that agent. Check the spelling of every key, including the case of `disallowedTools`.
- Choosing models: put the most capable model where judgment is made once, and a lower-cost model where work repeats (for example, lead on Muse Wonder, subagents on Muse Ember). The `model` value must be a model your account offers; if it isn't available, the agent runs on the lead's model by default instead of failing, and Muse Code tells the lead which model ran. Before a long run, check each model ID against the [`/models`](https://dev.meta.ai/docs/muse-code/configuration#model) list.
- Set `effort` on each agent when it should reason more or less than the lead; a subagent that follows a complete brief often needs less reasoning than the lead that wrote it.
- Agent definitions apply only to the subagents the lead spawns. The lead is your main session, and its model comes from `--model`.
- Muse Code agent definitions are separate from Claude Code subagent files (anthropic-claude-code-extend), OpenAI Codex custom agents (openai-codex) and OpenCode agents (opencode-usage).
- Source: https://dev.meta.ai/docs/muse-code/agents (retrieved 2026-12-24)

## Related

- [replace-default-subagent.md](./replace-default-subagent.md)
- [agent-definition-files.md](./agent-definition-files.md)
- [custom-agents-model-request.md](./custom-agents-model-request.md)
- [subagents.md](./subagents.md)

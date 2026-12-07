---
source: https://dev.meta.ai/docs/cookbook/organize-photos-with-subagents
---

# Organize a photo library with parallel subagents

Run 16 parallel subagents from one Muse Code prompt, using a larger planner model and a smaller worker model.

## Signature / Usage

The one prompt given to Muse Code:

```text
Caption, rename and sort all the photos in Photos/Inbox into albums. First caption a small sample to choose the albums, then write one pipeline script in the workspace that sends 8 photos per muse-ember request at 512 px with minimal reasoning effort, and have 16 muse-ember subagents run it in parallel on their shards. The Model API is OpenAI-compatible: base URL in $MODEL_API_BASE, key in $MODEL_API_KEY, model id in $EMBER_MODEL.
```

The Muse Code settings the recipe's `run.sh` passes on the command line:

```text
--model muse-wonder-1.0
--agents
agents.execution_capacity=17
run.workflow_trigger_mode="off"
provider_retry.*
--parallel-tool-calls
--yolo
```

## Options / Props

| Setting | Why |
| --- | --- |
| `--model muse-wonder-1.0` | Muse Wonder is the main model: it plans, writes the scripts and supervises. |
| `--agents` with a generic `ember-worker` | A worker that runs on Muse Ember and knows nothing about photos: Muse Wonder writes its task. The default `general-purpose` subagent gets the same definition, so every worker runs on Muse Ember even if Muse Wonder doesn't name `ember-worker`. |
| `agents.execution_capacity=17` | Muse Code runs 7 subagents at once by default (8 slots including the main agent). Muse Wonder plus 16 workers needs 17. |
| `run.workflow_trigger_mode="off"` | Keeps Muse Wonder from switching to Workflow mode, which adds helper agents on its own model. |
| `provider_retry.*` | Retries a busy endpoint after 2–4 seconds instead of waiting up to a minute. |
| `--parallel-tool-calls` | Lets Muse Wonder spawn all 16 workers in one step. |
| `--yolo` | Auto-approves the shell commands the agents run. |

## Notes

- The recipe's `run.sh` and the photo download scripts are in the cookbook repository and are not in the source text, so no launch command is reproduced; the Meta Model API calls (`$MODEL_API_BASE`, `$MODEL_API_KEY`, the Muse Ember requests in the pipeline) are out of scope for this skill.
- `--yolo` disables approval and the sandbox and trusts the workspace, and the agents can read `MODEL_API_KEY`. Use a key you can share with the agents, and run the recipe only inside an already-isolated container or VM that holds no other real credentials, never on a workstation; running it only in the recipe's folder, as the recipe says, does not keep the agents away from other files or credentials on the host (see [Run without guardrails](../references/configuration/run-without-guardrails.md)). These are Muse Code subagents, separate from Claude Code subagents (anthropic-claude-code-extend), Codex subagents (openai-codex) and OpenCode agents (opencode-usage).
- Troubleshooting from the recipe: start Muse Code from the workspace folder, keep the prompt as written, and check that `EMBER_MODEL` names a model your Muse Code offers.
- Source: https://dev.meta.ai/docs/cookbook/organize-photos-with-subagents (retrieved 2026-12-07)

## Related

- [Custom agents with --agents](./custom-agents-json.md)
- [Replace the default subagent](./replace-default-subagent.md)
- [Subagents](../references/extending/subagents.md)
- [Run without guardrails](../references/configuration/run-without-guardrails.md)

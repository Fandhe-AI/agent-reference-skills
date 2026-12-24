---
source: https://dev.meta.ai/docs/cookbook/organize-photos-with-subagents
---

# Organize a photo library with parallel subagents

Run 16 parallel subagents from one Muse Code prompt, with Muse Ember 1.1 as both the main agent and the workers.

## Signature / Usage

The one prompt given to Muse Code:

```text
Caption, rename and sort all the photos in Photos/Inbox into albums. First caption a small sample to choose the albums, then write one pipeline script in the workspace that sends 8 photos per muse-ember request at 512 px with minimal reasoning effort, and have 16 muse-ember subagents run it in parallel on their shards. The Model API is OpenAI-compatible: base URL in $MODEL_API_BASE, key in $MODEL_API_KEY, model id in $EMBER_MODEL.
```

Run the recipe from a clone of the cookbook repository, only inside an isolated container or VM (`run.sh` passes `--yolo`; see Notes):

```bash
cd 08_muse_ember/02_organizing_images_with_subagents
pip install -r requirements.txt

export MODEL_API_KEY="<your Model API key>"   # used by the pipeline Muse Ember writes
export META_API_KEY="$MODEL_API_KEY"           # used by Muse Code (or run `muse login`)

# 1. Photos: start with 160 for a quick run; drop --limit for all 10,000 (~770 MB)
python3 prepare/fetch_photos.py --limit=160

# 2. One prompt in Muse Code
./run.sh              # interactive window with the prompt filled in
# ./run.sh exec       # or headless

# 3. Check the result
python3 check.py

# Start over (keeps the downloaded photos)
python3 prepare/fetch_photos.py --limit=160 --reset
```

## Options / Props

The Muse Code settings the recipe's `run.sh` passes on the command line:

| Setting | Why |
| --- | --- |
| `--model muse-ember-1.1 --reasoning-effort high` | Muse Ember is the main model too: it plans, writes the scripts and supervises. High effort applies to the main agent only; the workers run at low effort and the photo requests at minimal. |
| `--agents` with a generic `ember-worker` | A worker that knows nothing about photos: the main agent writes its task. The default `general-purpose` subagent gets the same definition, so every worker runs at low effort with a 20-turn limit even if the main agent doesn't name `ember-worker`. |
| `agents.execution_capacity=17` | Muse Code runs 7 subagents at once by default (8 slots including the main agent). The main agent plus 16 workers needs 17. |
| `run.workflow_trigger_mode="off"` | Keeps the main agent from switching to Workflow mode, which adds helper agents of its own. |
| `provider_retry.*` | Retries a busy endpoint after 2–4 seconds instead of waiting up to a minute. |
| `--parallel-tool-calls` | Lets the main agent spawn all 16 workers in one step. |
| `--yolo` | Auto-approves the shell commands the agents run. |

## Notes

- `run.sh`, `check.py` and the photo download script are in the cookbook repository; their contents are not in the source text. `run.sh` starts Muse Code inside `workspace/`, so the main agent sees only `Photos/Inbox`. The Meta Model API calls (`$MODEL_API_BASE`, `$MODEL_API_KEY`, the Muse Ember requests in the pipeline) are out of scope for this skill.
- `--yolo` disables approval and the sandbox and trusts the workspace, and the agents can read `MODEL_API_KEY`. Use a key you can share with the agents, and run the recipe only inside an already-isolated container or VM that holds no other real credentials, never on a workstation; running it only in the recipe's folder, as the recipe says, does not keep the agents away from other files or credentials on the host (see [Run without guardrails](../references/configuration/run-without-guardrails.md)). These are Muse Code subagents, separate from Claude Code subagents (anthropic-claude-code-extend), Codex subagents (openai-codex) and OpenCode agents (opencode-usage).
- Optional `run.sh` settings: `EMBER_MODEL` (default `muse-ember-1.1`), `COORDINATOR_MODEL` (default: the same as `EMBER_MODEL`), `COORDINATOR_EFFORT` (default `high`) and `MODEL_API_BASE` (default `https://api.meta.ai/v1`). To plan with Muse Wonder, as in the first version of the recipe, set `COORDINATOR_MODEL=muse-wonder-1.0 COORDINATOR_EFFORT=low`.
- The main agent chooses the albums and the file layout, so results vary between runs; `check.py` reports how many photos were filed.
- Source inconsistency: https://dev.meta.ai/docs/muse-code/agents still describes this recipe as a Muse Wonder lead with 16 Muse Ember workers.
- Troubleshooting from the recipe: start Muse Code from the workspace folder, keep the prompt as written, and check that `EMBER_MODEL` names a model your Muse Code offers. For 429 responses with a low rate limit, ask for fewer subagents in the prompt.
- Source: https://dev.meta.ai/docs/cookbook/organize-photos-with-subagents (retrieved 2026-12-24)

## Related

- [Port Python to Rust with one long-running agent](./port-python-to-rust.md)
- [Custom agents with --agents](./custom-agents-json.md)
- [Replace the default subagent](./replace-default-subagent.md)
- [Subagents](../references/extending/subagents.md)
- [Run without guardrails](../references/configuration/run-without-guardrails.md)

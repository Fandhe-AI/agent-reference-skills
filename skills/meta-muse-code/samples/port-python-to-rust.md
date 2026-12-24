---
source: https://dev.meta.ai/docs/cookbook/python-to-rust
---

# Port Python to Rust with one long-running agent

Port 16 Pygments lexers from Python to Rust with a single unattended Muse Code agent on Muse Ember 1.1 and four prompts, each ending at a checkable gate.

## Signature / Usage

Run everything in a disposable, isolated container or VM that holds no other real credentials: `launch.sh` runs the agent unattended (see Notes).

Create the workspace outside your clone of the cookbook, so the agent can't see the held-out list:

```bash
mkdir -p ~/pygments-port
cd ~/pygments-port
printf 'pygments/\nheldout/\npygments-rs/target/\n' > .gitignore
git clone https://github.com/pygments/pygments.git pygments
git -C pygments checkout --detach a43b45dcf081b6010c6ab4428f149f7f6d2499c4
git init -q && git add .gitignore && git commit -q -m "Init workspace"
```

Launch Muse Code. `<recipe>` is the recipe's directory in your clone of the cookbook (`08_muse_ember/01_python_to_rust`):

```bash
export MODEL_API_KEY=...   # only if you use an API key
cd ~/pygments-port && bash <recipe>/launch/launch.sh
```

Paste `prompts/PROMPT_0.md`, `prompts/PROMPT_1.md` and `prompts/PROMPT_2.md` in order, each after the previous one stops. Then download the held-out files in a second terminal and paste `prompts/PROMPT_3.md`:

```bash
python3 <recipe>/heldout-tools/fetch.py --dest ~/pygments-port/heldout
```

If a turn ends before its work is done, type:

```text
Continue.
```

To compare with the earlier multi-agent setup, set up `~/pygments-port` from the prebuilt `starter-kit/` first, launch with a planner model, then run `prompts/multi-agent/PROMPT_1.md`, `PROMPT_2.md` and `PROMPT_3.md` in order:

```bash
# Set up ~/pygments-port from starter-kit/ (see SETUP.md), then:
cd ~/pygments-port && PLANNER_MODEL=muse-wonder-1.0 EMBER_MODEL=muse-ember-1.0 bash <recipe>/launch/launch.sh
```

## Options / Props

Settings `launch.sh` reads from the environment:

| Variable | Default | What it sets |
| --- | --- | --- |
| `EMBER_MODEL` | `muse-ember-1.1` | The Muse Ember model |
| `EFFORT` | `max` | Reasoning effort |
| `PLANNER_MODEL` | unset (solo mode) | Set `muse-wonder-1.0` to run the earlier multi-agent setup |

What each prompt does and where it stops:

| Prompt | What the agent builds | Gate |
| --- | --- | --- |
| `PROMPT_0.md` | New `pygments-rs/` crate: regex lexer engine, CLI, path and benchmark tools, and the Python lexer as a worked example | `cargo test`, exact parity on all 90 upstream Python inputs, Rust faster than Python on ~1 MB |
| `PROMPT_1.md` | The checker `pygments-rs/tools/diff.py` and its unit tests | All unit tests pass, broken-stream probes rejected, worktree isolation verified |
| `PROMPT_2.md` | 5 crafted inputs per language, shared engine fixes, and all 16 language ports | `cargo test`, `SCORE fail=0` on every upstream and crafted input, Rust faster than Python on every benchmarked language |
| `PROMPT_3.md` | Scores all 16 languages on 62 held-out files with no code changes | Exact token parity on held-out files |

## Notes

- `launch.sh` starts one Muse Code agent with a clean environment (`env -i`) and runs it unattended, so the recipe says to use a disposable workspace. The source text does not show the script's approval and sandbox flags; read `launch.sh` before you run it. A disposable folder alone does not keep an agent that runs without guardrails away from other files or credentials on the host, so use an isolated container or VM (see [Run without guardrails](../references/configuration/run-without-guardrails.md)).
- Quick trial before the full run: the recipe's `quickstart/` folder ports only the Go lexer, with no starter kit or Pygments clone. Copy the folder, install `pygments==2.21.0`, open it in Muse Code with `muse-ember-1.1`, and paste `quickstart/PROMPT.md`; the agent checks parity with `python3 verify.py --bench`.
- Prerequisites: Linux, Git, Python 3.10+, Rust 1.98.1 through rustup, and Muse Code ([install](../scripts/install.md)). Sign in with your plan, or use an API key with a low spend limit. `SETUP.md` in the recipe lists the full requirements, including the Git identity used for commits.
- The prompts, `launch.sh`, `SETUP.md`, `starter-kit/` and `agents/agents.json` are in the cookbook repository; their contents are not in the source text and are not reproduced here.
- When a held-out file fails, report the failure. Changing code in response turns the held-out files into another development set.
- In multi-agent mode, if a worker seems stuck, open `/workflows` and read the worker's conversation. The planner looks for the worker's commit before it redispatches the task.
- When it fits: there is an executable reference implementation to check against automatically, and the work benefits from keeping context in one long agent loop.
- Recorded solo run: about 43 minutes, 221 model calls, 333/333 supplied inputs and 62/62 held-out files matched. The earlier multi-agent setup (Muse Wonder planner and 41 `muse-ember-1.0` workers, from the prebuilt starter kit) used 1,857 calls in about 39 minutes, also 62/62. Models are non-deterministic, so your results may differ.
- Source inconsistency: https://dev.meta.ai/docs/muse-code/agents still describes this recipe as a Muse Wonder planner that dispatches Muse Ember port-workers; that is now the earlier setup.
- Source: https://dev.meta.ai/docs/cookbook/python-to-rust (retrieved 2026-12-24)

## Related

- [Organize a photo library with parallel subagents](./organize-photos-with-subagents.md)
- [Custom agents with --agents](./custom-agents-json.md)
- [Agent definition files](../references/extending/agent-definition-files.md)
- [Run without guardrails](../references/configuration/run-without-guardrails.md)

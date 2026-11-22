---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation
---

# Agent evaluation overview

Agent evaluation measures and improves the performance, safety and quality of agents. It follows an iterative workflow from eval cases through inference, traces, metrics, analysis and optimization, and supports scenario generation with user simulation, environment simulation, multi-turn autoraters and prompt optimization.

## Signature / Usage

### Install an evaluation skill for an AI coding assistant

Agents CLI eval skill (CLI-driven evaluation and optimization of ADK agents using `agents-cli eval` commands):

Adapted (not in the official docs): instead of installing from the repository's moving default branch, clone it into a new directory, check out a reviewed commit and confirm that `HEAD` is that commit (Notes).

```bash
git clone https://github.com/google/agents-cli agents-cli-eval &&
git -C agents-cli-eval checkout 2fa159a803aceec3b4df808901e53a08a6f1fb2a &&
[ "$(git -C agents-cli-eval rev-parse HEAD)" = 2fa159a803aceec3b4df808901e53a08a6f1fb2a ] &&
echo "agents-cli-eval is at the reviewed commit"
```

Review the files in `agents-cli-eval`, and continue only if they are what you expect (not in the official docs).

Adapted (not in the official docs): the skill is installed from the local checkout with the skills CLI pinned to 1.7.6, only if its `HEAD` is still the reviewed commit and its working tree is clean (Notes).

```bash
[ "$(git -C agents-cli-eval rev-parse HEAD)" = 2fa159a803aceec3b4df808901e53a08a6f1fb2a ] &&
EVAL_SKILL_STATUS=$(git -C agents-cli-eval status --porcelain --ignored --untracked-files=all) &&
[ -z "${EVAL_SKILL_STATUS}" ] &&
npx skills@1.7.6 add ./agents-cli-eval --skill google-agents-cli-eval
```

Agent Platform Gen AI evaluation service flywheel skill (SDK-driven playbook around `client.evals.evaluate()`):

Adapted (not in the official docs): as above, clone into a new directory, check out a reviewed commit and confirm `HEAD` (Notes).

```bash
git clone https://github.com/google/skills google-skills-eval &&
git -C google-skills-eval checkout 4bb21ebfa085f6307d5d62bc21765e1d3433f11d &&
[ "$(git -C google-skills-eval rev-parse HEAD)" = 4bb21ebfa085f6307d5d62bc21765e1d3433f11d ] &&
echo "google-skills-eval is at the reviewed commit"
```

Review the files in `google-skills-eval`, and continue only if they are what you expect (not in the official docs).

Adapted (not in the official docs): the skill is installed from the local checkout with the skills CLI pinned to 1.7.6, only if its `HEAD` is still the reviewed commit and its working tree is clean (Notes).

```bash
[ "$(git -C google-skills-eval rev-parse HEAD)" = 4bb21ebfa085f6307d5d62bc21765e1d3433f11d ] &&
EVAL_SKILL_STATUS=$(git -C google-skills-eval status --porcelain --ignored --untracked-files=all) &&
[ -z "${EVAL_SKILL_STATUS}" ] &&
npx skills@1.7.6 add ./google-skills-eval --skill agent-platform-eval-flywheel
```

## Options / Props

### Procedure summary

| Phase | Activity | Goal |
|---|---|---|
| **Design** | Define eval cases | Specify agent tasks and expected outcomes. |
| **Execution** | Run inferences | Generate real-world or simulated conversation traces. |
| **Scoring** | Compute metrics | Grade traces using automated raters (Task Success, Safety). |
| **Refinement** | Optimize agent | Propose and verify improvements to instructions or tools. |

## Notes

- Evaluation process (from the source): 1. define eval cases (an eval case specifies an agent's task: one or multiple conversation steps, the conversation context (the agent's state) and a specification for simulating user responses during inference); 2. run inferences (if an eval case contains a conversation plan, user responses are simulated); 3. generate traces (a trace is "a factual, immutable record of the agent's behavior, including model inputs, responses, and tool calls"); 4. compute metrics (prebuilt or custom raters; reference-based metrics such as Exact Match require a reference answer, reference-free metrics such as Helpfulness evaluate the trace on its own, so traces from production traffic or external logs can be scored); 5. conduct analysis (metrics, rubrics and verdicts); 6. optimize the agent (analyzes results, proposes improvements and iteratively reruns to verify gains).
- Core capabilities (from the source): scenario generation and user simulation (multi-turn synthetic test scenarios from the agent's instructions and tool definitions); environment simulation (intercept tool calls to inject custom behaviors, mocked data or simulated errors such as HTTP 503 errors or latency spikes); multi-turn evaluation (multi-turn autoraters over entire conversation histories); prompt optimization (generate and validate refined system instructions).
- Workflow stages (from the source): local development iteration (evaluate an ADK-based agent locally to iterate on prompt engineering and tool configurations) and deployed agent assessment (analyze historical traces or run synthetic benchmarks against agent endpoints).
- The source says the skills teach "your assistant the agent evaluation methodology"; `npx skills add` installs third-party content from the named GitHub repositories into the assistant. Review the repository before installing. These are Agent Skills for coding assistants (Gemini CLI or others), not part of this repository's skills.
- Agent evaluation here concerns Google's ADK / Agent Runtime agents, not Claude Code or the Claude Agent SDK.
- The source also links Simulate agent behavior, Run evaluation, Manage evaluation metrics and View evaluation results pages and an end-to-end notebook (multi-turn evaluation with user simulation, metric registration and auto loss analysis).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/optimize/evaluation/agent-evaluation (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source runs `npx skills add https://github.com/google/agents-cli --skill google-agents-cli-eval` and `npx skills add https://github.com/google/skills --skill agent-platform-eval-flywheel`, which install whatever the default branch holds at that moment. The examples pin commits resolved with `git ls-remote https://github.com/<owner>/<repo> HEAD` on 2026-11-22 (`google/agents-cli` 2fa159a803aceec3b4df808901e53a08a6f1fb2a, `google/skills` 4bb21ebfa085f6307d5d62bc21765e1d3433f11d); review the repository at the commit you use and update the SHA after your own review. The skills CLI supports a local directory as the source: the examples pin the CLI to `skills@1.7.6` (published to npm on 2026-11-03), whose command reference (https://github.com/vercel-labs/skills/blob/v1.7.6/docs/commands.md) says "Install skills from a repository, URL, or local directory" and shows `npx skills add ./my-local-skills` under "# Local path". Each install command checks `HEAD` and that `git status --porcelain --ignored --untracked-files=all` succeeds with empty output again in its own `&&` chain (git-status(1): "Ignored files are not listed unless --ignored is used"; for untracked files, "The default can be changed using the status.showUntrackedFiles configuration variable", which `--untracked-files=all` overrides), so it doesn't install a leftover or modified directory when the clone block failed or was skipped.

## Related

- [evaluate-agents.md](./evaluate-agents.md)
- [evaluate-online.md](./evaluate-online.md)
- [view-results.md](./view-results.md)

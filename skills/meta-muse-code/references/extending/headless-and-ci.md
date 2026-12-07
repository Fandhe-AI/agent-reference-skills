---
source: https://dev.meta.ai/docs/muse-code/extending#headless
---

# Headless and CI

Run Muse Code without a terminal UI. `muse exec` takes one prompt, runs it to completion, and exits, so you can drive the agent from a script, a job, or a CI pipeline.

## Signature / Usage

```bash
muse exec "Update the changelog for the latest release and run the tests."
muse exec --prompt-file ./task.txt
muse exec --json "Refactor the auth module and run the tests."   # JSONL events on stdout
```

Resume and audit non-interactively:

```bash
muse exec --session-id <uuid> "Continue the task."
muse export --session <uuid> --out run.json
```

## Options / Props

| Flag | Description |
| --- | --- |
| `--prompt-file` | Read the prompt from a file. |
| `--json` | JSONL events on stdout. |
| `--disable-approval` | Skip approval prompts, but keep the [sandbox](https://dev.meta.ai/docs/muse-code/permissions#sandbox) on to contain what runs. |
| `--yolo` | Disable approval and the sandbox for a fully unattended run. It also trusts the workspace, so use it only on trusted code in a disposable, isolated container. See [run without guardrails](https://dev.meta.ai/docs/muse-code/permissions#run-without-guardrails). |
| `--max-model-steps` | Cap a run's work so a stuck task can't loop indefinitely. |
| `--session-id <uuid>` | Continue an existing session non-interactively. |
| `--allow-workspace-switch` | Allow a workspace mismatch, which Muse Code otherwise refuses. |

Exit codes of `muse exec`:

| Code | Meaning |
| --- | --- |
| `0` | The turn completes. |
| `1` | The run fails or is cancelled (including a `--max-model-steps` limit). |
| `2` | Usage error. |
| `130` / `143` | SIGINT / SIGTERM. |

## Notes

- `muse exec` prints the agent's output to stdout. The exit code reflects how the run ended, not whether the work is correct: an agent can finish its turn (exit `0`) and still report failing tests, so gate on your own test command, not on the exit code alone.
- A non-interactive run has no one to answer an approval prompt, so choose an approval posture in advance.
- `--yolo` belongs only in an already-isolated container or VM that holds no real credentials; never use it on a workstation with access to real credentials or infrastructure (see [run-without-guardrails.md](../configuration/run-without-guardrails.md)).
- The sandbox must be able to run on the CI runner: on Linux that needs a working bubblewrap and a non-musl build. Without it, every sandboxed shell command aborts as an environment failure.
- Headless runs are [sessions](https://dev.meta.ai/docs/muse-code/interactive#session-model) like any other. `muse resume` opens the interactive UI and is not a headless surface.
- The export document embeds the CLI version that produced it, so pin the version if you gate on its hash.
- This is Muse Code's `muse exec`, separate from Claude Code headless mode (anthropic-claude-code), `codex exec` (openai-codex) and OpenCode CLI (opencode-usage).
- Source: https://dev.meta.ai/docs/muse-code/extending (retrieved 2026-12-07)

## Related

- [subagents.md](./subagents.md)
- [overview.md](./overview.md)

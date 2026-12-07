---
source: https://dev.meta.ai/docs/muse-code/extending#headless
---

# Headless and CI run

Run one prompt to completion with `muse exec` from a script or CI job, then resume and audit the session.

## Signature / Usage

```bash
muse exec "Update the changelog for the latest release and run the tests."
muse exec --prompt-file ./task.txt
muse exec --json "Refactor the auth module and run the tests."   # JSONL events on stdout
```

Resume an interrupted job and export the session record:

```bash
muse exec --session-id <uuid> "Continue the task."
muse export --session <uuid> --out run.json
```

## Notes

- The exit code reflects how the run ended, not whether the work is correct: `0` when the turn completes, `1` on failure or cancel, `2` for a usage error, `130` or `143` on SIGINT or SIGTERM. Gate on your own test command.
- A non-interactive run has no one to answer approval prompts. Choose `--disable-approval` (sandbox stays on) or `--yolo` (no approval, no sandbox, trusts the workspace; only on trusted code in a disposable, already-isolated container or VM that holds no real credentials, never on a workstation). Cap the run with `--max-model-steps`.
- On Linux CI the sandbox needs a working bubblewrap and a non-musl build, otherwise every sandboxed shell command aborts.
- `muse resume` opens the interactive UI and is not headless. This is Muse Code's `muse exec`, separate from Claude Code headless mode (anthropic-claude-code), `codex exec` (openai-codex) and the OpenCode CLI (opencode-usage).
- Source: https://dev.meta.ai/docs/muse-code/extending (retrieved 2026-12-07)

## Related

- [Headless and CI reference](../references/extending/headless-and-ci.md)
- [Run without guardrails](../references/configuration/run-without-guardrails.md)

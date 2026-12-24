---
source: https://dev.meta.ai/docs/muse-code/extending#headless
---

# Headless and CI

Run `muse exec` non-interactively for scripts and CI, then resume and export the session.

## Signature / Usage

### Run one prompt to completion

```bash
muse exec "Update the changelog for the latest release and run the tests."
muse exec --prompt-file ./task.txt
muse exec --json "Refactor the auth module and run the tests."   # JSONL events on stdout
```

### Pick an approval posture for automation

`--disable-approval`

Skips approval prompts but keeps the sandbox on.

`--yolo`

> **Warning**: `--yolo` disables approval and the sandbox and trusts the workspace. Use it only on trusted code in a disposable, isolated container, never on a workstation with real credentials. On a pull-request or fork checkout, the checkout's `AGENTS.md`, rules and skills are attacker-controlled instructions.

### Cap a run

`--max-model-steps <n>`

### Choose Contributor mode for a run

```bash
muse exec --contributor-mode off "Summarize the changes on this branch"
```

### Continue and export a session non-interactively

```bash
muse exec --session-id <uuid> "Continue the task."
muse export --session <uuid> --out run.json
```

`--allow-workspace-switch`

Pass it to continue despite a workspace mismatch.

### Run without a retained session log

`muse exec --no-session-log`

### List available models

Adapted (not in the official docs): the changelog writes `exec --list-models`; the command is run as `muse exec --list-models`.

`muse exec --list-models`

Prints the model IDs your provider offers, one per line.

### Attach an image

`muse exec --image`

## Notes

- Exit codes: `0` when the turn completes, `1` when it fails or is cancelled (including a `--max-model-steps` limit), `2` for a usage error, `130` or `143` on SIGINT or SIGTERM. Exit `0` does not mean the work is correct; gate on your own test command.
- On Linux the CI sandbox needs a working bubblewrap and a non-musl build; otherwise every sandboxed shell command aborts.
- `muse resume` opens the interactive UI and is not a headless surface.
- `--no-session-log` forfeits resume, trajectory export and reattach, automatic retained-session naming and peer messaging, and retained workflow recovery.
- `muse exec --image` is named in the changelog only (1.4.18: attached images are labeled `[Image #N]` in the prompt, with `--json` too); no fuller usage is documented. `muse exec --list-models` is a changelog entry from 1.4.24.
- Adapted from the official docs: the 1.4.24 changelog entry spells the command `exec --list-models`; the `muse` prefix is added so the shell does not run its built-in `exec`.
- Muse Code is separate from Claude Code, OpenAI Codex (`codex exec`) and OpenCode (opencode-usage).
- Source: https://dev.meta.ai/docs/muse-code/extending#headless (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [auth.md](./auth.md)
- [launch-flags.md](./launch-flags.md)
- [../references/extending/headless-and-ci.md](../references/extending/headless-and-ci.md)

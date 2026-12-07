---
source: https://dev.meta.ai/docs/muse-code/workflows
---

# Save, recover and configure reusable workflows

Save a JavaScript workflow when your team repeats the same orchestration pattern.

## Signature / Usage

```text
Create review-change.js as a reusable workflow that reviews the current change for
API compatibility, security risks, and missing tests in parallel, then synthesizes
one prioritized report. Keep every child read-only.
```

Save it at project scope to write `.agents/workflows/review-change.js`:

```bash
muse workflows save review-change --from ./review-change.js --scope project
```

Before listing project workflows, start Muse Code in the repository and trust the workspace. Then exit the session and run:

```bash
muse workflows list
```

Run a saved workflow by asking for it in an interactive session:

```text
Run the saved review-change workflow against my current changes.
```

Recover after a process restart (workflow-engine-enabled build and retained session identifiers):

```bash
muse workflows recover <run-id> --session <session-id> --apply
```

## Options / Props

`/settings` > **Tools > Workflows**:

| Mode | Description |
| --- | --- |
| `auto` | Muse Code can propose and launch a workflow for workflow-scale work. |
| `explicit` | Muse Code launches a workflow when you request one directly. |
| `off` | Muse Code removes the workflow tool from the session. |

## Notes

- You can also provide an existing `.js` script written for your Muse Code version.
- The save is local. Commit or otherwise share `.agents/workflows/review-change.js` before another clone can discover it. User-scoped workflows are stored in your Muse Code configuration directory and remain local to your account.
- A project-scoped and user-scoped workflow can have the same name. Discovery selects the project workflow because project scope has higher precedence.
- Muse Code loads named workflows once when a session starts. Save the workflow before launching the session that will run it; if a session is already open, restart Muse Code after saving. Project workflows load after you trust the workspace. User-scoped workflows remain available across projects.
- Workflow names can contain lowercase letters, digits, periods, underscores, and hyphens. The first character must be a lowercase letter or digit, and the complete name can contain up to 64 characters.
- Authoring constraints: the source must be a regular, nonempty UTF-8 file no larger than 512 KiB. Saving validates the file and name, but it does not parse or run the JavaScript. Syntax errors appear when the workflow launches. Saving defaults to project scope. A collision at the exact selected destination fails unless you pass `--overwrite`; the same name may exist in another scope. A completed script must return a JSON-serializable value; `undefined` and other non-JSON terminal values fail the workflow.
- In an ordinary retained interactive session, Muse Code persists generated inline JavaScript under the durable workflow directory inside that session's retained directory. The Workflow result returns the script as `scriptPath`. If no workflow session directory is available, including relevant `muse --no-session-log` sessions, Muse Code falls back to process-lifetime temporary storage. That fallback disappears when the process exits and cannot support retained recovery.
- For same-process editing, wait for the failed workflow owner to stop, edit the returned `scriptPath`, and call the Workflow tool with that path and the same run's `resumeFromRunId`. The resumed workflow evaluates the script from the top and reuses the longest unchanged prefix of completed child calls.
- Restart recovery reads the retained workflow records and script. It reuses committed results and restarts only remaining child work when applicable. Wait for the current workflow attempt to finish or fail before you resume it. One workflow owner runs at a time.
- The workflow-mode setting applies immediately to the current session.
- Muse Code workflows are unrelated to GitHub Actions workflows and to Claude Code, OpenAI Codex or OpenCode features of similar names.
- Source: https://dev.meta.ai/docs/muse-code/workflows (retrieved 2026-12-07)

## Related

- [workflows-run.md](./workflows-run.md)

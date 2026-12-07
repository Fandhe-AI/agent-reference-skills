---
source: https://dev.meta.ai/docs/muse-code/workflows
---

# Workflows

Save, list and recover reusable multi-agent workflows.

## Signature / Usage

### Save a workflow at project scope

```bash
muse workflows save review-change --from ./review-change.js --scope project
```

### List workflows

```bash
muse workflows list
```

Start Muse Code in the repository and trust the workspace first, then exit the session and run this.

### Recover after a process restart

```bash
muse workflows recover <run-id> --session <session-id> --apply
```

### Monitor runs

`/workflows`

### Request a workflow in a session

```text
Run the saved review-change workflow against my current changes.
```

## Notes

- Workflows need a build with the workflow script engine and the staged rollout; the public `aarch64-apple-darwin` package does not include it.
- `--overwrite` is needed when saving over a workflow with the same name at the same scope.
- Workflow names: lowercase letters, digits, periods, underscores, hyphens; up to 64 characters.
- These workflows are Muse Code's own and unrelated to Claude Code routines, OpenAI Codex or OpenCode features.
- Source: https://dev.meta.ai/docs/muse-code/workflows (retrieved 2026-12-07)

## Related

- [agents.md](./agents.md)
- [../references/usage/workflows-saved.md](../references/usage/workflows-saved.md)

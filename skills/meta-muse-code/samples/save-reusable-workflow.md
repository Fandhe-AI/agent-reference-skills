---
source: https://dev.meta.ai/docs/muse-code/workflows#save-a-reusable-workflow
---

# Save and run a reusable workflow

Have Muse Code author a JavaScript workflow, save it at project scope, list it and run it by name.

## Signature / Usage

```text
Create review-change.js as a reusable workflow that reviews the current change for
API compatibility, security risks, and missing tests in parallel, then synthesizes
one prioritized report. Keep every child read-only.
```

```bash
muse workflows save review-change --from ./review-change.js --scope project
```

```bash
muse workflows list
```

```text
Run the saved review-change workflow against my current changes.
```

Recover a workflow after a process restart:

```bash
muse workflows recover <run-id> --session <session-id> --apply
```

## Notes

- Project scope writes `.agents/workflows/review-change.js`; commit it so other clones can discover it. Project scope takes precedence over a same-named user-scoped workflow.
- Workflows load once at session start: save before launching the session. Project workflows load only after the workspace is trusted.
- Names: lowercase letters, digits, periods, underscores and hyphens, starting with a letter or digit, up to 64 characters. Source must be a nonempty UTF-8 file up to 512 KiB; saving does not parse the JavaScript, and an existing destination needs `--overwrite`.
- Recovery needs a workflow-engine-enabled build and a retained session.
- Source: https://dev.meta.ai/docs/muse-code/workflows (retrieved 2026-12-07)

## Related

- [Saved workflows](../references/usage/workflows-saved.md)
- [Workflow requests](./workflow-requests.md)

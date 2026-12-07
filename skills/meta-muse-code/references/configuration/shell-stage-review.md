---
source: https://dev.meta.ai/docs/muse-code/permissions
---

# Review shell commands stage by stage

Muse Code reviews a compound shell command one stage at a time, not as a single line. It parses the command into ordered stages, checks each one against policy, and blocks on the first stage it cannot approve.

## Signature / Usage

```bash
wc -l report.log && echo cleaning && rm -rf report.log
```

`wc -l report.log` and `echo cleaning` are read-only, so they pass automatically. Muse Code classifies `rm -rf report.log` as dangerous, so it holds for review at stage 3 of 3.

## Notes

- The command runs as one unit only after every stage passes. If you reject the held stage, nothing runs, not even the safe stages before it.
- How Muse Code treats a stage with no matching rule depends on the approval mode. A command that the parser cannot safely decompose, such as shell grouping or control flow that produces no reviewable stages, can also stop for review.
- On Windows, agent-run commands go through PowerShell rather than Bash, and the same stage-by-stage review applies.
- Source: https://dev.meta.ai/docs/muse-code/permissions (retrieved 2026-12-07)

## Related

- [Approval modes](./approval-modes.md)
- [Trust scopes](./trust-scopes.md)

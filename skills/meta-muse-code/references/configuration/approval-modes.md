---
source: https://dev.meta.ai/docs/muse-code/permissions#approval-modes
---

# Approval modes

Set the mode at launch with `--approval-mode`. A built-in judge reviews prompt-bound calls automatically.

## Signature / Usage

```bash
muse --approval-mode untrusted
```

Turn the judge off to send every review decision to you:

```bash
muse --approval-judge off
```

## Options / Props

| Mode | Description |
|------|-------------|
| `on-request` (default) | Recognized, non-dangerous parsed shell stages normally pass without a prompt, and the sandbox contains them. Dangerous or external-execution patterns stop for review. These include destructive removal forms and ripgrep options that can launch helper processes, such as `-z`, `--search-zip`, `--pre`, and `--hostname-bin`. Muse Code also checks wrappers around the command they launch |
| `untrusted` | Stricter. A shell stage with no matching allow rule stops for review, not only the dangerous ones. It escalates shell execution only. File reads and in-workspace `write_file` and `edit_file` writes still pass in any mode |
| `never` | Nothing stops for approval. The sandbox alone contains what runs |

## Notes

- `--approval-judge <on|off>` controls the built-in judge.
- The permissions page says in-workspace `write_file` and `edit_file` writes still pass in any mode. The changelog (1.5.5) says writes to protected files such as `.mcp.json` now go through approval.
- Source: https://dev.meta.ai/docs/muse-code/permissions (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [Shell command stage review](./shell-stage-review.md)
- [Permission profiles](./permission-profiles.md)

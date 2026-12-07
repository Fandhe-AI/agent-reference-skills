---
source: https://dev.meta.ai/docs/muse-code/permissions#approval-modes
---

# Approval mode and permission posture

Tighten or relax approvals at launch and understand staged shell review.

## Signature / Usage

```bash
muse --approval-mode untrusted
```

Turn off the built-in approval judge so every review decision goes to you:

```bash
muse --approval-judge off
```

A compound command is reviewed stage by stage:

```bash
wc -l report.log && echo cleaning && rm -rf report.log
```

## Notes

- Modes: `on-request` (default), `untrusted` (any shell stage with no matching allow rule stops for review), `never` (nothing stops; the sandbox alone contains runs).
- In the example, `wc -l` and `echo` pass automatically while `rm -rf report.log` holds at stage 3 of 3. If you reject it, nothing runs.
- Permission profiles (Ask me, Auto-review, Unrestricted, Read-only) set the starting posture via `permissions.default_profile`; Unrestricted equals `--yolo`.
- Trust choices: allow once, always allow in this workspace, or reject. A deny rule overrides any allow rule; interpreter prefixes such as `python` cannot be saved as a broad allow. Muse Code permissions are separate from Claude Code permissions (anthropic-claude-code-admin) and Codex approvals (openai-codex).
- Source: https://dev.meta.ai/docs/muse-code/permissions (retrieved 2026-12-07)

## Related

- [Approval modes](../references/configuration/approval-modes.md)
- [Permission profiles](../references/configuration/permission-profiles.md)
- [Shell stage review](../references/configuration/shell-stage-review.md)

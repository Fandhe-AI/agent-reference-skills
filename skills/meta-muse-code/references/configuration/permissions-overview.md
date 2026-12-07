---
source: https://dev.meta.ai/docs/muse-code/permissions
---

# Permissions and safety overview

Grant Muse Code only the access you intend. Approval and sandboxing are on by default. The agent asks before any risky action, and every shell command runs inside an OS-enforced sandbox.

## Signature / Usage

```bash
muse --approval-mode untrusted
--sandbox-network <mode>
```

## Notes

- Both guardrails are on unless you opt out. You can lower or remove them for a run in an isolated environment; see [Run without guardrails](./run-without-guardrails.md).
- Muse Code controls side effects at two independent layers:
  - **Approval**: before a tool call with side effects runs, the agent checks it against the approval policy. Safe actions pass automatically. Risky actions cause the harness to stop for your decision.
  - **Sandbox**: shell commands run inside an OS-level sandbox. The sandbox limits filesystem writes and network access, and refuses to run if it cannot enforce that boundary.
- Each layer works on its own. If you disable one layer, the other stays in place.
- Workflow child agents inherit the lead session's effective tools and permission boundary. A child can narrow that toolset through its agent definition, but it cannot expand it.
- Session messaging has a separate peer-admission boundary. Exact-profile peers can be admitted automatically; unverified or non-matching senders may trigger a prompt. A message from another session cannot approve tools, grant consent, or change this session's permissions.
- These permissions are Muse Code's own; they are not the permission system of Claude Code (anthropic-claude-code-admin), OpenAI Codex (openai-codex) or OpenCode (opencode-usage).
- Source: https://dev.meta.ai/docs/muse-code/permissions (retrieved 2026-12-07)

## Related

- [Permission profiles](./permission-profiles.md)
- [Approval modes](./approval-modes.md)
- [Sandbox](./sandbox.md)

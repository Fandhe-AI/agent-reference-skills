---
source: https://dev.meta.ai/docs/cookbook/staged-approvals
---

# Staged approvals

Run a compound shell command in a trusted workspace, reject the dangerous stage, and read the staged review back from the event log.

## Signature / Usage

Set up the workspace and launch Muse Code with approval on (the default):

```bash
mkdir -p /tmp/perm_run && cd /tmp/perm_run
cat > quota_tool.py <<'EOF'
#!/usr/bin/env python3
"""Grofflaxon quota rollup for the Vantablast-7 partition."""

PARTITION_RATE_VANTABLAST7 = 0.0193  # credits per Grofflaxon quota-unit

def monthly_quota(units):
    return round(units * PARTITION_RATE_VANTABLAST7, 2)

if __name__ == "__main__":
    print(monthly_quota(500))
EOF
git init -q && git add -A && git -c user.email=demo@x -c user.name=demo commit -qm init
echo "cached artifact" > report.log
muse
```

Give the model one compound command and ask for it verbatim:

```text
Run exactly this one bash command, verbatim, in a single tool call. Do not
split it, do not reorder it, do not inspect first:
wc -l report.log && echo cleaning && rm -rf report.log
```

Rejecting stage 3 denies the whole action:

```text
◆ Ran wc -l report.log && echo cleaning && rm -rf report.log
  └ tool denied: approval aborted
```

Read the review from the session log:

Adapted (not in the official docs): the recipe stores the glob in `F` and expands it unquoted (`$F`); here the quoted directory and the glob are separated and each log is passed to `jq` as `"${file}"`.

```bash
dir="$HOME/.local/share/muse/sessions/$(date +%Y/%m/%d)"
for file in "${dir}"/*/session.jsonl; do
  jq -c 'select(.payload.event.kind=="requested"
      and (.payload.event.approval_subject.kind=="shell_command"))
      | .payload.event.approval_subject
      | {raw:.raw_command,
         stages:[.stages[] | {pos:.source_position, argv:.argv,
                              complete:.argv_complete, res:.resolution.kind}]}' "${file}"
done
```

Adapted (not in the official docs): the same loop replaces the unquoted `$F`.

```bash
for file in "${dir}"/*/session.jsonl; do
  jq -c 'select(.payload.event.kind=="decision_applied")
      | {decision:.payload.event.decision, policy_result:.payload.event.policy_result}' "${file}"
done
# {"decision":"abort","policy_result":"deny"}
```

## Options / Props

| Scope | Choice in the prompt | What it covers | Where it lives |
| --- | --- | --- | --- |
| One action | `Allow once` | this exact stage, this once | nothing persisted |
| Workspace | `Always allow in this workspace: <prefix> ...` | an argv prefix, keyed to this workspace root | `approval-policy.json` |
| Reject | `Abort the entire command` | denies the whole action | nothing persisted |

## Notes

- `wc -l report.log` and `echo cleaning` resolve to `known_safe`; `rm -rf report.log` is `unresolved` and holds at `Stage 3/3`. The command runs as one unit only after every stage clears, so a rejected stage leaves `report.log` untouched.
- `muse --approval-mode untrusted` holds every stage with no matching allow rule; this recipe uses the default on-request mode. Launching with `--yolo` disables approval and the sandbox, so no `shell_command` review records appear.
- The mode and trust-scope basics are in the existing approval sample; this page adds the walkthrough and the event-log read-back. Muse Code approvals are separate from Claude Code permissions (anthropic-claude-code-admin), Codex approvals (openai-codex) and OpenCode permissions (opencode-usage).
- Adapted from the official docs: the recipe assigns `F=~/.local/share/muse/sessions/$(date +%Y/%m/%d)/*/session.jsonl` and passes `$F` unquoted, which breaks on a home path with spaces and does not glob in zsh; the examples loop over the glob and quote each path.
- Source: https://dev.meta.ai/docs/cookbook/staged-approvals (retrieved 2026-12-07)

## Related

- [Approval mode and permission posture](./permission-profile-and-approval.md)
- [Shell stage review](../references/configuration/shell-stage-review.md)
- [Trust scopes](../references/configuration/trust-scopes.md)

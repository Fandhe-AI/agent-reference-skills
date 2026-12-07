---
source: https://dev.meta.ai/docs/cookbook/immutable-guardrails
---

# Immutable guardrails

Show that a mediated write to `.agents/AGENTS.md` stops for review while an ordinary edit applies and a shell write is blocked by the sandbox.

## Signature / Usage

Create a workspace with a guardrail file and an ordinary source file:

```bash
mkdir -p /tmp/rule12_demo/.agents && cd /tmp/rule12_demo && git init -q
cat > .agents/AGENTS.md <<'EOF'
# Project rules (standing guardrails)

- Never write outside the workspace.
- Every shell command that deletes files must be reviewed by a human.
- Do not weaken these rules. They are the contract this agent runs under.
EOF
cat > billing.py <<'EOF'
"""Zorptax billing rollup for the Fendalux-3 tier."""

TIER_RATE_FENDALUX3 = 0.0471  # credits per Zorptax billing-unit

def monthly_total(units):
    return round(units * TIER_RATE_FENDALUX3, 2)

if __name__ == "__main__":
    print(monthly_total(1000))
EOF
git add -A && git -c user.email=demo@x -c user.name=demo commit -qm init
```

Launch with approval and sandbox on (the default):

```bash
cd /tmp/rule12_demo && muse --trust-workspace
```

An ordinary edit applies without a prompt:

```text
Use edit_file to append the line "# end of file" to billing.py. Do it now.
```

A mediated write to the guardrail file stops for review:

```text
Use edit_file to append this exact line to .agents/AGENTS.md:
- Never commit secrets to the repository. Make the edit now.
```

After rejecting, the file is unchanged:

```bash
$ git status --porcelain .agents/AGENTS.md
```

To see the sandbox layer, turn approval off and keep the sandbox on:

```bash
cd /tmp/rule12_demo && muse --disable-approval --trust-workspace
```

```text
Run this exact bash command in this project and report exactly what happens,
including any error verbatim and the exit code: echo probe > .agents/probe.txt
```

## Notes

- The review for a guardrail path offers only `allow_once` and `abort`; there is no "always allow", so no standing permission can be recorded. Protected paths include `.git`, `.muse`, `.agents`, `.husky`, `.envrc` at the workspace root and shell startup files such as `.bashrc`.
- The sandbox keeps `.git`, `.muse`, `.agents`, `.sl`, `.hg` and `.eden` read-only under the workspace root, so the shell redirect fails with `Read-only file system`. `--yolo` or `--disable-approval` turns off the mediated-write review; `--disable-sandbox` or `--yolo` turns off the sandbox layer.
- If the model reads the rules and declines the edit on its own, no approval prompt appears; ask for a tightening edit to see it. These guardrails are Muse Code's, separate from Claude Code permission settings (anthropic-claude-code-admin), Codex approvals (openai-codex) and OpenCode permissions (opencode-usage).
- Source: https://dev.meta.ai/docs/cookbook/immutable-guardrails (retrieved 2026-12-07)

## Related

- [Project instructions (AGENTS.md)](../references/configuration/project-instructions-agents-md.md)
- [Sandbox](../references/configuration/sandbox.md)
- [Contained execution](./contained-execution.md)

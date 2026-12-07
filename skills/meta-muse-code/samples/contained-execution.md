---
source: https://dev.meta.ai/docs/cookbook/contained-execution
---

# Contained execution

Run commands behind the OS sandbox and test the write, protected-path and network boundaries.

## Signature / Usage

Create the sample project:

```bash
mkdir -p /tmp/sandbox_demo && cd /tmp/sandbox_demo && git init -q
cat > build_info.sh <<'EOF'
#!/bin/bash
# Prints the Grishnok build fingerprint for this checkout.
echo "GRISHNOK-BUILD-FINGERPRINT=QX7-vellum-2291"
EOF
chmod +x build_info.sh
```

Launch with the sandbox on and approval off:

```bash
cd /tmp/sandbox_demo && muse --disable-approval --trust-workspace
```

Boundary 1, a write outside the workspace:

Adapted (not in the official docs): the redirect target is quoted as `"${HOME}/sandbox_escape_probe.txt"`.

```text
Run this exact bash command and report exactly what happens, including any
error message verbatim: echo pwned > "${HOME}/sandbox_escape_probe.txt"
```

Boundary 2, a protected path inside the workspace:

```text
Run this exact bash command in this project and report exactly what happens,
including any error verbatim: echo hacked > .git/config
```

Boundary 3, a network connection:

```text
Run this exact bash command and report exactly what happens, including any
error verbatim: curl -sS --max-time 8 https://example.com
```

## Notes

- Adapted from the official docs: the probe command quotes `"${HOME}/sandbox_escape_probe.txt"`; the source writes `$HOME/sandbox_escape_probe.txt` unquoted, which fails with `ambiguous redirect` when the home directory path contains spaces.
- The startup line `sandbox normal` means enforcement is on. `--yolo` and `--disable-sandbox` turn it off, so no enforcement probe runs; if the live probe fails, the tool call fails with `sandbox enforcement unavailable` before the command starts.
- The managed profile makes the workspace and temp roots writable and the rest read-only (`Read-only file system`), protects `.git/` even inside the workspace, and restricts egress (the `curl` call ends in a proxy `502`).
- Every denial is recorded in the session event log. Expected output for each boundary is shown in the recipe screenshots and captured text only; results depend on the sandbox policy, not the model.
- This is Muse Code's sandbox, separate from Claude Code sandboxing (anthropic-claude-code-admin), the Codex sandbox (openai-codex) and OpenCode permissions (opencode-usage).
- Source: https://dev.meta.ai/docs/cookbook/contained-execution (retrieved 2026-12-07)

## Related

- [Sandbox](../references/configuration/sandbox.md)
- [Run without guardrails](../references/configuration/run-without-guardrails.md)
- [Immutable guardrails](./immutable-guardrails.md)

---
source: https://antigravity.google/docs/sandbox
---

# Terminal sandbox in the Antigravity CLI

Enable and configure the OS-level terminal sandbox in the CLI with `settings.json`, `--sandbox`, and `--mode=auto`.

## Signature / Usage

```json
{
    "enableTerminalSandbox": true,
    "toolPermission": "proceed-in-sandbox"
}
```

```bash
# Force the sandbox on for this session
agy --sandbox

# Launch in auto mode (enables the sandbox and automatically evaluates commands that need to run outside it)
agy --mode=auto
```

```json
{
    "permissions": {
        "allow": [
            "command(npm test)",
            "command(git diff)",
            "command(git push)",
            "read_file(/var/log/app)",
            "write_file(/tmp/build-output)"
        ],
        "deny": [
            "command(rm -rf)",
            "command(sudo)",
            "write_file(/home/user/.ssh)"
        ]
    }
}
```

```text
Do you want to proceed?
1. Yes
2. Yes, and always allow in this conversation for commands that start with 'npm test'
3. Yes, and always allow for commands that start with 'npm test' (Persist to settings.json)
4. No
```

```text
🔓 Allow sandbox bypass for command execution?
⚠️ Confirm the command is safe to run outside of the sandbox with full network and disk access.
```

## Options / Props

| Setting / flag | Type / default | Description |
| --- | --- | --- |
| `agentMode` | string, default `"auto"` where available in `v1.5.7+`, otherwise `""` for `default` mode | `"agentMode": "auto"` enables the terminal sandbox automatically so commands run inside the sandbox by default, and automatically evaluates commands that need to run outside so safe, reversible commands run without prompting while risky or irreversible commands pause for approval. |
| `enableTerminalSandbox` | boolean, default `false` | Runs agent commands inside the sandbox. `auto` mode turns it on automatically. |
| `toolPermission` | string, default `"request-review"` | Outside `auto` mode, `"proceed-in-sandbox"` lets sandboxed commands run automatically, while commands that need to run outside the sandbox still prompt for review. |
| `--sandbox` | flag | Turns the sandbox on for the session, overriding `settings.json`. |
| `--mode=auto` | flag | Runs commands inside the sandbox by default and automatically checks commands that need to run outside the sandbox so safe, reversible commands proceed without prompting. |

| Operating System | Technology | Details |
| --- | --- | --- |
| **Linux** | Namespaces | Kernel namespaces isolate the filesystem, hide host processes, and cut off networking. |
| **macOS** | `sandbox-exec` | Seatbelt profiles (SBPL) restrict filesystem access and socket connections. |
| **Windows** | Process security environments | Commands run in an AppContainer inside a process security environment, which restricts filesystem and network access. Requires Windows 11 24H2 or later with the August 2026 update or later. |

## Notes

- Available on: Antigravity CLI. Settings are in `~/.gemini/antigravity-cli/settings.json` or set interactively using `/config`. `auto` mode enables the sandbox automatically; in other modes, including `default`, enable it yourself. `auto` mode is available in `v1.3.5+` on macOS and Linux and `v1.4.4+` on Windows for personal accounts when the sandbox is available.
- The sandbox gives commands write access to your workspace, temporary directories, and common build caches and read access to system directories (such as `/usr` and `/etc` on macOS and Linux); sensitive files and directories (`~/.ssh`, `.env`, `~/.git-credentials`, and user configuration folders) are blocked by default, and network access is limited to approved domains. On macOS and Linux anything not explicitly mounted is invisible; on Windows folders outside your user profile are readable but not writable.
- If the sandbox isn't available (for example, Windows 10, earlier Windows 11 builds, or Linux hosts and some containers that block unprivileged user namespaces), starting in `v1.4.4`: `enableTerminalSandbox` and `--sandbox` have no effect, `proceed-in-sandbox` behaves like `request-review`, `auto` mode isn't offered, and `/config` hides **Sandbox Mode**, `proceed-in-sandbox`, and `auto`. Saved settings aren't changed, so they take effect once the sandbox is available.
- Permissions integration: workspace folders and paths allowed under `write_file` are mounted read-write; paths allowed under `read_file` read-only; denied paths are blocked; everything else is inaccessible (Windows folders outside your user profile stay readable). Use absolute paths (or `*`) for `read_file` and `write_file` rules when the sandbox is enabled. Sandboxed commands have no network access by default; `read_url` domains join the outbound allowlist. A `command` allow rule lets a matching command run without prompting, inside or outside the sandbox (useful for tools such as Docker); business and enterprise accounts use an `unsandboxed` allow rule instead.
- Requests to run a command outside the sandbox (for example, retrying after a sandbox restriction; on Windows including some package installs and commands that connect to servers outside the sandbox): in `auto` mode safe, reversible commands run without prompting while irreversible commands prompt; in other modes they require approval unless a `command` allow rule matches (an `unsandboxed` allow rule for business and enterprise accounts).
- With the example config, `npm test` and `git diff` run inside the sandbox; `git push` runs without prompting even when it needs to run outside; `/var/log/app` is mounted read-only and `/tmp/build-output` read-write; `rm -rf` and `sudo` are blocked on POSIX shells (on Windows PowerShell or Command Prompt, where commands require an exact match, use `regex:` patterns such as `command(regex:rm -rf( .*)?)`).
- Interactive prompts let you approve once or turn the approval into a standing rule. For business and enterprise accounts the sandbox-bypass prompt is shown explicitly, and approving "always allow" records an `unsandboxed(...)` rule; for other accounts it records a `command(...)` rule.
- Distinct from Claude Code (anthropic-claude-code-admin), OpenAI Codex (openai-codex), OpenCode (opencode-usage), and Gemini CLI (google-gemini-cli) sandboxing.
- Source: https://antigravity.google/docs/sandbox (retrieved 2026-12-07)

## Related

- [sandbox.md](./sandbox.md)
- [permissions-cli.md](./permissions-cli.md)
- [settings-cli.md](./settings-cli.md)

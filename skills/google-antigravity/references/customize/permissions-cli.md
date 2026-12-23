---
source: https://antigravity.google/docs/permissions
---

# Antigravity CLI permissions

Fine-grained `allow` / `ask` / `deny` rules in `~/.gemini/antigravity-cli/settings.json`, execution modes, and CLI-specific defaults.

## Signature / Usage

```text
action(target)
```

```json
{
    "permissions": {
        "allow": [
            "command(git)",
            "command(regex:npm run (build|lint|test))",
            "read_file(/var/log/app)",
            "write_file(/tmp/build-output)",
            "read_url(google.com)",
            "mcp(linter/*)"
        ],
        "deny": [
            "command(rm -rf)",
            "command(regex:curl .*)",
            "command(sudo)",
            "read_file(/home/user/.aws)",
            "write_file(/home/user/.ssh)"
        ],
        "ask": ["command(*)", "execute_url(aws.amazon.com)", "mcp(sql/execute_mutation)"]
    }
}
```

## Options / Props

| Action | Target Format | Default Fallback |
| --- | --- | --- |
| **`read_file`** | `read_file(/path)`, `read_file(dir)`, or `read_file(*)` | **Ask** (Auto-allowed in workspace, and outside workspace in `auto` mode in `v1.5.14+`) |
| **`write_file`** | `write_file(/path)` or `write_file(*)` | **Ask** (Auto-allowed in workspace) |
| **`read_url`** | `read_url(domain)` or `read_url(*)` | **Ask** |
| **`execute_url`** | `execute_url(domain)` or `execute_url(*)` | **Ask** |
| **`command`** | `command(prefix)`, `command(regex:pattern)`, or `command(*)` | **Ask** |
| **`unsandboxed`** | `unsandboxed(prefix)`, `unsandboxed(regex:pattern)`, or `unsandboxed(*)` | **Ask** |
| **`mcp`** | `mcp(server/tool)`, `mcp(server/*)`, or `mcp(*)` | **Ask** |

Execution modes (evaluated for operations not covered by an explicit rule):

| Mode | Behavior |
| --- | --- |
| `auto` (`--mode=auto` or `"agentMode": "auto"`; default where available in `v1.5.7+`) | Automatically approves workspace file edits, allows reading files outside your workspace without prompting (`v1.5.14+`), approves safe edits in other VCS repos and non-replacing additions on safe, non-hidden, non-system paths (overwriting non-VCS files, touching hidden/protected paths such as `.git`, `hooks.json`, or `mcp_config.json`, accessing other projects' conversations, or triggering org review policies still asks), and runs terminal commands inside the Terminal sandbox by default. Commands that need to run outside the sandbox are automatically evaluated so safe, reversible commands run without prompting while risky or irreversible commands pause for approval. The status bar shows `auto` and the prompt placeholder reads `Auto mode: edits & safe commands auto-approved (shift+tab to cycle)`. |
| `accept-edits` (`--mode=accept-edits`) | Automatically approves workspace file edits and creations while continuing to evaluate shell commands against your `toolPermission` policy and fine-grained rules. |
| `default` (select `default` in `/config`, or set `agentMode` to `""`) | Prompts for interactive diff review before modifying or creating files, and evaluates shell commands against your `toolPermission` policy (`request-review` by default). |

## Notes

- Available on: Antigravity CLI; the rules also apply to ACP-based IDE integrations (JetBrains IDEs, Android Studio, Zed, and custom `agy acp` clients). Rules live in the global settings file `~/.gemini/antigravity-cli/settings.json` as `deny`, `ask`, and `allow` lists. Precedence: **Deny > Ask > Allow**; your rules always take precedence over the active mode and `toolPermission` policy.
- Matching: `read_file` / `write_file` match absolute paths or paths relative to workspace roots (use absolute paths or `*` in allow and deny rules when the terminal sandbox is enabled); `write_file` implicitly grants `read_file` for the same path; `read_url` matches hostnames and subdomains and ignores URL paths; `execute_url` covers the browser subagent opening a page on a domain and a `read_url` grant doesn't cover it; `command` matches command prefixes word-by-word literally by default on POSIX shells (use the `regex:` prefix for regular expressions, e.g. `command(regex:npm run (build|lint|test))`) and covers the command inside or outside the terminal sandbox; `unsandboxed` is for business and enterprise accounts only (other accounts ignore `unsandboxed` rules and show a warning; use `command` instead). The global wildcard `*` matches all targets within the action namespace. Implicit rules: write implies read; denying read implies denying write. Windows paths are normalized (drive letters stripped, backslashes converted).
- POSIX shells: prefix allow rules require a full-line exact match whenever a command sets or exports execution-hijacking environment variables (such as `PATH`, `HOME`, `LD_*`, `DYLD_*`, `BASH_ENV`, `GIT_CONFIG*`, `GIT_SSH_COMMAND`, `GIT_EXTERNAL_DIFF`, `NODE_OPTIONS`, `PYTHONPATH`, or `LESSOPEN`) directly or through wrappers such as `env`; benign variable assignments still prefix-match.
- Windows shells (`PowerShell`, `pwsh`, Command Prompt): all commands require a full-line exact match by default (`v1.5.8+`); to match a command and its subcommands use `regex:` across the full line (for example, `command(regex:git( .*)?)`).
- Defaults when nothing matches: workspaces are auto-allowed (edits approved without interactive diff prompts in `auto` and `accept-edits` modes); in `auto` mode commands run in the sandbox without prompting; `read_url` and `execute_url` default to Ask; other unconfigured actions (`mcp` tools, non-workspace file writes and, outside `auto` mode in `v1.5.14+`, non-workspace reads, and commands outside `auto` mode) default to Ask, subject to your active execution mode and `toolPermission` setting.
- `toolPermission` overrides: `strict` and `always-proceed` (`--dangerously-skip-permissions`) take precedence over `auto` mode. Outside `auto` mode, `proceed-in-sandbox` runs sandboxed commands without prompting and asks before commands outside the sandbox; starting in `v1.4.4`, if the sandbox isn't available, `proceed-in-sandbox` behaves like `request-review`.
- Since `v1.5.7` the CLI starts in `auto` mode where available and in `default` mode (`request-review`) otherwise, unless you choose another mode. `auto` mode is available when the terminal sandbox is available: `v1.3.5+` on macOS and Linux and `v1.4.4+` on Windows for individual accounts, and `v1.5.6+` for Google Cloud project pay-as-you-go. It isn't available on organization-managed Google Workspace or Gemini Enterprise accounts yet.
- Interactive prompts: before confirming **Allow** for file, URL, or MCP permissions you can edit the target string to expand scope; scope editing isn't supported for terminal commands.
- Manage rules interactively with the `/permissions` command (see the CLI references) and switch modes with Shift + Tab, `--mode`, or `/config`.
- Distinct from Claude Code (anthropic-claude-code-admin), OpenAI Codex approvals (openai-codex), OpenCode permissions (opencode-usage), and Gemini CLI policies (google-gemini-cli).
- Source: https://antigravity.google/docs/permissions (retrieved 2026-12-23)

## Related

- [permissions.md](./permissions.md)
- [sandbox-cli.md](./sandbox-cli.md)
- [settings-cli.md](./settings-cli.md)
- [../cli/modes.md](../cli/modes.md)

---
source: https://antigravity.google/docs/permissions
---

# Agent permissions (Antigravity App, updated permission settings)

A unified fine-grained permission engine that evaluates sensitive tool operations across Deny, Ask, and Allow access lists, plus permission presets.

## Signature / Usage

Allow list (runs without prompting):

```text
command(git)                             # Standard git commands
command(regex:npm run (build|lint|test)) # Allow safe npm scripts using regex
command(git push)                        # Allow git push, inside or outside the sandbox
read_file(/var/log/app)                  # Read external log paths
write_file(/tmp/build-output)            # Write to external build directory
read_url(google.com)                     # Fetch Google subdomains
mcp(linter/*)                            # Run linter MCP tools
```

Deny list (permanently blocked):

```text
command(rm -rf)                    # Block destructive deletions
command(regex:curl .*)             # Block unvetted curl downloads
command(sudo)                      # Block sudo privileges
read_file(/home/user/.aws)         # Block AWS credentials
write_file(/home/user/.ssh)        # Safeguard SSH keys
```

Ask list (pause for confirmation):

```text
command(*)                         # Prompt all commands
execute_url(aws.amazon.com)        # Prompt before opening AWS pages
mcp(sql/execute_mutation)          # Prompt modifying SQL queries
```

## Options / Props

Permission presets:

| Preset | Terminal sandbox | Terminal Commands | File Access | MCP & Web |
| --- | --- | --- | --- | --- |
| **Request Review** _(default)_ | Enabled when available | Allowed in sandbox; ask outside _(every command asks if no sandbox)_ | Workspace + temp dirs _(workspace only if no sandbox)_ | Ask |
| **Auto** | Enabled | Allowed in sandbox; checked automatically outside | Workspace, temp dirs, safe VCS repos, and non-replacing additions | Ask |
| **Turbo** | Disabled | Allowed (unrestricted) | Full filesystem | Allowed |

Supported actions:

| Action | Target Format | Default Fallback |
| --- | --- | --- |
| `read_file` | `read_file(/path)`, `read_file(dir)`, or `read_file(*)` | **Ask** (Allowed in workspace) |
| `write_file` | `write_file(/path)` or `write_file(*)` | **Ask** (Allowed in workspace) |
| `read_url` | `read_url(domain)` or `read_url(*)` | **Ask** |
| `execute_url` | `execute_url(domain)` or `execute_url(*)` | **Ask** |
| `download_url` | `download_url(domain)` or `download_url(*)` | **Ask** |
| `command` | `command(prefix)`, `command(regex:pattern)`, or `command(*)` | **Ask** (Allowed in sandbox under Request Review and Auto when the sandbox is available) |
| `mcp` | `mcp(server/tool)`, `mcp(server/*)`, or `mcp(*)` | **Ask** |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web, IDE extensions (VS Code, Visual Studio, Eclipse, JetBrains, Android Studio, Zed), Antigravity IDE. This page covers the Antigravity App; the CLI is in permissions-cli.md and the previous settings used by business and enterprise accounts are in permissions-previous.md.
- Every sensitive operation is a permission resource formatted as `action(target)`. Precedence: **Deny > Ask > Allow**. For example, `command(*)` in Ask and `command(git)` in Allow means the Ask rule prompts before every command. Explicit rules always take precedence over presets and defaults (an Ask rule such as `command(rm)` prompts even when the command would otherwise run without prompting in the sandbox).
- **Request Review** _(default)_: Runs commands inside the isolated Terminal sandbox (workspace and temp directories, **no network access**), and asks before commands that need network or host access unless covered by a `command(...)` allow rule. Without a sandbox (_“Every command requires approval.”_), every terminal command asks.
- **Auto** (_“Automatically decide if commands run.”_): Runs commands in the sandbox by default and auto-evaluates commands outside it so safe, reversible ones proceed while risky or irreversible ones ask. Outside your project, it also approves safe edits in other VCS repos and non-replacing additions (new files, appends, pure insertions) on safe, non-hidden, non-system paths; overwriting non-VCS files or editing hidden/system/config paths (`.git`, `.vscode`, `hooks.json`, `mcp_config.json`) still asks.
- **Consolidated default (`v2.39.0+`)**: The separate **Default** and **Request Review** presets are merged into **Request Review** (earlier builds labeled the sandboxed preset **Default**).
- **Auto availability**: Requires the Terminal sandbox—available in `v2.23.0+` (macOS/Linux) and `v2.26.0+` (Windows) for personal accounts, `v2.30.0+` for Google Cloud pay-as-you-go, and `v2.37.0+` when enabled in Gemini Admin Console (shown as **Auto (Preview)** in `v2.29.0` and earlier). Gemini Enterprise accounts managed in the Google Cloud console configure individual file, terminal, and sandbox settings instead of bundled presets (no **Auto**).
- Change the preset: for all projects under **Settings** > **Permissions** > **Permission Preset** (**This Computer** if remote agents are available); per project under **Settings** > **Projects** (new projects default to **Inherit Global**); from the permissions picker in the message box in `v2.23.0+` (applies to the active conversation, or the next conversation started from the home screen, without changing your global or project default; select the preset marked **From settings** to return to the configured default).
- Matching: `read_file` / `write_file` match absolute paths or paths relative to workspace roots (use absolute paths or `*` in allow and deny rules when the terminal sandbox is enabled), grant recursive access, and `read_file(*)` matches all files. `write_file` implicitly grants `read_file` for the same target. `read_url` matches hostnames and subdomains (`google.com` covers `mail.google.com`) and ignores URL paths. `execute_url` covers the browser subagent opening or redirecting to a page; it isolates `localhost` by `:port` and requires explicit rules for sensitive Google subdomains (such as `mail.google.com`, `docs.google.com`, `drive.google.com`, and `console.cloud.google.com`); a `read_url` grant doesn't cover it. `download_url` covers the built-in browser agent downloading files (configurable under **Browser Actuation Rules** in `v2.30.0+`, interactive prompts in `v2.31.0+`; `data:` and `blob:` downloads always ask once and executable or active-markup file types are blocked). `command` matches by exact word or token prefix literally by default on POSIX shells; start the target with `regex:` for regular expressions (each whitespace-separated token is an anchored regular expression `^(?:pattern)$`, for example `command(regex:npm run (build.*))`); it covers execution inside and outside the sandbox. `mcp` matches exact MCP tools or all tools on a server.
- The global wildcard `*` (such as `read_file(*)`, `command(*)`, `mcp(*)`) matches all targets in that action namespace.
- Exact match required: commands on POSIX shells that set or export execution-hijacking environment variables (such as `PATH`, `HOME`, `LD_*`, `DYLD_*`, `BASH_ENV`, `GIT_CONFIG*`, `GIT_SSH_COMMAND`, `GIT_EXTERNAL_DIFF`, `NODE_OPTIONS`, `PYTHONPATH`, or `LESSOPEN`) directly or through wrappers such as `env`, and shell constructs that can hide arbitrary execution (command or process substitution `$(...)`, backticks, `<(...)`, arithmetic `$((...))`, brace expansion `{a,b}`, non-literal command names, network or file descriptor redirections, and developer-tool flags that execute subcommands such as `git -c core.pager=<cmd>` or `tar --to-command`) disable prefix matching for the entire command line; all commands in Windows shells (`PowerShell`, `pwsh`, Command Prompt) also require an exact match (`v2.33.0+`). The command then runs without prompting only if a rule matches the full line character-for-character (or across the full raw line for `regex:` rules, such as `command(regex:git( .*)?)`), otherwise it falls back to **Ask**. Pipelines, `&&`/`||`/`;` chains, quoted literals, plain `$VAR` arguments, simple file redirects, and transparent wrappers (`timeout`, `nohup`, `nice`, `env` without hijacking vars) still prefix-match; with `command(git)` allowed, `git status && git log` runs without prompting while `git log $(whoami)` prompts.
- `read_url` and `execute_url` are checked for web page reading, the browser subagent (which checks `execute_url` and `download_url`, not `read_url`; every file upload requires one-time approval, even in **Turbo**), and terminal sandboxing (domains granted under `read_url` are compiled into the sandbox's outbound network allowlist).
- Windows paths are normalized before rule evaluation (drive letters such as `C:` are stripped and backslashes become forward slashes).
- Implicit rules: allowing `write_file` on a path grants `read_file` on it; denying `read_file` on a path blocks `write_file` on it.
- Interactive prompts: before clicking **Allow** for file, URL, or MCP permissions, you can edit the target string in the prompt card to broaden scope (for example, `/project/file.txt` to `/project`); the expanded grant applies for the remainder of the turn. Scope editing isn't supported for terminal commands.
- Sandbox integration: `read_file` grants populate the sandbox's read-only filesystem allowlist, `write_file` grants the read-write allowlist, and `read_url` domains define outbound network policy.
- Defaults when nothing matches: under **Request Review**, commands run in the sandbox when available and ask outside it (or ask for every command without a sandbox); under **Auto**, safe commands outside the sandbox run without prompting; workspace files are read and written without prompting while non-workspace files require approval, except under **Auto**, which approves safe edits in other VCS repos and non-replacing additions on safe, non-hidden, non-system paths; `read_url` / `execute_url` default to Ask; unconfigured MCP tool calls prompt for approval.
- Marketplace plugin upgrades re-prompt for setup or permission review only if the updated version adds or modifies `hooks.json`, declares additional MCP server environment variables, or changes declared sidecar permissions (arguments, argument types or defaults, workspaces, or access grants).
- Pinned trusted CLIs (personal Google Accounts; macOS, Linux, and Windows with the terminal sandbox enabled): authenticated plugins, including Google Workspace plugins, run their pinned, digest-verified CLIs as **trusted CLIs**, each in its own isolated sandbox with access only to that plugin's credentials, while the main terminal sandbox is denied direct access to those credentials and provider domains. If a pinned binary is missing or fails its digest check, Antigravity withholds its credentials and hosts. Granular permission rules control the operations these trusted CLIs perform.
- Antigravity Mobile enforces the same permission boundaries as Remote Agents or the paired Remote Control workstation: choose **Request Review** / **Request review** or **Turbo** (plus **Auto** on paired Remote Control hosts where sandboxed Auto is supported) per conversation in the composer, or set the default **Remote** preset under **Settings** > **Permissions** (new **Remote** conversations default to **Turbo**).
- Remote Agents use separate global permission settings (**Settings** > **Permissions** > **Remote**, or `/config` > **Remote Agent** in the CLI), default to **Always proceed (Turbo)**, and don't support the **Auto** preset yet.
- Antigravity's permission rules are distinct from Claude Code permissions (anthropic-claude-code-admin), OpenAI Codex approvals and sandbox (openai-codex), OpenCode permissions (opencode-usage), and Gemini CLI policies (google-gemini-cli).
- Source: https://antigravity.google/docs/permissions (retrieved 2026-12-26); the previous permission settings on that page are covered in permissions-previous.md

## Related

- [permissions-previous.md](./permissions-previous.md)
- [permissions-cli.md](./permissions-cli.md)
- [sandbox.md](./sandbox.md)
- [mcp.md](./mcp.md)

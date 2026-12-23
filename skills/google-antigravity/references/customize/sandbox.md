---
source: https://antigravity.google/docs/sandbox
---

# Terminal sandbox (Antigravity App, updated permission settings)

The terminal sandbox isolates agent shell commands inside OS-level container boundaries; its use is controlled by the permission preset.

## Signature / Usage

```text
command(git push)
command(regex:docker compose .*)
```

## Options / Props

| Operating System | Technology | Details |
| --- | --- | --- |
| **Linux** | Namespaces | Kernel namespaces isolate the filesystem, hide host processes, and cut off networking. |
| **macOS** | `sandbox-exec` | Seatbelt profiles (SBPL) restrict filesystem access and socket connections. |
| **Windows** | Process security environments | Commands run in an AppContainer inside a process security environment, which restricts filesystem and network access. Requires Windows 11 24H2 or later with the August 2026 update or later. |

| Preset | Sandbox | Commands |
| --- | --- | --- |
| **Request Review** _(default)_ | On when available | Allowed in sandbox; ask outside (always ask if no sandbox) |
| **Auto** | On | Allowed in sandbox; safe, reversible commands allowed outside |
| **Turbo** | Off | Allowed without prompting, unrestricted |

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Eclipse), Antigravity IDE. This page covers the App's updated permission settings; business and enterprise accounts use sandbox-previous.md; the CLI is in sandbox-cli.md.
- The sandbox is enabled by default. Sandboxed commands can write to project folders, temporary directories, and common build caches, and read system directories (such as `/usr` and `/etc` on macOS and Linux). Sensitive files and directories (`~/.ssh`, `.env`, `~/.git-credentials`, and user configuration folders such as `~/.config` or `XDG_CONFIG_HOME`, `~/Library/Application Support` on macOS, and `AppData\Roaming` on Windows, outside built-in developer toolchains such as Git, Go, npm, and Python) are blocked by default, and network access is limited to domains you've approved. On macOS and Linux anything not explicitly mounted is invisible; on Windows folders outside your user profile are readable but not writable, and other files in your user profile and other users' profiles stay hidden. There are no virtual machines or Docker images to manage and no startup delay.
- Change the preset under **Settings** > **Permissions** > **Permission Preset** (**This Computer** if remote agents are available), per project under **Settings** > **Projects**, or from the message box (`v2.23.0+`; applies to the active conversation, or the next conversation started from the home screen, without changing your global or project default—select the preset marked **From settings** to return). From `v2.39.0`, **Default** and **Request Review** are merged into **Request Review**, which is selected by default. **Auto** (shown as **Auto (Preview)** in version 2.29.0 and earlier) is available in `v2.23.0+` on macOS and Linux and `v2.26.0+` on Windows when the sandbox is available, and this page says it isn't available on business or enterprise accounts, including Antigravity in Gemini Enterprise; the permissions page (https://antigravity.google/docs/permissions) instead lists `v2.30.0+` for Google Cloud pay-as-you-go and `v2.37.0+` when enabled in Gemini Admin Console (see permissions.md).
- Unsandboxed commands: some commands (for example, those needing network access or talking to system services) can't work inside the sandbox; the agent can request to run them outside, where they run on your host with full privileges. **Request Review**: requests always pause for approval unless covered by a `command` allow or deny rule. **Auto**: safe, reversible commands run without prompting, risky or irreversible commands pause (unless covered by a `command` rule). To let a command run without prompting inside or outside the sandbox, add a `command` allow rule.
- Permissions integration: project folders are mounted read-write; paths allowed under `read_file` are mounted read-only and paths allowed under `write_file` read-write, on top of the default system mounts (use absolute paths or `*` for these rules when the sandbox is enabled); everything else is inaccessible except that on Windows folders outside your user profile stay readable. Sandboxed commands have no network access by default; domains allowed under `read_url` are added to the outbound allowlist.
- Distinct from Claude Code sandboxing (anthropic-claude-code-admin), OpenAI Codex sandbox (openai-codex), OpenCode (opencode-usage), and Gemini CLI sandboxing (google-gemini-cli).
- Source: https://antigravity.google/docs/sandbox (retrieved 2026-12-23)

## Related

- [sandbox-previous.md](./sandbox-previous.md)
- [sandbox-cli.md](./sandbox-cli.md)
- [permissions.md](./permissions.md)

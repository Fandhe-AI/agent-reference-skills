---
source: https://antigravity.google/docs/agent-settings
---

# Agent settings

Configure how the Antigravity agent executes terminal commands, modifies files, and uses the terminal sandbox across the desktop application and CLI.

## Signature / Usage

Configure agent execution settings in `~/.gemini/antigravity-cli/settings.json` (for example, to approve workspace edits automatically while prompting before shell commands):

```json
{
    "agentMode": "accept-edits"
}
```

In the Antigravity CLI the same settings are reachable through `/config` (`/settings`), `~/.gemini/antigravity-cli/settings.json`, or command-line flags. In the Antigravity App, change the permission preset in **Settings** > **Permissions** > **Permission Preset**.

## Options / Props

### Antigravity App: permission presets

A permission preset controls how agent actions (terminal commands, file access, MCP tools, and web page reads) are approved.

- **Request Review** _(default)_: When the Terminal sandbox is available (_“Run commands in sandbox; ask before sensitive operations.”_), commands run without prompting inside the sandbox, running outside the sandbox requires approval, and the agent can read and write the workspace and temp directories (asking before anything else). When the terminal sandbox isn’t available (_“Every command requires approval.”_), the sandbox is off, every terminal command requires approval, and file access is limited to the workspace without asking.
- **Auto** (_“Automatically decide if commands run.”_): Commands run without prompting inside the Terminal sandbox, and the agent can read and write workspace and temporary directories without asking. When a command needs to run outside the sandbox, Antigravity automatically evaluates it so safe, reversible commands proceed without prompting while risky or irreversible actions still pause for your approval. For file edits outside your project, **Auto** also automatically approves safe edits inside other version-controlled repositories and non-replacing additions on safe, non-hidden, non-system paths, while other outside-workspace writes still prompt for approval.
- **Turbo** (_“Run all commands without restrictions.”_): All commands run without prompting with no isolation or restrictions, and the agent has full read and write access to your filesystem.

### Antigravity CLI: execution and permission settings

| Setting (key / flag) | Values | Description |
| --- | --- | --- |
| Agent Mode (`agentMode` / `--mode`) | `default`, `auto`, `accept-edits`, `plan` | Session execution mode; cycle during a session with Shift + Tab. |
| Tool Permission (`toolPermission`) | `request-review`, `proceed-in-sandbox`, `strict`, `always-proceed` | Baseline authorization policy for tools outside `auto` mode (and for `strict` and `always-proceed` overrides). |
| Sandbox Mode (`enableTerminalSandbox` / `--sandbox`) | boolean | Restricts agent shell commands to an OS-level container boundary (enabled automatically in `auto` mode; `false` by default in other modes). |
| Non-Workspace Access (`allowNonWorkspaceAccess`) | boolean | Whether the agent can read and write files outside your active workspace directories (`false` by default). |

`agentMode` values:

| Value | Behavior |
| --- | --- |
| `default` | Select `default` in `/config`, or set `agentMode` to `""` in `settings.json`. Prompts for interactive diff review before modifying or creating files, and follows `toolPermission` for commands. |
| `auto` | The default since `v1.5.7` where `auto` mode is available. Automatically approves workspace file edits, allows reading files outside the workspace without prompting (`v1.5.14+`), automatically approves safe outside-workspace edits inside other version-controlled repositories and non-replacing additions on safe, non-hidden, non-system paths (while other outside-workspace writes still prompt), runs terminal commands inside the Terminal sandbox by default, and automatically evaluates commands that need to run outside the sandbox so safe, reversible commands run without prompting while risky or irreversible commands pause for approval. When active, the bottom-right status bar shows `auto` and the prompt input displays `Auto mode: edits & safe commands auto-approved (shift+tab to cycle)`. |
| `accept-edits` | Automatically approves workspace file edits and creations while continuing to follow `toolPermission` for commands. |
| `plan` | Analyzes the codebase and outlines a plan before making edits. |

`toolPermission` values:

| Value | Behavior |
| --- | --- |
| `request-review` | Default `toolPermission` value. Prompts for approval before running write, shell, or web tools. |
| `proceed-in-sandbox` | Automatically runs sandboxed terminal commands and prompts when commands need to run outside the sandbox. |
| `strict` | Prompts before all non-read tool calls (overrides `auto` mode). |
| `always-proceed` | Runs all tools without prompting (overrides `auto` mode; also activated by `--dangerously-skip-permissions`). |

## Notes

- Caution: `always-proceed` runs all tools without prompting; use it only in a sandboxed or disposable environment.
- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- Your configured allow, deny, and ask permission rules are layered on top of the preset and always take precedence.
- Starting in `v2.39.0`, the separate **Default** and **Request Review** presets are consolidated into **Request Review**, which is selected by default (in `v2.38.0` and earlier, the sandboxed option was labeled **Default** alongside an unsandboxed **Request Review** option). **Auto** (shown as **Auto (Preview)** in version 2.29.0 and earlier) is available when the Terminal sandbox is available (`v2.23.0+` on macOS and Linux and `v2.26.0+` on Windows for individual accounts; `v2.30.0+` for Google Cloud project pay-as-you-go; and `v2.37.0+` for organizations whose Gemini Admin Console **Permission preset** allows **Auto** or **Turbo**). Gemini Enterprise accounts managed through **Settings > AI developer tools** in the Google Cloud console show the individual file, terminal, and sandbox settings below instead of a bundled preset (and don’t include **Auto**).
- CLI `auto` mode is available in `v1.3.5+` on macOS and Linux and `v1.4.4+` on Windows for individual accounts, and in `v1.5.6+` for Google Cloud project pay-as-you-go; it isn't available on organization-managed Google Workspace or Gemini Enterprise accounts yet. Starting in `v1.4.4`, if the terminal sandbox isn't available on your machine, `auto` and `proceed-in-sandbox` aren't offered, and Sandbox Mode has no effect.
- In the CLI, non-workspace access: in `auto` mode in `v1.5.14+`, reading outside-workspace files, safe edits in other version-controlled repositories, and non-replacing additions on safe, non-hidden, non-system paths are already allowed, while other outside-workspace writes still require `allowNonWorkspaceAccess` or a `write_file` allow rule.
- Antigravity permissions, terminal sandbox, and `--dangerously-skip-permissions` here belong to Google Antigravity, which is a separate product from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).

### Antigravity Mobile

Antigravity Mobile enforces the same permission boundaries as Remote Agents or your paired Remote Control workstation and surfaces pending decisions as approval cards and **Needs you** push notifications. Choose **Request Review** (iOS and iPadOS) / **Request review** (Android) or **Turbo**, plus **Auto** on paired Remote Control hosts where sandboxed Auto is supported, per conversation in the mobile composer, or set the default **Remote** preset under **Settings** > **Permissions** (new **Remote** conversations default to **Turbo**).

Permission rule actions (including `download_url`), exact-match command rules, and plugin permissions and trusted CLIs are covered in permissions.md and on the source page.

### Change your permission preset (Antigravity App)

- For all projects: **Settings** > **Permissions** > **Permission Preset** (**This Computer** if remote agents are available to you).
- For a single project: override the global preset under **Settings** > **Projects**. Projects default to **Inherit Global**, which follows your global preset.
- From the message box (`v2.23.0+`): choose a preset from the permissions picker. It applies to the active conversation (or the next conversation started from the home screen) without changing your global or project default. To return the conversation to your configured default, select the preset marked **From settings**.

### Previous permission settings (Antigravity App)

Gemini Enterprise accounts managed through **Settings > AI developer tools** in the Google Cloud console (as well as earlier client versions) show these three individual controls instead of a bundled **Permission Preset**.

| Setting | Options |
| --- | --- |
| Terminal command auto execution | **Require Review**: the agent never executes terminal commands without prompting (except those explicitly added to your configurable Allow list). **Proceed in Sandbox**: commands run without prompting inside the Terminal sandbox; commands that need to run outside it still require review. **Always Proceed**: the agent executes commands without prompting (except those explicitly added to your configurable Deny list). |
| Agent non-workspace file access | Allows the agent to view and edit files outside of the active project folders. By default, the agent only has access to the folders inside your project and the application's local app data directory `~/.gemini/antigravity/` (which contains artifacts, knowledge items, and more). Enforcing this boundary protects your local sensitive data; enable non-workspace access with caution. |
| Terminal sandbox mode | When enabled, shell commands execute inside the sandbox without access to sensitive system paths or unauthorized networks. Configure globally in application preferences or override per project. |

- Source: https://antigravity.google/docs/agent-settings (retrieved 2026-12-26)

## Related

- [artifact-review.md](./artifact-review.md)
- [projects.md](./projects.md)
- Antigravity docs (plain text, other scopes): Choose an execution mode (https://antigravity.google/docs/cli/modes), Settings (https://antigravity.google/docs/settings), Agent permissions (https://antigravity.google/docs/permissions), Terminal sandbox (https://antigravity.google/docs/sandbox)

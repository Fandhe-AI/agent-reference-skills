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

In the Antigravity CLI the same settings are reachable through `/config` (`/settings`), `~/.gemini/antigravity-cli/settings.json`, or command-line flags. In the Antigravity App, change the permission preset in **Settings** > **General** > **Global Permissions** > **Permission Preset**.

## Options / Props

### Antigravity App: permission presets

A permission preset controls how agent actions (terminal commands, file access, MCP tools, and web page reads) are approved.

| Preset | Description |
| --- | --- |
| **Request Review** | "Every command requires approval." The sandbox is off and every terminal command requires approval. The agent can read and write the workspace, and needs approval for anything else. |
| **Default** (default) | "Ask before sensitive operations." Commands run without prompting inside the Terminal sandbox; running outside the sandbox requires approval. The agent can read and write the workspace and temp directories, and needs approval for anything else. |
| **Auto** | "Automatically decide if commands run." Commands run without prompting inside the Terminal sandbox, and the agent can read and write workspace and temporary directories without asking. When a command needs to run outside the sandbox, Antigravity automatically evaluates it so safe, reversible commands proceed without prompting while risky or irreversible actions still pause for your approval. |
| **Turbo** | "Run all commands without restrictions." All commands run without prompting with no isolation or restrictions, and the agent has full read and write access to your filesystem. |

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
| `auto` | The default since `v1.5.7` where `auto` mode is available. Automatically approves workspace file edits, allows reading files outside the workspace without prompting (`v1.5.14+`; outside-workspace writes still prompt), runs terminal commands inside the Terminal sandbox by default, and automatically evaluates commands that need to run outside the sandbox so safe, reversible commands run without prompting while risky or irreversible commands pause for approval. When active, the bottom-right status bar shows `auto` and the prompt input displays `Auto mode: edits & safe commands auto-approved (shift+tab to cycle)`. |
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
- **Default** is selected by default (**Request Review** if the Terminal sandbox isn't available). **Auto** (shown as **Auto (Preview)** in version 2.29.0 and earlier) is available in `v2.23.0+` on macOS and Linux and `v2.26.0+` on Windows when the sandbox is available. It isn't currently available for business or enterprise accounts, including Antigravity in Gemini Enterprise.
- CLI `auto` mode is available in `v1.3.5+` on macOS and Linux and `v1.4.4+` on Windows, except for business and enterprise accounts. Starting in `v1.4.4`, if the terminal sandbox isn't available on your machine, `auto` and `proceed-in-sandbox` aren't offered, and Sandbox Mode has no effect.
- In the CLI, non-workspace access: in `auto` mode in `v1.5.14+`, reading outside-workspace files is already allowed while creating or editing them still requires `allowNonWorkspaceAccess` or a `write_file` allow rule.
- Antigravity permissions, terminal sandbox, and `--dangerously-skip-permissions` here belong to Google Antigravity, which is a separate product from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).

### Change your permission preset (Antigravity App)

- For all projects: **Settings** > **General** > **Global Permissions** > **Permission Preset** (**Permissions** > **This Computer** if remote agents are available to you).
- For a single project: override the global preset under **Settings** > **Projects**. Projects default to **Inherit Global**, which follows your global preset.
- From the message box (`v2.23.0+`): choose a preset from the permissions picker. The picker changes your global preset, or the project's preset if the project overrides it. To remove a project override, choose **Use Global Settings**.

### Previous permission settings (Antigravity App)

Business and enterprise accounts use these settings instead of the permission presets above.

| Setting | Options |
| --- | --- |
| Terminal command auto execution | **Require Review**: the agent never executes terminal commands without prompting (except those explicitly added to your configurable Allow list). **Proceed in Sandbox**: commands run without prompting inside the Terminal sandbox; commands that need to run outside it still require review. **Always Proceed**: the agent executes commands without prompting (except those explicitly added to your configurable Deny list). |
| Agent non-workspace file access | Allows the agent to view and edit files outside of the active project folders. By default, the agent only has access to the folders inside your project and the application's local app data directory `~/.gemini/antigravity/` (which contains artifacts, knowledge items, and more). Enforcing this boundary protects your local sensitive data; enable non-workspace access with caution. |
| Terminal sandbox mode | When enabled, shell commands execute inside the sandbox without access to sensitive system paths or unauthorized networks. Configure globally in application preferences or override per project. |

- Source: https://antigravity.google/docs/agent-settings (retrieved 2026-12-07)

## Related

- [artifact-review.md](./artifact-review.md)
- [projects.md](./projects.md)
- Antigravity docs (plain text, other scopes): Choose an execution mode (https://antigravity.google/docs/cli/modes), Settings (https://antigravity.google/docs/settings), Agent permissions (https://antigravity.google/docs/permissions), Terminal sandbox (https://antigravity.google/docs/sandbox)

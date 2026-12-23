---
source: https://antigravity.google/docs/remote-agents#current-limitations
---

# Remote Agents: permissions, limitations, and troubleshooting

Remote Agents use their own permission settings, separate from your local machine, and some CLI features aren't available in `--remote-agent` sessions yet.

## Signature / Usage

Run `/permissions` in a `--remote-agent` session to manage your remote allow, deny, and ask rules:

```text
/permissions
```

## Options / Props

| Permission preset | Behavior |
| --- | --- |
| **Request Review** | "Run commands in sandbox; ask before sensitive operations." Runs commands in the cloud sandbox and asks for confirmation before sensitive operations. |
| **Always proceed (Turbo)** _(default)_ | "Run all commands without restrictions." Runs all commands without asking. |

In a `--remote-agent` CLI session, `/config` splits settings into two tabs (press Tab to switch):

| Tab | Contents |
| --- | --- |
| **TUI** | Your local CLI interface settings (hides **Agent Mode**, **Tool Permission**, **Artifact Review**, **Sandbox Mode**, and **Non-Workspace Access**, which are managed by your remote settings). |
| **Remote Agent** | **Agent Mode** (`default`, `accept-edits`, or `plan`; CLI `1.5.14+`; also Shift + Tab or `--mode`), **Permission Preset** (`proceed-in-sandbox` or `always-proceed (turbo)` in CLI `1.5.24+`; earlier CLI versions listed `default`, `request review`, and `always-proceed (turbo)`), **Plan Review Policy** (`always ask` or `always proceed`). |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web.
- Remote permissions are Antigravity's own preset system, separate from Claude Code permissions (anthropic-claude-code-admin), OpenAI Codex approvals (openai-codex), and OpenCode permissions (opencode-usage).
- In the App's **Remote** dropdown the sandboxed preset still appears as **Default** until the labels finish syncing; selecting **Request review** there resolves to the same preset.
- Antigravity App: open **Settings** > **Permissions** to configure **Remote** permissions separately from **This computer** (on antigravity.google.com, **Settings** > **Permissions**). Override the preset for an individual remote conversation from the conversation composer without changing your global default.
- Antigravity Mobile: open **Settings > Permissions** to set the default preset for new **Remote** conversations (**Request Review** or **Turbo**; defaults to **Turbo**), or override it per conversation in the composer.
- Antigravity CLI: remote agent sessions use your local CLI settings from `settings.json` (such as color scheme, verbosity, and editor mode), except for permissions and execution mode, which come from your remote settings.

### Current limitations

- The **Auto** permission preset (and `auto` execution mode in the CLI) isn't available on Remote Agents yet.
- Not available in `--remote-agent` CLI sessions yet: print mode (`--print`) and `--conversation-path`; `GEMINI_API_KEY` authentication (Google Account sign-in is required); `/diff`, `/fork`, `/rewind`, and `/btw`; live voice mode (`/voice live`; voice dictation with `/voice`, `/voice dictate`, and `/record` is supported); sending messages to subagents with `@` (referencing files in the cloud environment with `@` and past remote conversations with `@conversation:` is supported); MCP servers, plugins, and agent skills installed only on your local machine (repository `AGENTS.md`, `GEMINI.md`, `.agents/skills`, and uploaded personal skills are supported).
- If you run an unsupported slash command, the CLI reports that it isn't available in remote agent sessions.

### Troubleshooting

- Remote Agents option missing or conversations won't start: verify your account, plan, and client version meet the availability requirements in remote-agents.md (all personal Google Account plans are eligible). For work accounts, confirm **Hosted remote agents** is enabled in Gemini Admin Console and pay-as-you-go is active. In the CLI, run `/help`, then sign out (`/logout`) and back in to refresh permissions (CLI `1.5.4+` warns automatically).
- `Project Not Found` warning (CLI): no project matches the name or ID passed to `--project`, so the CLI falls back to this machine's default CLI project. Run `/projects` to list your projects.
- `is a local conversation` warning (CLI): the ID passed to `--conversation` belongs to a local conversation. Launch `agy` without `--remote-agent` to resume it.
- `@` suggests sending a message first (CLI): a remote environment starts with the first message. After you send one message, `@` suggests files from the cloud environment.
- `Not available in remote agent sessions.` (CLI): the command isn't supported in `--remote-agent` sessions yet.
- The official limitations list still names `/diff` and `/rewind`, while the CLI GitHub Releases notes add them to `--remote-agent` sessions (`/rewind` in `v1.6.2`, `/diff` in `v1.6.3`; see the CLI changelog).
- Source: https://antigravity.google/docs/remote-agents (retrieved 2026-12-23)

## Related

- [remote-agents.md](./remote-agents.md)
- [remote-agents-environment.md](./remote-agents-environment.md)
- [agent-settings.md](./agent-settings.md)
- Antigravity docs (plain text, other scopes): Settings CLI tab (https://antigravity.google/docs/settings?tab=cli), Permissions and security (https://antigravity.google/docs/permissions)

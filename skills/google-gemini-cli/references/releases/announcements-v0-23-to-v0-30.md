---
source: https://geminicli.com/docs/changelogs/
---

# Announcements v0.23.0 - v0.30.0 (2026-01-07 to 2026-02-25)

Release announcements for v0.23.0 - v0.30.0: Agent Skills, hooks indicators, default folder trust change, Plan Mode, Gemini 3 default, SDK package, `--policy` flag, deprecation of `--allowed-tools`.

## Signature / Usage

Shell commands cited in these announcements:

```bash
npm install -g @google/gemini-cli@preview
npx gemini-wrapped
```

Slash commands introduced in these announcements, typed in the interactive session:

```text
/logout
/agents refresh
/skills reload
/plan
/rewind
```

## Notes

PR/author citations from the source are omitted below; bullet text is taken from the source.

### v0.23.0 - 2026-01-07

- **Experimental Agent Skills Support in Preview:** Gemini CLI now supports Agent Skills (https://agentskills.io/home) in preview builds. Install Preview: `npm install -g @google/gemini-cli@preview`; enable in `/settings`; docs: https://geminicli.com/docs/cli/skills/
- **Gemini CLI wrapped:** Run `npx gemini-wrapped` to visualize your usage stats, top models, languages, and more.
- **Windows clipboard image support:** Windows users can now paste images directly from their clipboard into the CLI using `Alt`+`V`.
- **Terminal background color detection:** Automatically optimizes your terminal's background color to select compatible themes and provide accessibility warnings.
- **Session logout:** Use the new `/logout` command to instantly clear credentials and reset your authentication state for seamless account switching.

### v0.24.0 - 2026-01-14

- **Agent Skills:** initial documentation and tutorials, alongside enhanced support for remote agents.
- **Improved UI/UX:** visual indicators for hook execution, a more refined display for settings, and the ability to use the Tab key to switch focus between the shell and input areas.
- **Enhanced Security:** default folder trust is now set to untrusted for increased safety. The Policy Engine has been improved to allow specific modes in user and administrator policies, and granular allowlisting for shell commands has been implemented.
- **Core Functionality:** a mandatory MessageBus injection, marking Phase 3 of a hard migration to a more robust internal communication system; support for built-in skills with the CLI itself; enhanced model routing to utilize subagents.
- **Terminal Features:** OSC 52 paste support, fixes for Windows clipboard paste issues.
- **New Commands:** `/agents refresh` to update agent configurations, `/skills reload` to refresh skill definitions, and `/skills install/uninstall` for easier management of your Agent Skills.

### v0.25.0 - 2026-01-20

- **Skills and Agents Improvements:** enhanced `activate_skill` tool, a new `pr-creator` skill, skills enabled by default, improved `cli_help` agent, and a new `/agents refresh` command.
- **UI/UX Refinements:** more transparent feedback for skills, switch focus between the shell and input with Tab, dynamic terminal tab titles.
- **Core Functionality & Performance:** support for built-in agent skills, refined Gemini 3 system instructions, caching for ignore instances, enhanced retry mechanisms.

### v0.26.0 - 2026-01-27

- **Agents and Skills:** a new `skill-creator` skill, agent skills enabled by default, and a generalist agent to improve task routing.
- **UI/UX Improvements:** you can now "Rewind" through your conversation history.
- **Core and Scheduler Refactoring:** the core scheduler has been significantly refactored to improve performance and reliability.

### v0.27.0 - 2026-02-03

- **Event-Driven Architecture:** a new event-driven scheduler for tool execution.
- **Enhanced User Experience:** queued tool confirmations, and expandable large text pastes.
- **New `/rewind` Command:** navigate your session history.
- **Linux Clipboard Support:** paste images on Linux with Wayland and X11.

### v0.28.0 - 2026-02-10

- **IDE Support:** Gemini CLI now supports the Positron IDE.
- **Customization:** custom themes in extensions, and automatic theme switching based on your terminal's background.
- **Authentication:** interactive and non-interactive consent for OAuth, and you can include your auth method in bug reports.

### v0.29.0 - 2026-02-17

- **Plan Mode:** A new comprehensive planning capability with `/plan`, `enter_plan_mode` tool, and dedicated documentation.
- **Gemini 3 Default:** We've removed the preview flag and enabled Gemini 3 by default for all users.
- **Extension Exploration:** New UI and settings to explore and manage extensions.
- **Admin Control:** Administrators can now allowlist specific MCP server configurations.

### v0.30.0 - 2026-02-25

- **SDK & Custom Skills:** Introduced the initial SDK package, enabling dynamic system instructions, `SessionContext` for SDK tool calls, and support for custom skills.
- **Policy Engine Enhancements:** Added a new `--policy` flag for user-defined policies, introduced strict seatbelt profiles, and deprecated `--allowed-tools` in favor of the policy engine.
- **UI & Themes:** a generic searchable list for settings and extensions, new Solarized themes, text wrapping for markdown tables, and a clean UI toggle prototype.
- **Vim & Terminal Interaction:** improved Vim support and support for Ctrl-Z terminal suspension.
- Agent Skills, hooks, subagents, and Plan Mode here are Gemini CLI's own and are distinct from Claude Code, OpenAI Codex, and OpenCode equivalents.
- Source: https://geminicli.com/docs/changelogs/ (v0.72.1, retrieved 2026-12-07)

## Related

- [Announcements v0.15.0 - v0.22.0](./announcements-v0-15-to-v0-22.md)
- [Announcements v0.31.0 - v0.37.0](./announcements-v0-31-to-v0-37.md)
- [Breaking changes and deprecations](./breaking-changes-and-deprecations.md)

---
source: https://geminicli.com/docs/changelogs/
---

# Announcements v0.31.0 - v0.37.0 (2026-02-27 to 2026-04-08)

Release announcements for v0.31.0 - v0.37.0: Gemini 3.1 Pro Preview, browser agent, project-level policies, Plan Mode default, gVisor / LXC / Seatbelt / Windows / bubblewrap sandboxing, Git worktrees, keyboard shortcut customization.

## Signature / Usage

Example for Git worktree support (v0.36.0): enable the experimental feature in `settings.json`, then start a session in an isolated worktree. Snippets taken from https://geminicli.com/docs/cli/git-worktrees:

```json
{
  "experimental": {
    "worktrees": true
  }
}
```

```bash
gemini --worktree feature-search
```

## Notes

PR/author citations from the source are omitted below; bullet text is taken from the source.

### v0.31.0 - 2026-02-27

- **Gemini 3.1 Pro Preview:** Gemini CLI now supports the new Gemini 3.1 Pro Preview model.
- **Experimental Browser Agent:** a new experimental browser agent to interact with web pages.
- **Policy Engine Updates:** The policy engine now supports project-level policies, MCP server wildcards, and tool annotation matching.
- **Web Fetch Improvements:** an experimental direct web fetch feature and rate limiting to mitigate DDoS risks.

### v0.32.0 - 2026-03-03

- **Generalist Agent:** The generalist agent is now enabled to improve task delegation and routing.
- **Model Steering in Workspace:** Added support for model steering directly in the workspace.
- **Plan Mode Enhancements:** Users can now open and modify plans in an external editor, and the planning workflow has been adapted to handle complex tasks more effectively with multi-select options.
- **Interactive Shell Autocompletion:** Introduced interactive shell autocompletion.
- **Parallel Extension Loading:** Extensions are now loaded in parallel to improve startup times.

### v0.33.0 - 2026-03-11

- **Agent Architecture Enhancements:** Introduced HTTP authentication for A2A remote agents and authenticated A2A agent card discovery.
- **Plan Mode Updates:** Expanded Plan Mode with built-in research subagents, annotation support for feedback, and a new `copy` subcommand.
- **CLI UX & Admin Controls:** Redesigned the header to be compact with an ASCII icon, inverted context window display to show usage, and enabled a 30-day default retention for chat history.

### v0.34.0 - 2026-03-17

- **Plan Mode Enabled by Default:** Plan Mode is now enabled by default to help you break down complex tasks and execute them systematically.
- **Sandboxing Enhancements:** We've added native gVisor (runsc) and experimental LXC container sandboxing support for safer execution environments.

### v0.35.0 - 2026-03-24

- **Customizable Keyboard Shortcuts:** Users can now customize their keyboard shortcuts, including support for literal character keybindings and the extended Kitty protocol.
- **Vim Mode Improvements:** Added missing motions (X, ~, r, f/F/t/T) and yank/paste support with the unnamed register.
- **Tool Isolation and Sandboxing:** Introduced `SandboxManager` to isolate process-spawning tools and added Linux bubblewrap/seccomp sandboxing support.
- **JIT Context Discovery:** Implemented Just-In-Time context discovery for file system tools to improve model performance and accuracy.

### v0.36.0 - 2026-04-01

- **Multi-Registry Architecture and Sandboxing:** Introduced a multi-registry architecture and implemented native macOS Seatbelt and Windows sandboxing for enhanced subagent security.
- **Refreshed Composer UX:** Implemented a refreshed user experience for the Composer layout and improved terminal interaction robustness.
- **Git Worktree Support:** Added native support for Git worktrees, allowing for isolated parallel sessions.
- **Subagent Context and Feedback:** Enhanced subagents with JIT context injection and resilient tool rejection with contextual feedback.

### v0.37.0 - 2026-04-08

- **Dynamic Sandbox Expansion:** Implemented dynamic sandbox expansion and worktree support for Linux and Windows, improving developer workflows in isolated environments.
- **Chapters Narrative Flow:** Introduced tool-based topic grouping ("Chapters") to provide better session structure and narrative continuity.
- **Advanced Browser Capabilities:** Enhanced the browser agent with persistent sessions and dynamic tool discovery.
- The sandbox, policy engine, subagents, and MCP here are Gemini CLI's own and are distinct from Claude Code, OpenAI Codex, and OpenCode equivalents.
- Source: https://geminicli.com/docs/changelogs/ (v0.72.1, retrieved 2026-12-07)

## Related

- [Announcements v0.23.0 - v0.30.0](./announcements-v0-23-to-v0-30.md)
- [Announcements v0.38.0 - v0.45.0](./announcements-v0-38-to-v0-45.md)
- [Breaking changes and deprecations](./breaking-changes-and-deprecations.md)

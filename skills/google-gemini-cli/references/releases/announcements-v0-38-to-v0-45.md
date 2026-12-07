---
source: https://geminicli.com/docs/changelogs/
---

# Announcements v0.38.0 - v0.45.0 (2026-04-14 to 2026-06-03)

Release announcements for v0.38.0 - v0.45.0: Chapters, context compression, persistent policy approvals, `/memory` inbox, ripgrep bundling, `gemini gemma`, voice mode, Gemma 4, session export/import, unified Auto mode, new editor integrations.

## Signature / Usage

Example for the streamlined Gemma local model setup with `gemini gemma` (v0.40.0). Snippet taken from https://geminicli.com/docs/core/gemma-setup (Quick start):

```bash
# One command does everything: downloads runtime, pulls model, configures settings, starts server
gemini gemma setup
```

## Notes

PR/author citations from the source are omitted below; bullet text is taken from the source.

### v0.38.0 - 2026-04-14

- **Chapters Narrative Flow:** Group agent interactions into "Chapters" based on intent and tool usage for better session structure.
- **Context Compression Service:** Advanced context management to efficiently distill conversation history.
- **UI Flicker & UX Enhancements:** Solved rendering flicker with "Terminal Buffer" mode and introduced selective topic expansion.
- **Persistent Policy Approvals:** Implemented context-aware persistent approvals for tool execution.

### v0.39.0 - 2026-04-23

- **Skill Management:** Added a new `/memory` inbox command for reviewing and patching skills extracted during sessions.
- **Improved Transparency:** Plan Mode now requires confirmation for skill activation and allows plan inspection.
- **Architecture & Reliability:** Introduced a decoupled `ContextManager` architecture and resolved several critical memory leaks and PTY exhaustion issues.

### v0.40.0 - 2026-04-28

- **Offline Search and Themes:** Bundled ripgrep for offline search support and added GitHub-style colorblind themes.
- **Advanced Resource and Memory Management:** Introduced MCP resource tools and transitioned to a prompt-driven, four-tier memory management system.
- **UX and Local Models:** Enabled topic update narrations by default and streamlined Gemma local model setup with `gemini gemma`.

### v0.41.0 - 2026-05-05

- **Real-time Voice Mode:** Implemented real-time voice mode with cloud and local backends.
- **Secure Environment Loading:** Enforced workspace trust and secured .env loading in headless mode.
- **Advanced Shell Validation:** Enhanced shell command validation and added core tools allowlist for improved security.

### v0.42.0 - 2026-05-12

- **Auto Memory Inbox:** Introduced a new inbox flow for Auto Memory with a canonical-patch contract for seamless skill management.
- **Gemma 4 by Default:** Enabled Gemma 4 models by default via the Gemini API for all users.
- **Voice Mode Enhancements:** Added wave animations and privacy/compliance UX warnings for the Gemini Live backend.

### v0.43.0 - 2026-05-22

- **Surgical Code Edits:** Steered Gemini models to prefer the `edit` tool for surgical modifications, improving speed and precision.
- **Session Export and Import:** Added the ability to export sessions to files and import them via a new flag, facilitating session portability.
- **Adaptive Token Estimation:** Introduced an adaptive token calculator for more accurate content size estimation.

### v0.44.0 - 2026-05-27

- **Unified Auto Mode:** Streamlined the automation experience by merging specialized Auto modes into a single, unified mode.
- **New Editor Integrations:** Added native support for Sublime Text and Emacs Client.
- **Enhanced TUI Testing:** Introduced `agent-tui` and `tui-tester` skills for programmatic testing and automation of terminal UI applications.

### v0.45.0 - 2026-06-03

- **Context Simplification:** Completed major architectural work to simplify the `ContextManager`, improving system robustness and performance.
- **A2A Usage Metadata:** Exposed critical usage metadata in the Agent-to-Agent (A2A) protocol for better resource tracking.
- **Reliability Fixes:** Addressed Termux relaunch loops, PTY resize errors, and forced sequential execution for topic updates.
- The source has no announcement sections between v0.45.0 and v0.50.0.
- Skills, memory, and MCP here are Gemini CLI's own and are distinct from Claude Code, OpenAI Codex, and OpenCode equivalents.
- Source: https://geminicli.com/docs/changelogs/ (v0.72.1, retrieved 2026-12-07)

## Related

- [Announcements v0.31.0 - v0.37.0](./announcements-v0-31-to-v0-37.md)
- [Announcements v0.50.0 - v0.61.0](./announcements-v0-50-to-v0-61.md)
- [Breaking changes and deprecations](./breaking-changes-and-deprecations.md)

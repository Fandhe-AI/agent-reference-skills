---
source: https://antigravity.google/docs/changelog
---

# Changelog: Antigravity CLI

Release index for the Antigravity CLI (`agy`, v1.0.0 to v1.5.30): version, date, and the release headline as published.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/changelog (inline code spans of the CLI v1.5.16 headline, verbatim; the changelog itself has no fenced code):

```text
-r
~/.agents/skills
```

The newest entry on the changelog page is v1.5.30 (December 12, 2026); GitHub Releases already lists v1.6.4 (December 24, 2026), see Notes. Release notes are also available in the terminal with the `/changelog` command (see the CLI cheat sheet).

## Options / Props

| Version | Date | Headline |
| --- | --- | --- |
| v1.5.30 | December 12, 2026 | Bundled Python fallback for MCP plugins, percentage context indicator, and security hardening |
| v1.5.29 | December 11, 2026 | `/diff` file-path filters, transcript prompt copy, inline `<agent-embed>` rendering, and security hardening |
| v1.5.28 | December 10, 2026 | `agy login` and `agy logout`, OSC 9;4 progress indicators, and opt-in `Usage Indicators` |
| v1.5.27 | December 9, 2026 | Multimodal ACP prompts, faster `/plugin`, `/resume`, and `/diff`, and security fixes |
| v1.5.26 | December 8, 2026 | Single-process ACP HTTP MCP, remote `/credentials` command, and `run_workflow` conversation IDs |
| v1.5.25 | December 5, 2026 | `tmux` Kitty graphics passthrough, remote project setup scripts, and ACP `autoReview` metadata |
| v1.5.24 | December 4, 2026 | `/theme` command, remote-agent voice dictation, and SSH startup improvements |
| v1.5.23 | December 3, 2026 | Adaptive color scheme, ACP `session/fork`, and remote-agent `!` bash mode |
| v1.5.22 | December 2, 2026 | `agy usage` subcommand, atomic multi-edit `edit_file`, and long-conversation responsiveness |
| v1.5.21 | December 1, 2026 | Mouse support in `/diff`, `PostToolUse` `overwriteResult`, and faster startup and sign-in |
| v1.5.20 | November 29, 2026 | Conversation compaction command, collapsible `/config` groups, and custom model reasoning efforts |
| v1.5.19 | November 28, 2026 | Conversation cleanup commands, full-screen transcript mode, and quick prompt rewind |
| v1.5.18 | November 26, 2026 | Fixes for corrupt image attachments, Windows cross-drive plugins, `file:///` permissions, and Remote Control rendering |
| v1.5.17 | November 25, 2026 | Full-screen prompt mouse selection, `run_command` timeout wakeups, and OAuth refresh fixes |
| v1.5.16 | November 24, 2026 | Live step checklist, `-r` resume alias, `~/.agents/skills` discovery, and Auto mode updates. |
| v1.5.15 | November 23, 2026 | Auto-compaction threshold controls, Remote Control UI refinements, and ACP session fixes. |
| v1.5.14 | November 21, 2026 | Live thinking stream, swarm board overview, remote plan mode, and Orchestrator model controls |
| v1.5.13 | November 19, 2026 | Gemini 4 Neon support, column-aware table selection, faster multi-step tasks, and ACP fixes. |
| v1.5.12 | November 19, 2026 | Remote Control split view, Gemini 4 Neon API key support, and faster conversation forking. |
| v1.5.11 | November 18, 2026 | Drag-to-mention subagents, native Vim undo behavior, and remote plugin validation |
| v1.5.10 | November 17, 2026 | Remote agent accept-edits mode, Orchestrator for Enterprise/ADC, and Remote Control updates |
| v1.5.9 | November 14, 2026 | Added run\_workflow tool, admin pluginControls, faster Auto mode reviews, and MCP security fixes |
| v1.5.8 | November 13, 2026 | Gemini 4 Hydrogen & Carbon models, click-to-expand in full screen mode, and security fixes. |
| v1.5.7 | November 12, 2026 | Default Agent Mode set to Auto, UI freeze fixes, and improved permission enforcement. |
| v1.5.6 | November 11, 2026 | Swarm board visuals, smarter Auto mode sandbox checks, Stop hook continuation, and gateway fixes |
| v1.5.5 | November 10, 2026 | Added agent swarms preview, `/swarm board`, Gemini 4 Carbon support, and plugin import fixes. |
| v1.5.4 | November 10, 2026 | Auto mode for ACP sessions, enriched hook JSON input, faster sandbox reviews, and stability fixes |
| v1.5.3 | November 7, 2026 | Subagent model display, plugin hook env vars, non-UTF-8 file handling, and terminal security |
| v1.5.2 | November 6, 2026 | Cloud plugin skills in remote sessions, native macOS Option shortcuts, and security hardening. |
| v1.5.1 | November 5, 2026 | Broader ACP model access, faster terminal exits, sandbox OAuth hardening, and Windows fixes. |
| v1.5.0 | November 4, 2026 | Added ACP server mode, remote agent sessions, local project management, and MCP plugin sign-in |
| v1.4.12 | October 30, 2026 | Optional plugin API key providers and streaming Markdown table scrollback alignment |
| v1.4.11 | October 30, 2026 | Google Cloud billing model selection, PreInvocation hook termination, JSON finished\_reason reporting, and Claude plugin MCP import fixes |
| v1.4.10 | October 29, 2026 | Low-bandwidth terminal scrollback streaming, post-startup memory reclamation, accurate compaction size metrics, and automatic image resizing |
| v1.4.9 | October 28, 2026 | Native terminal image paste and drag-and-drop, categorized marketplace shelves in /plugin, and per-origin Google app URL permissions |
| v1.4.8 | October 27, 2026 | Turn navigation shortcuts and progressive loading in /diff, longer Auto mode review timeouts, and detailed plugin install summaries |
| v1.4.7 | October 24, 2026 | Hook stdin lastUserInput field, seasonal Halloween theme, 10 KB on-demand MCP tool outputs, and ADC customization loading fix |
| v1.4.6 | October 23, 2026 | Plugin MCP server configuration UI, stronger sandbox credential protections, word-level /diff highlights, and subagent permission inheritance |
| v1.4.5 | October 22, 2026 | Streamlined collapsed thought blocks, folded-line match counts in /diff search, jittered cron schedules, and lower idle CPU usage |
| v1.4.4 | October 21, 2026 | Windows 11 Auto mode, /diff whole-file toggle and hunk folding, and streaming performance optimizations |
| v1.4.3 | October 20, 2026 | Interactive /diff search, hook and sidecar plugin validation, and CJK/emoji cursor handling fixes |
| v1.4.2 | October 18, 2026 | Remote Control daemon mode conversation history fix |
| v1.4.1 | October 17, 2026 | Plugin validation for skills, subagents, and rules, syntax-highlighted inline diff previews, and prompt rendering optimizations |
| v1.4.0 | October 16, 2026 | OSC 7501 terminal status reporting, alt+m message queue toggle, and enhanced agy plugin validate diagnostics |
| v1.3.6 | October 15, 2026 | Claude 5.5 models via ADC, enhanced Auto mode sandbox reviews, colorized Commit Tree in /diff, and model stall recovery |
| v1.3.5 | October 14, 2026 | Auto mode for autonomous command approvals, on-demand /compact conversation summarization, and syntax highlighting with folding in /diff |
| v1.3.4 | October 13, 2026 | JSON output for plugin listing, default thinking level selection, and browser settings synchronization for Remote Control |
| v1.3.3 | October 10, 2026 | Pinned prompt headers, MCP always-load tools, plugin agents.json, and sandbox protection for user application data |
| v1.3.2 | October 8, 2026 | Interactive plugin marketplace manager, authoring capabilities, and /diff Commit Tree navigation |
| v1.3.1 | October 7, 2026 | Enhanced /diff navigation and position indicators, Windows plugin lifecycle management, and subagent and task status fixes |
| v1.3.0 | October 6, 2026 | Medium default verbosity, Vim-style j/k line navigation in /diff, and smooth trackpad scrolling |
| v1.2.17 | October 5, 2026 | Dismissible announcement cards, non-admin Windows command sandboxing, and Markdown table alignment fixes |
| v1.2.16 | October 3, 2026 | Quick config value cycling, altscreen resize performance, built-in image-generator subagent, and selection improvements |
| v1.2.15 | October 2, 2026 | Native Android Termux binaries, lower-memory streaming redraws, and SSH and quota fixes |
| v1.2.14 | September 30, 2026 | Queued messages configuration, systemd-free remote-control, faster conversation loading, and cursor and file handling fixes |
| v1.2.13 | September 29, 2026 | Dynamic retry delays for rate limits, rendering performance optimizations, and narrow terminal text wrapping |
| v1.2.12 | September 27, 2026 | Smooth full-screen scrolling, fast quota exhaustion handling, and replay and terminal fixes |
| v1.2.11 | September 25, 2026 | Model reasoning effort level controls, unconfigured plugin handling, and terminal rendering and selection fixes |
| v1.2.10 | September 24, 2026 | Medium verbosity mode, artifact viewer background rendering, sandbox improvements, and error handling fixes |
| v1.2.9 | September 23, 2026 | Direct subagent messaging syntax, Vim numeric count multipliers, headless lifecycle handling, and concurrency fixes |
| v1.2.8 | September 22, 2026 | Proportional context compaction budgets, full-window sizing, custom model media support, and leak fixes |
| v1.2.7 | September 19, 2026 | Inline Kitty graphics for math and Mermaid diagrams, interactive ask\_question navigation, dedicated rule token budgets, and 30s retry backoff |
| v1.2.6 | September 18, 2026 | Session-scoped Remote Control, unlimited headless run timeouts, structured error reporting, and artifact text selection |
| v1.2.5 | September 17, 2026 | Subagent roster prompt injection, background task names, credential invalidation handling, and thinking frame freeze fixes |
| v1.2.4 | September 16, 2026 | Live skill reloading, interactive model search, mid-session thought signature fixes, and self-correcting tool validation |
| v1.2.3 | September 15, 2026 | Copy support for side questions, native backend tool-choice constraints, and subagent MCP inheritance |
| v1.2.2 | September 12, 2026 | Plugin MCP namespacing, conversation memory leak fixes, oversized file guardrails, and unsandboxed rule migration warnings |
| v1.2.1 | September 11, 2026 | Custom agent component exclusions, resilient model API retry handling, and conversation continuation fixes |
| v1.2.0 | September 10, 2026 | Background service registration with remote-control, expanded half-page scrolling, and content safety reporting |
| v1.1.28 | September 9, 2026 | Model API retry resilience, headless print optimizations, and detailed tool approval prompts |
| v1.1.27 | September 5, 2026 | Mid-conversation model execution, custom agent subagent dependencies, and MCP parameter validation fixes |
| v1.1.26 | September 4, 2026 | Artifact viewer half-page scrolling, workspace picker grouping setting, and SQLite WAL flushing |
| v1.1.25 | September 3, 2026 | Workspace-grouped resume view, Gemini 3.8 Flash support, and Markdown agent ambient customization inheritance |
| v1.1.24 | September 2, 2026 | MCP panel navigation improvements, multi-line comment support in mcp\_config.json, and headless stream cleanup |
| v1.1.23 | September 1, 2026 | Model autocompletion improvements, subagent streaming optimizations, and MCP tool resolution fixes |
| v1.1.22 | August 27, 2026 | Model selection command arguments, reasoning effort autocompletion, transient retry handling, and UI performance fixes |
| v1.1.21 | August 26, 2026 | Voice dictation, embedded ripgrep code search, status line cost metrics, and UTF-8 encoding fixes |
| v1.1.20 | August 25, 2026 | Skill icon branding, empty directory indexing in @-completion, and headless exit code fixes |
| v1.1.19 | August 22, 2026 | Dynamic remote control port allocation, banner logo toggles, and rendering flags |
| v1.1.18 | August 22, 2026 | Project name flags, customizable picker keybindings, typo-tolerant @-completion, and audio attachments |
| v1.1.17 | August 20, 2026 | Consolidated agent execution harness and media attachment fixes |
| v1.1.16 | August 20, 2026 | CLI mcp management commands, debounced @ path completion, and MCP resource handling fixes |
| v1.1.15 | August 19, 2026 | Stream-JSON input mode, markdown agent explicit rules, and startup credential fixes |
| v1.1.14 | August 18, 2026 | Enterprise sign-in fast path, MCP OAuth metadata documents, /context scrolling, and markdown agent customizations |
| v1.1.13 | August 14, 2026 | GEMINI\_API\_KEY authentication, custom agent task management, embedded ripgrep caching, and conversation database fixes |
| v1.1.12 | August 11, 2026 | Artifact heading outline, print-mode commands, artifact alerts/carousels, improved terminal hyperlinks, and extensive CLI fixes |
| v1.1.11 | August 7, 2026 | Vim modal editing mode, Vim-aware submission, print-mode slash-command enhancements, and various CLI and permission fixes |
| v1.1.10 | August 3, 2026 | Gemini Enterprise & WIF authentication, read-only .git sandbox rules, hook ordering improvements, and subagent and CLI fixes |
| v1.1.9 | July 31, 2026 | Slash-command expansion in print mode, non-blocking MCP startup, session-wide permission memory, system temp directory write grants, and hook and UI stability fixes |
| v1.1.8 | July 28, 2026 | Print mode structured output formats, custom JSON schema enforcement, copyOnSelect TUI setting, and compound-command permission improvements |
| v1.1.7 | July 24, 2026 | Permission prompts for compound commands, and fixes for disabled plugins, MCP OAuth, and clipboard corruption |
| v1.1.6 | July 24, 2026 | Markdown format custom agents, /copy index support, progressive /codesearch streaming, default temp directory access, and stability fixes |
| v1.1.5 | July 21, 2026 | Reasoning effort command, model slug pinning, subagent model configuration, and TUI stability improvements |
| v1.1.4 | July 18, 2026 | Slash command chaining, diff scrolling fixes, and headless policy enforcement |
| v1.1.3 | July 16, 2026 | Codesearch command, copy-on-select, and performance optimizations |
| v1.1.2 | July 13, 2026 | Full diff preview, OAuth print mode improvements, and lag fixes |
| v1.1.1 | July 10, 2026 | Custom agents flag, in-file keyword search, and Jujutsu diff fixes |
| v1.1.0 | July 8, 2026 | Request-review mode, execution mode cycling, and line-level diff previews |
| v1.0.16 | July 2, 2026 | Streaming task logs, model generation retries, and markdown subagents |
| v1.0.15 | July 1, 2026 | Subagent & task status bar, editor warnings, and Windows fixes |
| v1.0.14 | June 30, 2026 | Indefinite goals, subagent auto-approvals, and plugin fixes |
| v1.0.13 | June 27, 2026 | Optimistic slash commands, strict permission matching, and multiline undo |
| v1.0.12 | June 24, 2026 | Project launch flags, terminal hyperlinks, and shift+n diff cycling |
| v1.0.11 | June 24, 2026 | Ctrl+C interrupt flow, persistent resume cache, and AltScreen tool review |
| v1.0.10 | June 19, 2026 | ARM64 device support, builtin guide skill, and ASCII node graphs |
| v1.0.9 | June 17, 2026 | Git submodule plugins, read-only permissions, and sandbox hardening |
| v1.0.8 | June 12, 2026 | Slash command history, Models & Quota page, and TUI performance |
| v1.0.7 | June 9, 2026 | Configurable MCP timeouts, artifact gutter line mapping, and Wayland clipboard |
| v1.0.6 | June 6, 2026 | Path auto-completion, optimistic prompt rendering, and fuzzy matching |
| v1.0.5 | June 3, 2026 | Model selection flags, in-CLI permissions editor, and URL MCP servers |
| v1.0.4 | June 1, 2026 | SQLite conversation store, LaTeX math rendering, and centralized project cache |
| v1.0.3 | January 1, 2026 | G1 AI credits support, /credits panel, and input prompt fixes |
| v1.0.2 | January 1, 2026 | Account hiding flag, subagent timeouts, and TUI fixes |
| v1.0.1 | January 1, 2026 | Sandbox auto-approvals, plugin discovery, and clipboard fixes |
| v1.0.0 | January 1, 2026 | Initial release of Antigravity CLI |

### Releases newer than the changelog page

The changelog page stops at v1.5.30. The following releases are published on GitHub Releases without a headline; each block is an excerpt (the first entries of the release notes, verbatim), not the full notes.

#### v1.6.4 (December 24, 2026, GitHub Releases)

- Added an opt-in `Terminal Title` setting in `/config` (`terminalTitle` in `settings.json`, `off` by default) to show `Agent status`, `Session name`, and `Project` (or the workspace folder name for the default project) in your terminal tab title without writing a script. Toggling options with `Space` previews the title live until you save with `Enter` or cancel with `Esc`, and custom title scripts still take precedence (including when paused with `/title off`).
- Added a `Show Headless Sessions` setting in `/config` (`showHeadlessSessions` in `settings.json`, `on` by default) to control whether headless CLI runs (`-p` and `--input-format stream-json`) appear in `/resume` and Agent View before you resume them interactively, while keeping exact `/resume <id>` and `--continue` unfiltered. Unresumed headless runs are now also always excluded from `@conversation:` completions, `session/list` in `agy acp`, and conversation search, even when the setting is `on` (applies to runs started in 1.6.4 or later).
- Added mouse click support for `ask_question` prompts in `full screen (altscreen)` rendering mode, so unmodified left clicks activate options, scroll overflow indicators, and actionable footer hints with hover highlighting. Clicking a single-select option advances or submits right away (matching number keys), clicking a multi-select option toggles it, and dragging still selects text; inline mode and the subagent detail view stay keyboard-only.
- Changed `model.id` in the JSON passed to custom status line and terminal title scripts to report the model's ID instead of its display label (previously it matched the display label, which stays in `model.display_name`), falling back to the display label when no ID is available; scripts matching on `model.id` should switch to the model ID or read `model.display_name`. Both `model.id` and `model.effort` now also resolve when using the saved `model` from `settings.json`.
- Changed the default maximum subagent nesting depth in local sessions from 10 to 5, so `invoke_subagent` calls from an agent already 5 levels deep now fail with a nesting-depth error instead of starting deeper subagents. `--remote-agent` sessions keep their existing limits.

#### v1.6.3 (December 23, 2026, GitHub Releases)

- Added `/diff` to `--remote-agent` sessions, showing `All Changes` for remote Git repositories and `Per Turn` diffs without waking a stopped environment (`Commit Tree` is hidden). Custom status line scripts in `--remote-agent` sessions now also receive the remote workspace's `vcs` field (for Git repositories) instead of checking the local directory.
- Improved automatic conversation titles in local interactive sessions to use short sentence-case summaries in your message's language (previously title case), and to fall back to another model on capacity errors or timeouts when one is available. Opening messages that are only greetings, brief pleasantries, or a single non-code word without attachments are skipped and stay untitled unless renamed.
- Improved error messages when a model is unavailable for your account or license, a TLS certificate check fails, or a request times out, instead of showing a generic error. Unavailable-model errors now stop without retrying, and print mode marks timeouts as retryable and TLS certificate or unavailable-model errors as non-retryable.
- Improved Agent View digests to show the turn's latest error message in the `Error` row when available, replacing `turn failed` or appearing after a step- or token-limit reason.

#### v1.6.2 (December 22, 2026, GitHub Releases)

- Added `/rewind` (and `/undo`) and double-`Esc` rewind to `--remote-agent` sessions, returning a remote conversation to an earlier message and restoring your prompt draft if the rewind fails.
- Added a review step in `/plugin` that shows a plugin's hooks and the commands they run before you install it or enable one awaiting review, plus a `needs review` badge on plugins that stay off until you review them.
- Added support for subagents to run on any Gemini model enabled in your model picker, in addition to the built-in model tiers, when the main conversation uses a Gemini model on a personal Google Account.
- Changed permission rules so a saved `allow` rule no longer overrides an `ask` rule for the same target: `ask` now always wins unless you approve the action for the current conversation. `strict` tool permission mode also now prompts for browser downloads that have a saved `allow` rule.

#### v1.6.1 (December 18, 2026, GitHub Releases)

- Added support for loading Agent Plugins 1.1.0 plugins and their portable `hooks.json` files (previously rejected as an unsupported version), running `SessionStart`, `PreToolUse`, `PostToolUse`, and `Stop` hooks as well as `UserPromptSubmit` in local sessions (not `--remote-agent`); spec-format `hooks.json` entries are not listed in `/hooks`.
- Added support for submitting and rendering image-only and other media-only prompts without text in interactive conversations, restoring attached media when recalling queued or undelivered mid-turn messages with `Up` or `Esc`, labeling them `"(attached media)"` in queued rows, `/rewind`, and sticky prompt headers, and including media-only turns in transcript rewind.
- Added `Shift+Backspace` backward deletion in the prompt editor (including active selections and Vim Visual mode) and MCP auth code input on terminals using the Kitty keyboard protocol (such as Windows Terminal), while preserving custom `Shift+Backspace` keybindings.
- Changed `read_file` to omit `<line>:` line-number prefixes from returned text by default (previously included on every line), including for subagents that do not override the setting, reducing token overhead and removing line-number prefixes from `read_file` tool output in `--output-format stream-json`.

#### v1.6.0 (December 17, 2026, GitHub Releases)

- Added Agent View (`agy agentview` with optional `--needs-you` and search query, or `Alt+[` in an interactive session, with `Alt+[` and `Alt+]` stepping between list-only, split, and conversation-only layouts, plus the opt-in `Agent View on Start` setting in `/config`), a full-screen split view that lists your conversations in `Pinned`, `Needs you`, `Working`, `Unread`, `Recent`, and `Older` sections beside the live conversation pane with inline digests, approvals, search, pin/unread/rename/stop/archive/delete actions, per-conversation model selection across switches, and a needs-you counter in the status line and terminal title, while preserving saved inline `Rendering Mode` preferences for standalone sessions.
- Added the shared local CLI server (`agy server` with `start`, `status`, `stop`, `restart`, and `run`, the `--server` and `--no-server` flags, the `/detach` slash command, and the `Shared Server` setting in `/config` with `off`, `attach`, and `auto-start`), letting you detach from interactive sessions while active turns keep running in the background and share one local server across terminals; bare `agy` launches remain standalone by default (`Shared Server` defaults to `off`).
- Added the `--hub` and `--hub-port` flags to serve the embedded Web UI on a local port (default `4400`) instead of the terminal UI, supporting `--add-dir` workspace folders and combining with `--remote-control` to serve local browser access and Remote Control from the same session, with a local-only startup notice and `ssh -L` forwarding hint (plus a warning when bound to `0.0.0.0` outside managed cloud environments).

#### v1.5.32 (December 16, 2026, GitHub Releases)

- Added support for enforcing agent, browser, MCP, and feature governance (`agentControls`, `browserControls`, `mcpControls`, and `featureControls`) from an MDM-deployed `admin_settings.json` file for organizations without Gemini Enterprise cloud admin controls, with cloud admin controls taking precedence where they apply.
- Changed live Remote Control WebRTC sessions to enforce a 2-minute lost-contact grace window (accounting for OS sleep), keeping active sessions open across brief signaling, policy, or configuration-refresh blips while blocking new incoming handshakes until checks recover and closing after sustained outages.
- Changed `Esc` handling so pressing `Esc` exits `!` shell mode or focused active items before interrupting a running turn.

#### v1.5.31 (December 15, 2026, GitHub Releases)

- Added `/usage` command support to `agy acp` (advertised in `available_commands_update`), returning live session context usage, cumulative token counts (including resumed and forked history), and refreshed account quota without making a model call.
- Changed model selection in `/model`, `--model <model>`, and `agy acp` to honor each model family's server-configured default reasoning effort when selecting a non-default model family (previously always fell back to `medium`), while keeping explicit `--effort` overrides and saved per-family choices intact.
- Improved `/projects` to list the active session's project (`current`) directly below `+ New project...` across both local and `--remote-agent` sessions (including when it matches a search filter), while keeping remaining projects in their existing order.

## Notes

- Individual bullets and per-release model announcement sub-sections are not collected (see the App changelog page for the reason); read the source page for them.
- Dates for v1.0.0 to v1.0.3 are shown as "January 1, 2026" in the source, followed by v1.0.4 on June 1, 2026; this is kept as published.
- Antigravity CLI (`agy`) release notes are separate from Gemini CLI (google-gemini-cli skill), Claude Code, OpenAI Codex and OpenCode release notes.
- Source: https://antigravity.google/docs/changelog (retrieved 2026-12-23)
- Source: https://github.com/google-antigravity/antigravity-cli/releases (retrieved 2026-12-23; v1.6.4 retrieved 2026-12-26; dates are the UTC publish dates)

## Related

- [Antigravity App changelog](./changelog-app.md)
- [Cheat sheet: CLI](./cheatsheet-cli.md)
- [Install the CLI](./install-cli.md)

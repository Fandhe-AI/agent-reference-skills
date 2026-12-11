---
source: https://geminicli.com/docs/changelogs/
---

# Announcements v0.63.0 - v0.71.0 (2026-10-06 to 2026-11-24)

Release announcements for v0.63.0 - v0.71.0 (the latest announcement in the v0.73.0 changelog): autonomous plan execution, `models` command and `--list-models`, `/stats heatmap`, standalone `theme.json`, extension validation, SubagentStop hook, policy engine hardening, asynchronous PowerShell parsing.

## Signature / Usage

Example for standalone `theme.json` configurations (v0.69.0): `~/.gemini/theme.json` can define a single theme object or a map of named themes. Snippet taken from https://geminicli.com/docs/cli/themes (Standalone `theme.json` file):

```json
{
  "custom-wallust": {
    "name": "custom-wallust",
    "type": "custom",
    "background": {
      "primary": "#181818"
    },
    "text": {
      "primary": "#f0f0f0",
      "secondary": "#a0a0a0"
    }
  }
}
```

## Notes

PR/author citations from the source are omitted below; bullet text is taken from the source. The source has no announcement section for v0.62.0.

### v0.63.0 - 2026-10-06

- **Autonomous Plan Execution:** Enabled autonomous plan execution in non-interactive mode to support unattended agent workflows.
- **Core Stability and Memory Lifecycle:** Bounded tool output sizes and optimized memory management in long-running agent loops while preventing infinite authentication loops across headless and supervisor environments.

### v0.64.0 - 2026-10-13

- **Atomic Operations & State Persistence:** Serialized file tool operations with atomic writes and introduced atomic CLI state persistence with automatic recovery from backup on corruption.
- **Chat Recording Optimization:** Implemented append-only delta patching and bounded history windowing in ChatRecordingService to optimize memory and disk efficiency during long-running sessions.
- **CLI Interaction & Input Robustness:** Resolved `@file:line` references, prevented CPU hangs on `@` in code blocks, and ensured Ctrl+C emergency aborts reliably reach cancellation handlers.

### v0.65.0 - 2026-10-20

- **Custom Telemetry Headers:** Added support for configuring custom OTLP headers in telemetry configuration.
- **Filesystem & Traversal Performance:** Optimized ignore pattern filtering with subtree pruning and deferred recursive file reads for directory references.
- **Workspace Security & Session Resilience:** Enforced read-only workspace settings in untrusted folders, resolved infinite OAuth retry loops, and prevented session poisoning on rapid Ctrl+C interruptions.

### v0.66.0 - 2026-10-27

- **Terminal UI Rendering & Flicker Prevention:** Implemented synchronized output mode and isolated spinner rendering, eliminated buffer flickering, and preserved terminal scrollback during viewport refreshes.
- **Tool Scheduling & Process Lifecycle:** Emitted tool call groups directly from the scheduler and forwarded process termination signals from bootstrap parent to child processes.
- **Environment & MCP OAuth Security:** Supported opt-in private network endpoints for MCP OAuth flows and preserved user-level git configuration while suppressing interactive prompts.

### v0.67.0 - 2026-11-04

- **Model Discovery Command:** Added a new `models` command and `--list-models` flag for discovering available models directly from the CLI.
- **Container Sandbox IDE Bridging:** Enabled bridging the IDE companion into container sandboxes over exec stdio to improve IDE integration in containerized environments.
- **Cancellation & Signal Resilience:** Improved termination signal handling and prevented post-cancellation tool execution and continuation stream processing.

### v0.68.0 - 2026-11-10

- **Extension Validation & Install Safety:** Added an extension validation command with evaluation tests and serialized concurrent extension installs with per-extension locking.
- **Rate Limit Visibility & Model State:** Surfaced 429 rate limit cool-down timers in the loading indicator and preserved selected model state across transient fallback, cancel, and rewind.
- **Hooks & Container Sandboxing:** Added SubagentStop hook event mapping with merged definitions and supplied `--userns=keep-id` for rootless Podman sandboxes.

### v0.69.0 - 2026-11-19

- **Daily Token Heatmap & Custom Themes:** Added a `/stats heatmap` subcommand for daily token usage analysis and supported standalone `theme.json` configurations for custom themes.
- **API Timeout Overrides & Network Resilience:** Enabled custom API header timeout configuration across all authentication modes and prevented silent loading hangs during network failures.
- **Multimodal Memory & Sandbox Hardening:** Bounded multi-part tool outputs to evict older inline data and resolved folder trust before entering macOS Seatbelt sandboxes.

### v0.70.0 - 2026-11-19

- **Policy Engine Hardening & Shell Safety:** Evaluated policy regex patterns with re2js for linear-time evaluation and matched prefix and regex rules against top-level command arguments.
- **System MCP & IDE Security Isolation:** Skipped system MCP servers with insecure command permissions and isolated IDE companion discovery using per-user directories with atomic port writes.
- **Model Token Limits & HTTP Timeout Scaling:** Reported accurate output token limits in model listings and dynamically scaled HTTP client body timeouts for long-running requests.
### v0.71.0 - 2026-11-24

- **Asynchronous PowerShell Parsing & UI Responsiveness:** Parsed PowerShell commands asynchronously and introduced scoped parse caching to eliminate redundant shell spawns and prevent UI spinner freezes.
- **Development Infrastructure & Artifact Registry:** Pushed development worker images to a private Artifact Registry to improve container builds and release workflows.

- Hooks, MCP, sandbox, and the policy engine here are Gemini CLI's own and are distinct from Claude Code, OpenAI Codex, and OpenCode equivalents.
- Source: https://geminicli.com/docs/changelogs/ (v0.73.0, retrieved 2026-12-10)

## Related

- [Announcements v0.50.0 - v0.61.0](./announcements-v0-50-to-v0-61.md)
- [Stable release v0.71.0](./stable-latest.md)
- [Preview release v0.70.0-preview.0](./preview-release.md)

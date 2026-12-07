---
source: https://geminicli.com/docs/changelogs/
---

# Announcements v0.8.0 - v0.12.0 (2025-09-29 to 2025-10-27)

Release announcements for v0.8.0 (2025-09-29), v0.9.0 (2025-10-06), v0.10.0 (2025-10-13), v0.11.0 (2025-10-20), and v0.12.0 (2025-10-27): Gemini CLI extensions launch, interactive shell, stream JSON output, removed deprecated flags, `/model` and model routing.

## Signature / Usage

Install an extension from the shell, as cited in these announcements (replace the placeholder with a GitHub URL or a folder path):

```text
gemini extensions install <github url|folder path>
```

Slash commands cited in these announcements, typed in the interactive session:

```text
/memory list
/model
```

## Notes

- Version note: the non-interactive MCP command example uses a positional prompt (`gemini "/some-mcp-prompt"`); in v0.72.1 a positional prompt on a TTY starts an interactive session, so pass it with `-p` for non-interactive runs (see the CLI cheatsheet and the automation tutorial).
PR/author citations from the source are omitted below; bullet text is taken from the source.

### v0.8.0 - 2025-09-29

- **Announcing Gemini CLI Extensions:** Completely customize your Gemini CLI experience to fit your workflow. Build and share your own Gemini CLI extensions. Easy install: `gemini extensions install <github url|folder path>`. Easy management: `gemini extensions install|uninstall|link`, `gemini extensions enable|disable`, `gemini extensions list|update|new`. Or use commands while running with `/extensions list|update`.
- **Our New Home Page & Better Documentation:** https://geminicli.com , https://geminicli.com/docs , https://geminicli.com/extensions
- **Non-Interactive Allowed Tools:** `--allowed-tools` will now also work in non-interactive mode.
- **Terminal Title Status:** See the CLI's real-time status and thoughts directly in the terminal window's title by setting `showStatusInTitle: true`.

### v0.9.0 - 2025-10-06

- **Interactive Shell:** Run interactive commands like `vim`, `rebase -i`, or even `gemini` directly in Gemini CLI.
- **Install pre-release extensions:** Install the latest `--pre-release` versions of extensions. Used for when an extension's release hasn't been marked as "latest".
- **Simplified extension creation:** Create a new, empty extension. Templates are no longer required.
- **OpenTelemetry GenAI metrics:** Aligns telemetry with industry-standard semantic conventions for improved interoperability.
- **List memory files:** Quickly find the location of your long-term memory files with `/memory list`.

### v0.10.0 - 2025-10-13

- **Polish:** The team has been heads down bug fixing and investing heavily into polishing existing flows, tools, and interactions.
- **Interactive Shell Tool calling:** Gemini CLI can now also execute interactive tools if needed.
- **Alt+Key support:** Enables broader support for Alt+Key keyboard shortcuts across different terminals.
- **Telemetry Diff stats:** Track line changes made by the model and user during file operations via OTEL.

### v0.11.0 - 2025-10-20

- **Gemini CLI Jules Extension:** Use Gemini CLI to orchestrate Jules. Spawn remote workers, delegate tedious tasks, or check in on running jobs.
- **Stream JSON output:** Stream real-time JSONL events with `--output-format stream-json` to monitor AI agent progress when run headlessly.
- **Markdown toggle:** Users can now switch between rendered and raw markdown display using `alt+m` or `ctrl+m`.
- **Queued message editing:** Users can now quickly edit queued messages by pressing the up arrow key when the input is empty.
- **JSON web fetch:** Non-HTML content like JSON APIs or raw source code are now properly shown to the model (previously only supported HTML).
- **Non-interactive MCP commands:** Users can now run MCP slash commands in non-interactive mode `gemini "/some-mcp-prompt"`.
- **Removal of deprecated flags:** We've finally removed a number of deprecated flags to cleanup Gemini CLI's invocation profile: `--all-files` / `-a` in favor of `@` from within Gemini CLI; `--telemetry-*` flags in favor of environment variables.

### v0.12.0 - 2025-10-27

- **New partner extensions:** Hugging Face (Access the Hugging Face hub), Monday.com (Analyze your sprints, update your task boards), Data Commons (Query public datasets or ground responses on data from Data Commons).
- **Model selection:** Choose the Gemini model for your session with `/model`.
- **Model routing:** Gemini CLI will now intelligently pick the best model for the task. Simple queries will be sent to Flash while complex analytical or creative tasks will still use the power of Pro. This ensures your quota will last for a longer period of time. You can always opt-out of this via `/model`.
- **Codebase investigator subagent:** We now have a new built-in subagent that will explore your workspace and resolve relevant information to improve overall performance. Enable, disable, or limit turns in `/settings`, plus advanced configs in `settings.json`.
- **Explore extensions with `/extension`:** Users can now open the extensions page in their default browser directly from the CLI using the `/extension` explore command.
- **Configurable compression:** Users can modify the context compression threshold in `/settings` (decimal with percentage display). The default has been made more proactive.
- **API key authentication:** Users can now securely enter and store their Gemini API key via a new dialog, eliminating the need for environment variables and repeated entry.
- **Sequential approval:** Users can now approve multiple tool calls sequentially during execution.
- The subagents, extensions, and MCP here are Gemini CLI's own and are distinct from Claude Code, OpenAI Codex, and OpenCode equivalents.
- Source: https://geminicli.com/docs/changelogs/ (v0.72.1, retrieved 2026-12-07)

## Related

- [Announcements v0.4.0 - v0.7.0](./announcements-v0-4-to-v0-7.md)
- [Announcements v0.15.0 - v0.22.0](./announcements-v0-15-to-v0-22.md)
- [Breaking changes and deprecations](./breaking-changes-and-deprecations.md)

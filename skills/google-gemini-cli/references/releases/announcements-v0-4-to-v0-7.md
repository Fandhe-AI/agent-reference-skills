---
source: https://geminicli.com/docs/changelogs/
---

# Announcements v0.4.0 - v0.7.0 (2025-09)

Release announcements for v0.4.0 (2025-09-01), v0.5.0 (2025-09-08), v0.6.0 (2025-09-15), and v0.7.0 (2025-09-22): new features, experimental flags, deprecations, and new commands.

## Signature / Usage

Run a custom slash command from the command line in non-interactive mode, as cited in these announcements:

Adapted (not in the official docs): `-p` is added because in v0.72.1 a positional prompt on a TTY starts an interactive session.

```bash
gemini -p "/joke Chuck Norris"
```

Extension slash commands cited in these announcements, typed in the interactive session:

```text
/deploy
/security:analyze
```

## Notes

- Adapted from the official docs: these v0.4–v0.7 announcements describe a positional prompt (`gemini "/joke Chuck Norris"`, `gemini "Hello"`) as non-interactive and synonymous with `-p`; in v0.72.1 a positional prompt on a TTY starts an interactive session (see the CLI cheatsheet and the automation tutorial), so the example passes `-p`. Use `-p` for non-interactive runs.
PR/author citations from the source are omitted below; bullet text is taken from the source.

### v0.4.0 - 2025-09-01

- **Gemini CLI CloudRun and Security Integrations**: Automate app deployment and security analysis with CloudRun and Security extension integrations. Once installed deploy your app to the cloud with `/deploy` and find and fix security vulnerabilities with `/security:analyze`.
- **Experimental**
  - **Edit Tool:** Give our new edit tool a try by setting `"useSmartEdit": true` in `settings.json`!
  - **Model talking to itself fix:** We've removed a model workaround that would encourage Gemini CLI to continue conversations on your behalf. This may be disruptive and can be disabled via `"skipNextSpeakerCheck": false` in your `settings.json`
  - **Prompt completion:** Get real-time AI suggestions to complete your prompts as you type. Enable it with `"general": { "enablePromptCompletion": true }` and share your feedback!
- **Footer visibility configuration:** Customize the CLI's footer look and feel in `settings.json`: `hideCWD` (hide current working directory), `hideSandboxStatus` (hide sandbox status), `hideModelInfo` (hide current model information), `hideContextSummary` (hide request context summary).
- **Citations:** For enterprise Code Assist licenses users will now see citations in their responses by default. Enable this yourself with `"showCitations": true`
- **Pro Quota Dialog:** Handle daily Pro model usage limits with an interactive dialog that lets you immediately switch auth or fallback.
- **Custom commands @:** Embed local file or directory content directly into your custom command prompts using `@{path}` syntax
- **2.5 Flash Lite support:** You can now use the `gemini-2.5-flash-lite` model for Gemini CLI via `gemini -m …`.
- **CLI streamlining (deprecation):** We have deprecated a number of command line arguments in favor of `settings.json` alternatives. We will remove these arguments in a future release. See the PR for the full list of deprecations.
- **JSON session summary:** Track and save detailed CLI session statistics to a JSON file for performance analysis with `--session-summary <path>`
- **Robust keyboard handling:** More reliable and consistent behavior for arrow keys, special keys (Home, End, etc.), and modifier combinations across various terminals.
- **MCP loading indicator:** Provides visual feedback during CLI initialization when connecting to multiple servers.

### v0.5.0 - 2025-09-08

- **FastMCP + Gemini CLI**: Quickly install and manage your Gemini CLI MCP servers with FastMCP (https://gofastmcp.com/integrations/gemini-cli).
- **Positional Prompt for Non-Interactive:** Seamlessly invoke Gemini CLI headlessly via `gemini "Hello"`. Synonymous with passing `-p`.
- **Experimental Tool output truncation:** Enable truncating shell tool outputs and saving full output to a file by setting `"enableToolOutputTruncation": true`
- **Edit Tool improvements:** Gemini CLI's ability to edit files should now be far more capable.
- **Custom witty messages:** Personalized witty loading messages via `"ui": { "customWittyPhrases": ["YOLO"]}` in `settings.json`.
- **Nested .gitignore File Handling:** Nested `.gitignore` files are now respected.
- **Enforced authentication:** System administrators can now mandate a specific authentication method via `"enforcedAuthType": "oauth-personal|gemini-api-key|…"` in `settings.json`.
- **A2A development-tool extension:** An RFC for an Agent2Agent (A2A) powered extension for developer tool use cases.
- **Hands on Codelab:** https://codelabs.developers.google.com/gemini-cli-hands-on

### v0.6.0 - 2025-09-15

- **Higher limits for Google AI Pro and Ultra subscribers:** Google AI Pro and AI Ultra subscribers now get access to significantly higher 2.5 quota limits for Gemini CLI.
- **Gemini CLI Databases and BigQuery Extensions:** AlloyDB, BigQuery, Cloud SQL (PostgreSQL / MySQL / SQL Server), Dataplex, Firestore, Looker, MySQL, Postgres, Spanner, SQL Server, and MCP Toolbox (custom tools for more than 30+ data sources).
- **JSON output mode:** Have Gemini CLI output JSON with `--output-format json` when invoked headlessly for easy parsing and post-processing. Includes response, stats and errors.
- **Keybinding triggered approvals:** When you use shortcuts (`shift+y` or `shift+tab`) to activate YOLO/auto-edit modes any pending confirmation dialogs will now approve.
- **Chat sharing:** Convert the current conversation to a Markdown or JSON file with _/chat share <file.md|file.json>_
- **Prompt search:** Search your prompt history using `ctrl+r`.
- **Input undo/redo:** Recover accidentally deleted text in the input prompt using `ctrl+z` (undo) and `ctrl+shift+z` (redo).
- **Loop detection confirmation:** When loops are detected you are now presented with a dialog to disable detection for the current session.
- **Direct to Google Cloud Telemetry:** Directly send telemetry to Google Cloud for a simpler and more streamlined setup.
- **Visual Mode Indicator Revamp:** 'shell', 'accept edits' and 'yolo' modes now have colors to match their impact / usage. Input box now also updates.

### v0.7.0 - 2025-09-22

- **Build your own Gemini CLI IDE plugin:** We've published a spec for creating IDE plugins to enable rich context-aware experiences and native in-editor diffing in your IDE of choice.
- **Gemini CLI extensions:** Flutter (early version to help you create, build, test, and run Flutter apps) and nanobanana.
- **Telemetry config via environment:** Manage telemetry settings using environment variables for a more flexible setup.
- **Experimental todos:** Track and display progress on complex tasks with a managed checklist. Off by default but can be enabled via `"useWriteTodos": true`
- **Share chat support for tools:** Using `/chat share` will now also render function calls and responses in the final markdown file.
- **Citations:** Now enabled for all users.
- **Custom commands in Headless Mode:** Run custom slash commands directly from the command line in non-interactive mode: `gemini "/joke Chuck Norris"`
- Each of v0.5.0 - v0.7.0 also lists "Small features, polish, reliability & bug fixes".
- Gemini CLI extensions, skills, hooks, and MCP here are Gemini CLI's own and are distinct from Claude Code, OpenAI Codex, and OpenCode equivalents.
- The v0.4-era announcement uses `"enforcedAuthType"`; the v0.72.1 configuration reference (https://geminicli.com/docs/reference/configuration) and enterprise guide define the setting as `security.auth.enforcedType`. The announcement is reproduced as written in the source.
- Source: https://geminicli.com/docs/changelogs/ (v0.72.1, retrieved 2026-12-07)

## Related

- [Release overview](./overview.md)
- [Announcements v0.8.0 - v0.12.0](./announcements-v0-8-to-v0-12.md)
- [Breaking changes and deprecations](./breaking-changes-and-deprecations.md)

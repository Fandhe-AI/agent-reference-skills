---
source: https://geminicli.com/docs/changelogs/
---

# Announcements v0.15.0 - v0.22.0 (2025-11-03 to 2025-12-22)

Release announcements for v0.15.0, v0.16.0, v0.18.0, v0.19.0, v0.20.0, v0.21.0, and v0.22.0: Gemini 3 launch, scrollable UI and mouse support, policy engine (experimental), partner extensions, Preview Features setting.

## Signature / Usage

Extensions cited in these announcements, installed from the shell:

```bash
gemini extensions install https://github.com/gemini-cli-extensions/conductor
gemini extensions install https://github.com/endorlabs/gemini-extension
```

Slash commands cited in these announcements, typed in the interactive session:

```text
/extensions restart
/stats
/settings
```

## Notes

PR/author citations from the source are omitted below; bullet text is taken from the source. The source has no announcement sections for v0.13.0, v0.14.0, or v0.17.0.

### v0.15.0 - 2025-11-03

- **Seamless scrollable UI and mouse support:** A major facelift: flicker-free display with sticky headers that keep important context visible and a stable input prompt that doesn't jump around. Mouse support so you can click right where you need to type.
- **New partner extensions:** Arize, Chronosphere, Transmit.
- **Todo planning:** Complex questions now get broken down into todo lists that the model can manage and check off.
- **Disable GitHub extensions:** Users can now prevent the installation and loading of extensions from GitHub.
- **Extensions restart:** Users can now explicitly restart extensions using the `/extensions restart` command.
- **Better Angular support:** Angular workflows should now be more seamless.
- **Validate command:** Users can now check that local extensions are formatted correctly.

### v0.16.0 - 2025-11-10

- **Gemini 3 + Gemini CLI:** launch.
- **Data Commons Gemini CLI Extension:** query open-source statistical data from datacommons.org. To get started, you'll need a Data Commons API key and uv installed (https://github.com/gemini-cli-extensions/datacommons).

### v0.18.0 - 2025-11-17

- **New extensions:** Google Workspace, Redis, Anomalo.
- **Experimental permission improvements:** We are now experimenting with a new policy engine in Gemini CLI. This allows users and administrators to create fine-grained policy for tool calls. Currently behind a flag.
- **Gemini 3 support for paid:** Gemini 3 support has been rolled out to all API key, Google AI Pro or Google AI Ultra (for individuals, not businesses) and Gemini Code Assist Enterprise users. Enable it via `/settings` and toggling on **Preview Features**.
- **Updated UI rollback:** We've temporarily rolled back our updated UI to give it more time to bake. This means for a time you won't have embedded scrolling or mouse support. You can re-enable with `/settings` -> **Use Alternate Screen Buffer** -> `true`.
- **Model in history:** Users can now toggle in `/settings` to display model in their chat history.
- **Multi-uninstall:** Users can now uninstall multiple extensions with a single command.

### v0.19.0 - 2025-11-24

- **New extensions:** Eleven Labs.
- **Zed integration:** Users can now leverage Gemini 3 within the Zed integration after enabling "Preview Features" in their CLI's `/settings`.
- **Interactive shell:** Click-to-Focus (when the "Use Alternate Buffer" setting is enabled, users can click within the embedded shell output to focus it for input); Loading phrase (clearly indicates when the interactive shell is awaiting user input).

### v0.20.0 - 2025-12-01

- **Multi-file Drag & Drop:** Users can now drag and drop multiple files into the terminal, and the CLI will automatically prefix each valid path with `@`.
- **Persistent "Always Allow" Policies:** Users can now save "Always Allow" decisions for tool executions, with granular control over specific shell commands and multi-cloud platform tools.

### v0.21.0 - 2025-12-15

- **Gemini 3 Flash + Gemini CLI:** Better, faster and cheaper than 2.5 Pro - and in some scenarios better than 3 Pro. For paid tiers + free tier users who were on the wait list enable **Preview Features** in `/settings`.
- Gemini CLI Extensions: Rill, Browserbase.
- Quota Visibility: The `/stats` command now displays quota information for all available models, including those not used in the current session.
- Fuzzy Setting Search: Users can now quickly find settings using fuzzy search within the settings dialog.
- MCP Resource Support: Users can now discover, view, and search through resources using the @ command.
- Auto-execute Simple Slash Commands: Simple slash commands are now executed immediately on enter.

### v0.22.0 - 2025-12-22

- **Free Tier + Gemini 3:** Free tier users now all have access to Gemini 3 Pro & Flash. Enable in `/settings` by toggling "Preview Features" to `true`.
- **Gemini CLI + Colab:** Gemini CLI is now pre-installed. Can be used headlessly in notebook cells or interactively in the built-in terminal.
- **Gemini CLI Extensions:** Conductor ("Planning++"; install with `gemini extensions install https://github.com/gemini-cli-extensions/conductor`), Endor Labs (code analysis, vulnerability scanning, and dependency checks using natural language; `gemini extensions install https://github.com/endorlabs/gemini-extension`).
- The policy engine, MCP, and extensions here are Gemini CLI's own and are distinct from Claude Code, OpenAI Codex, and OpenCode equivalents.
- Source: https://geminicli.com/docs/changelogs/ (v0.72.1, retrieved 2026-12-07)

## Related

- [Announcements v0.8.0 - v0.12.0](./announcements-v0-8-to-v0-12.md)
- [Announcements v0.23.0 - v0.30.0](./announcements-v0-23-to-v0-30.md)
- [Breaking changes and deprecations](./breaking-changes-and-deprecations.md)

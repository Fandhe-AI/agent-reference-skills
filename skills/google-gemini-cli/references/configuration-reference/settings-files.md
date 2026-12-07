---
source: https://geminicli.com/docs/reference/configuration
---

# Settings files

Gemini CLI uses JSON settings files for persistent configuration. There are four locations for these files.

## Signature / Usage

Each settings file is a JSON object grouped by category. For example, this `settings.json` opts out of usage statistics; snippet taken from https://geminicli.com/docs/reference/configuration (Usage statistics):

```json
{
  "privacy": {
    "usageStatisticsEnabled": false
  }
}
```

JSON-aware editors can use autocomplete and validation by pointing to the generated schema at `schemas/settings.schema.json` in this repository. When working outside the repo, reference the hosted schema at `https://raw.githubusercontent.com/google-gemini/gemini-cli/main/schemas/settings.schema.json`.

### Locations

- **System defaults file:**
  - **Location:** `/etc/gemini-cli/system-defaults.json` (Linux), `C:\ProgramData\gemini-cli\system-defaults.json` (Windows) or `/Library/Application Support/GeminiCli/system-defaults.json` (macOS). The path can be overridden using the `GEMINI_CLI_SYSTEM_DEFAULTS_PATH` environment variable.
  - **Scope:** Provides a base layer of system-wide default settings. These settings have the lowest precedence and are intended to be overridden by user, project, or system override settings.
- **User settings file:**
  - **Location:** `~/.gemini/settings.json` (where `~` is your home directory).
  - **Scope:** Applies to all Gemini CLI sessions for the current user. User settings override system defaults.
- **Project settings file:**
  - **Location:** `.gemini/settings.json` within your project's root directory.
  - **Scope:** Applies only when running Gemini CLI from that specific project. Project settings override user settings and system defaults.
- **System settings file:**
  - **Location:** `/etc/gemini-cli/settings.json` (Linux), `C:\ProgramData\gemini-cli\settings.json` (Windows) or `/Library/Application Support/GeminiCli/settings.json` (macOS). The path can be overridden using the `GEMINI_CLI_SYSTEM_SETTINGS_PATH` environment variable.
  - **Scope:** Applies to all Gemini CLI sessions on the system, for all users. System settings act as overrides, taking precedence over all other settings files. May be useful for system administrators at enterprises to have controls over users' Gemini CLI setups.

### Environment variables in settings

String values within your `settings.json` and `gemini-extension.json` files can reference environment variables using `$VAR_NAME`, `${VAR_NAME}`, or `${VAR_NAME:-DEFAULT_VALUE}` syntax. These variables will be automatically resolved when the settings are loaded. For example, if you have an environment variable `MY_API_TOKEN`, you could use it in `settings.json` like this: `"apiKey": "$MY_API_TOKEN"`. If you want to provide a fallback value, use `${MY_API_TOKEN:-default-token}`. You can reference variables from your shell environment as well as variables loaded from `.env` files. The settings that control how `.env` files are loaded, such as `security.folderTrust.enabled`, `advanced.ignoreLocalEnv`, `advanced.excludedEnvVars`, and `tools.sandbox`, are evaluated before any `.env` file is loaded, so they can only reference variables from your shell environment. Additionally, each extension can have its own `.env` file in its directory, which will be loaded automatically.

### The `.gemini` directory in your project

In addition to a project settings file, a project's `.gemini` directory can contain other project-specific files related to Gemini CLI's operation, such as:

- Custom sandbox profiles (for example, `.gemini/sandbox-macos-custom.sb`, `.gemini/sandbox.Dockerfile`).

### Available settings in `settings.json`

Settings are organized into categories. All settings should be placed within their corresponding top-level category object in your `settings.json` file.

## Notes

- For guidance on deploying and managing Gemini CLI in a corporate environment, the source points to the Enterprise Configuration documentation.
- Gemini CLI is a separate product from Claude Code, OpenAI Codex (openai-codex skill) and OpenCode (opencode-usage skill).
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [Configuration layers](./configuration-layers.md)
- [Environment variables and .env files](./environment-variables.md)
- [Sandboxing](./sandboxing.md)

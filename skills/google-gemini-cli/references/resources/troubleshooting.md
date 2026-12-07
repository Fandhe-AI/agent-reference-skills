---
source: https://geminicli.com/docs/resources/troubleshooting
---

# Troubleshooting guide

Solutions to common issues and debugging tips: authentication or login errors, common error messages, exit codes, debugging tips, and GitHub issues.

## Signature / Usage

Environment variables and commands cited by the guide:

```text
export NODE_USE_SYSTEM_CA=1
export NODE_EXTRA_CA_CERTS=/path/to/your/corporate-ca.crt
$env:NODE_USE_SYSTEM_CA=1
$env:NODE_EXTRA_CA_CERTS="C:\path\to\your\corporate-ca.crt"
env -u CI_TOKEN gemini
npm install -g @google/gemini-cli@latest
npm run build
npm run preflight
node --inspect
```

## Notes

### Authentication or login errors

- `You must be a named user on your organization's Gemini Code Assist Standard edition subscription to use this service...`: Cause: Gemini CLI detects the `GOOGLE_CLOUD_PROJECT` or `GOOGLE_CLOUD_PROJECT_ID` environment variable, which forces an organization subscription check. Individual users: unset both variables (check shell config files such as `.bashrc`, `.zshrc`, and any `.env` files); if that does not help, try a different Google account. Organizational users: contact your Google Cloud administrator.
- `Failed to sign in. Message: Your current account is not eligible... because it is not currently available in your location.`: Gemini CLI does not currently support your location (see https://developers.google.com/gemini-code-assist/resources/available-locations#americas).
- `Failed to sign in. Message: Request contains an invalid argument`: Google Workspace accounts or Google Cloud accounts associated with Gmail accounts may not be able to activate the free tier. For Google Cloud accounts, set `GOOGLE_CLOUD_PROJECT` to your project ID, or obtain a Gemini API key from Google AI Studio (http://aistudio.google.com/app/apikey), which includes a separate free tier.
- `UNABLE_TO_GET_ISSUER_CERT_LOCALLY` or `unable to get local issuer certificate`: likely a corporate firewall inspecting SSL/TLS traffic. First try `NODE_USE_SYSTEM_CA=1` (use the operating system's native certificate store); if that does not resolve it, set `NODE_EXTRA_CA_CERTS` to the absolute path of your corporate root CA certificate file.

### Common error messages and solutions

- `EADDRINUSE` when starting an MCP server: another process is using the port; stop it or configure the MCP server to use a different port.
- Command not found (`gemini`): not correctly installed or not in `PATH`. For a global install, check that your `npm` global binary directory is in `PATH` and update with `npm install -g @google/gemini-cli@latest`. From source, use the correct invocation (for example, `node packages/cli/dist/index.js ...`), pull the latest changes and rebuild with `npm run build`.
- `MODULE_NOT_FOUND` or import errors: run `npm install`, run `npm run build`, and verify the build with `npm run start`.
- "Operation not permitted", "Permission denied": with sandboxing enabled, Gemini CLI may attempt operations restricted by the sandbox configuration (for example, writing outside the project directory or system temp directory). See Configuration: Sandboxing (https://geminicli.com/docs/cli/sandbox).
- Not running in interactive mode in "CI" environments: the `is-in-ci` package detects `CI`, `CONTINUOUS_INTEGRATION`, or any variable with a `CI_` prefix (for example, `CI_TOKEN`) and assumes a non-interactive CI environment. If the variable is not needed, unset it for the command, for example `env -u CI_TOKEN gemini`.
- DEBUG mode not working from a project `.env` file: `DEBUG` and `DEBUG_MODE` are automatically excluded from project `.env` files. Use a `.gemini/.env` file instead, or configure the `advanced.excludedEnvVars` setting in `settings.json` to exclude fewer variables.
- `npm WARN deprecated node-domexception@1.0.0` or `npm WARN deprecated glob` during install/update: harmless and can be safely ignored (Gemini CLI requires Node.js 20 or higher).

### Exit codes

- See [Exit codes](./exit-codes.md) (41 / 42 / 44 / 52 / 53).

### Debugging tips

- CLI debugging: use the `--debug` flag for more detailed output; in interactive mode, press F12 to view the debug console. Check the CLI logs, often found in a user-specific configuration or cache directory.
- Core debugging: check the server console output for errors or stack traces; set the `DEBUG_MODE` environment variable to `true` or `1` for more verbosity; use Node.js debugging tools (for example, `node --inspect`).
- Tool issues: isolate by running the simplest possible version of the operation; for `run_shell_command`, check that the command works directly in your shell first; for file system tools, verify paths and permissions.
- Pre-flight checks: always run `npm run preflight` before committing code.

### Existing GitHub issues

- Search the issue tracker (https://github.com/google-gemini/gemini-cli/issues) or create a new issue with a detailed description. Issues tagged "Maintainers only" are reserved for project maintainers; pull requests for those are not accepted.
- The MCP servers, sandbox, and hooks discussed here are Gemini CLI's own and are distinct from Claude Code, OpenAI Codex, and OpenCode (anthropic-claude-code-* / openai-codex / opencode-usage skills).
- Source: https://geminicli.com/docs/resources/troubleshooting (v0.72.1, retrieved 2026-12-07)

## Related

- [Exit codes](./exit-codes.md)
- [FAQ](./faq.md)
- [Uninstalling the CLI](./uninstall.md)

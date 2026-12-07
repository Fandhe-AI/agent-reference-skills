---
source: https://geminicli.com/docs/ide-integration#troubleshooting
---

# IDE integration troubleshooting

Error messages, causes, and solutions for the VS Code companion extension and ACP integrations.

## Signature / Usage

If automatic IDE detection fails, or you run Gemini CLI in a standalone terminal and want to associate it with a specific IDE instance, set `GEMINI_CLI_IDE_PID` to the process ID (PID) of your IDE. When set, Gemini CLI skips automatic detection and connects using the provided PID.

macOS/Linux:

```bash
export GEMINI_CLI_IDE_PID=12345
```

Windows (PowerShell):

```powershell
$env:GEMINI_CLI_IDE_PID=12345
```

## Options / Props

### Connection errors

| Message | Cause | Solution |
| --- | --- | --- |
| `🔴 Disconnected: Failed to connect to IDE companion extension in [IDE Name]. Please ensure the extension is running. To install the extension, run /ide install.` | Gemini CLI could not find the necessary environment variables (`GEMINI_CLI_IDE_WORKSPACE_PATH` or `GEMINI_CLI_IDE_SERVER_PORT`). The companion extension is not running or did not initialize correctly. | Make sure the Gemini CLI Companion extension is installed and enabled; open a new terminal window in your IDE to pick up the correct environment. |
| `🔴 Disconnected: Failed to connect to IDE companion extension in [IDE Name]. Gemini CLI is running inside a sandbox: make sure the extension is installed and running in your IDE, then restart Gemini CLI so the sandbox can bridge the connection.` | Gemini CLI is inside a container sandbox and the host could not bridge the connection, usually because the extension was not running when the sandbox started. | Make sure the extension is enabled and running; quit Gemini CLI and start it again from the IDE's integrated terminal; if it continues, start with `DEBUG=1` and look for `[IdeBridge]` messages before the UI appears. |
| `🔴 Disconnected: IDE connection error. The connection was lost unexpectedly. Please try reconnecting by running /ide enable` | The connection to the IDE companion was lost. | Run `/ide enable` to reconnect. If it continues, open a new terminal window or restart your IDE. |

### Configuration errors

| Message | Cause | Solution |
| --- | --- | --- |
| `🔴 Disconnected: Directory mismatch. Gemini CLI is running in a different location than the open workspace in [IDE Name]. Please run the CLI from one of the following directories: [List of directories]` | The CLI's current working directory is outside the workspace open in your IDE. | `cd` into the same directory that is open in your IDE and restart the CLI. |
| `🔴 Disconnected: To use this feature, please open a workspace folder in [IDE Name] and try again.` | No workspace is open in your IDE. | Open a workspace in your IDE and restart the CLI. |

### General errors

| Message | Cause | Solution |
| --- | --- | --- |
| `IDE integration is not supported in your current environment. To use this feature, run Gemini CLI in one of these supported IDEs: [List of IDEs]` | Running in a terminal or environment that is not a supported IDE. | Run Gemini CLI from the integrated terminal of a supported IDE, like Antigravity or VS Code. |
| `No installer is available for IDE. Please install Gemini CLI Companion extension manually from the marketplace.` | You ran `/ide install`, but the CLI has no automated installer for your IDE. | Search for "Gemini CLI Companion" in your IDE's extension marketplace and install it manually. |

## Notes

- For ACP integration issues, see the debugging and telemetry section of ACP mode.
- Source: https://geminicli.com/docs/ide-integration (v0.72.1, retrieved 2026-12-07)

## Related

- [IDE integration](./ide-integration.md)
- [ACP mode](./acp-mode.md)

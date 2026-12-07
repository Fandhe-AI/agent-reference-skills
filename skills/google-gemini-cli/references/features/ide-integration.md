---
source: https://geminicli.com/docs/ide-integration
---

# IDE integration

Gemini CLI can integrate with your IDE for workspace context and native in-editor diffing, via the VS Code companion extension or the Agent Client Protocol (ACP).

## Signature / Usage

Install the companion extension from inside Gemini CLI:

```text
/ide install
```

Enable or disable the connection:

```text
/ide enable
```

```text
/ide disable
```

Check connection status and the context received from the IDE:

```text
/ide status
```

## Options / Props

### VS Code companion extension

The "Gemini CLI Companion" extension grants Gemini CLI access to VS Code compatible IDEs (including Antigravity), providing real-time context and a native diffing interface.

| Feature | Description |
| --- | --- |
| Workspace context | The 10 most recently accessed files, the active cursor position, and selected text (up to 16KB; longer selections are truncated). |
| Native diffing | Suggested code modifications open in the IDE's native diff viewer; review, edit, accept, or reject. |
| `Gemini CLI: Run` | Starts a new Gemini CLI session in the integrated terminal. |
| `Gemini CLI: Accept Diff` | Accepts the changes in the active diff editor. |
| `Gemini CLI: Close Diff Editor` | Rejects the changes and closes the active diff editor. |
| `Gemini CLI: View Third-Party Notices` | Displays the third-party notices for the extension. |

Commands are available from the VS Code Command Palette (`Cmd+Shift+P` or `Ctrl+Shift+P`).

### Installation methods

1. Automatic nudge (recommended): Gemini CLI detects a supported editor and prompts to connect; answering "Yes" installs the companion extension and enables the connection.
2. Manual installation from CLI: `/ide install`.
3. Manual installation from a marketplace: VS Code Marketplace (https://marketplace.visualstudio.com/items?itemName=google.gemini-cli-vscode-ide-companion) for Visual Studio Code, or the Open VSX Registry (https://open-vsx.org/extension/google/gemini-cli-vscode-ide-companion) for VS Code forks. After manual installation you must run `/ide enable` in the CLI.

### Working with diffs

Accept a diff by: clicking the checkmark icon in the diff editor's title bar; saving the file (`Cmd+S` or `Ctrl+S`); running **Gemini CLI: Accept Diff**; or responding `yes` in the CLI.

Reject a diff by: clicking the 'x' icon; closing the diff editor tab; running **Gemini CLI: Close Diff Editor**; or responding `no` in the CLI.

You can also modify the suggested changes in the diff view before accepting. If you select 'Allow for this session' in the CLI, changes no longer show up in the IDE as they are auto-accepted.

### Agent Client Protocol (ACP)

ACP is an open protocol standardizing how AI coding agents communicate with code editors and IDEs (introduction: https://agentclientprotocol.com/get-started/introduction). Gemini CLI is officially available in the ACP Agent Registry (https://agentclientprotocol.com/get-started/registry), letting you install and update it within supporting IDEs without manual downloads or IDE-specific extensions.

- JetBrains IDEs (IntelliJ IDEA, PyCharm, GoLand, ...) have built-in registry support (https://blog.jetbrains.com/ai/2026/01/acp-agent-registry/).
- Zed integrates with the ACP Agent Registry (https://zed.dev/blog/acp-registry).
- Any other IDE that supports the ACP Agent Registry can install Gemini CLI through its built-in registry features.

### Using with sandboxing

- On macOS: the IDE integration requires network access to communicate with the companion extension; use a Seatbelt profile that allows network access.
- In a container sandbox (Docker, Podman, or gVisor/runsc): IDE integration works, but not over the network. The extension's server listens only on the host's loopback interface and requires an authentication token that is never passed into the container. Gemini CLI on the host bridges the connection: it connects to the extension itself and relays IDE calls into the container over `docker exec` (or `podman exec`) using a Unix socket inside the container. Only `openDiff` and `closeDiff` for files inside your IDE workspace, and the IDE context updates, are relayed. The extension must be running when you start Gemini CLI, and the sandbox image must provide `node` (the default image does).
- In a dev container or Remote - SSH session: IDE integration connects directly, because the extension host and Gemini CLI share the same loopback interface.
- With LXC/LXD: IDE integration is not available from inside an LXC sandbox.

## Notes

- The file list shown by `/ide status` is limited to 10 recently accessed files within your workspace and only includes local files on disk.
- The extension may appear towards the bottom of marketplace search results; try sorting by "Newly Published".
- This is the Gemini CLI Companion extension; it is distinct from the IDE integrations of Claude Code (anthropic-claude-code-surfaces), OpenAI Codex (openai-codex) and OpenCode (opencode-usage). ACP here is the Agent Client Protocol, not related to other products' protocols of similar names.
- Source: https://geminicli.com/docs/ide-integration (v0.72.1, retrieved 2026-12-07)

## Related

- [IDE integration troubleshooting](./ide-integration-troubleshooting.md)
- [IDE companion specification](./ide-companion-spec.md)
- [ACP mode](./acp-mode.md)
- [Sandbox](./sandbox.md)

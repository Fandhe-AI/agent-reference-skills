---
source: https://antigravity.google/docs/ide/extensions/vscode
---

# Visual Studio Code

The Antigravity for Visual Studio Code extension brings the agentic capabilities of Google Antigravity into VS Code: dedicated side panels, inline diffs, interactive plans, and multi-step engineering tasks.

## Signature / Usage

Install: open the Extensions sidebar (Ctrl + Shift + X on Windows and Linux, Cmd + Shift + X on macOS) or visit the Marketplace (https://marketplace.visualstudio.com/items?itemName=Google.google-antigravity), search for **Google Antigravity** (published by **Google**), click **Install**, then click the Antigravity icon in the Activity Bar to sign in. The extension automatically installs the local `agy` backend service on first launch.

Attach terminal output by typing this in the chat prompt:

```text
@terminal
```

Each mention includes that terminal's working directory, its last command and exit code, and about the last 8,000 characters of its output. This relies on VS Code's terminal shell integration (https://code.visualstudio.com/docs/terminal/shell-integration). To attach output from the terminal itself, right-click in the terminal and choose **Add Terminal Selection or Output to Chat**. If you have text selected, only the selection is attached; otherwise, the terminal's recent output is attached. On macOS, you can also press Cmd + L while the terminal is focused. In the Command Palette, the same command appears as **Antigravity: Add Terminal Selection or Output to Chat**.

Open the chat by clicking the Antigravity icon in the Activity Bar, or press Cmd + L (macOS) or Ctrl + L (Windows and Linux). To add code to your prompt, select it in the editor and press the same shortcut.

## Options / Props

### Extension settings

Configure in VS Code's **Settings** editor (search for `antigravity`) or in `settings.json`:

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `antigravity.enableInlineDiff` | Boolean | `true` | Shows agent changes as inline diffs with **Accept** and **Reject** CodeLens actions. When `false`, changes open in a side-by-side diff tab with **Accept All** and **Reject All** buttons in the tab title bar. |
| `antigravity.autoAcceptOnChat` | Boolean | `true` | When you send a new chat message, accepts pending changes in background files while keeping the active file's inline diff open. When `false`, pending reviews stay open across turns. |
| `antigravity.autoOpenFiles` | Boolean | `false` | Opens files in the editor automatically when the agent proposes edits. |
| `antigravity.serverPort` | Number | `0` | Port for the Antigravity background server (`agy --hub`). Leave at `0` to use an automatically assigned port, or set a fixed port for remote and port-forwarded environments. |
| `antigravity.serverStartupTimeoutMs` | Number | `30000` | Time in milliseconds to wait for the background server to start. |
| `antigravity.enableTelemetry` | Boolean | `true` | **Deprecated.** Use the **Enable Telemetry** toggle in Antigravity **Settings** > **Account** instead, or run **Antigravity: Manage Data Sharing & Telemetry**. |

### Keyboard shortcuts

| Action | macOS | Windows and Linux |
| --- | --- | --- |
| Toggle chat focus, or add the editor selection to chat | Cmd + L | Ctrl + L |
| Add terminal selection or output to chat (terminal focused) | Cmd + L | — |
| Start a new conversation | Cmd + Shift + L | Ctrl + Shift + L |
| Accept the focused change, side-by-side diff, or pending agent step | Option + Enter | Alt + Enter |
| Reject the focused change, side-by-side diff, or pending agent step | Option + Shift + Enter | Alt + Shift + Enter |
| Undo an inline diff decision | Cmd + Z | Ctrl + Z |
| Redo an inline diff decision | Cmd + Shift + Z | Ctrl + Y |
| Interrupt the running agent (Antigravity panel focused) | Esc | Esc |

To change a shortcut, open **Preferences: Open Keyboard Shortcuts** and search for its command ID:

- **Chat**: `antigravity.toggleChatFocus`, `antigravity.insertSnippet`, `antigravity.insertTerminalSnippet`, `antigravity.startNewConversation`
- **Accept**: `antigravity.inlineDiff.acceptFocusedHunk`, `antigravity.sideBySide.acceptAll`, `antigravity.dynamic.acceptAgentStep`
- **Reject**: `antigravity.inlineDiff.rejectFocusedHunk`, `antigravity.sideBySide.rejectAll`, `antigravity.dynamic.rejectAgentStep`
- **Undo and redo**: `antigravity.inlineDiff.undo`, `antigravity.inlineDiff.redo`
- **Interrupt**: `antigravity.dynamic.interruptAgent`

## Notes

- **Prerequisites**: Visual Studio Code version 1.90 or later on macOS, Linux, or Windows; a Google Account with any Antigravity plan (including the free tier) or an enterprise account enabled for **Gemini Enterprise**.
- **Per-change review**: Use the **Accept** and **Reject** CodeLens actions above each change, or the shortcuts above. **Batch review**: Use **Accept All** or **Reject All**. **Undo a decision**: Press Cmd + Z or Ctrl + Z to undo an individual or file-level decision, and Cmd + Shift + Z or Ctrl + Y to redo it.
- To review changes in a side-by-side diff tab instead, turn off `antigravity.enableInlineDiff`. By default, sending a new chat message accepts pending changes in background files and keeps the active file's inline diff open for review. To keep every pending review open across turns, turn off `antigravity.autoAcceptOnChat`.
- Antigravity uses a unified sign-in across all surfaces; see Gemini Enterprise authentication (https://antigravity.google/docs/enterprise) and the Antigravity App overview (https://antigravity.google/docs/overview).
- This is the Google Antigravity extension, distinct from Claude Code's VS Code extension (anthropic-claude-code-surfaces skill) and the OpenAI Codex IDE extension (openai-codex skill).
- Source: https://antigravity.google/docs/ide/extensions/vscode (retrieved 2026-12-07)

## Related

- [vscode-corporate-networks](./vscode-corporate-networks.md)
- [review-changes-editor](./review-changes-editor.md)
- [acp](./acp.md)

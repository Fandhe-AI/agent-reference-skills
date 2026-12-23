---
source: https://antigravity.google/docs/cheatsheet
---

# Cheat Sheet: Antigravity App

Keyboard shortcuts and App-only slash commands for the Antigravity App.

## Signature / Usage

App-only slash commands:

```text
/automation
/generative_ui
/mcp-app-development
```

To view or customize shortcuts, open **Settings** (Cmd + , on macOS or Ctrl + , on Windows and Linux) and select **Shortcuts**, or open **Shortcuts** directly with Cmd + Option + / on macOS (Ctrl + Shift + / on Windows and Linux). In the command palette, the **Commands** category also displays the shortcut next to each command that has one. In the message box, type `@` to mention context, such as a file or a rule, and type `/` to run a slash command or skill. Run `/btw` to ask a read-only side question without interrupting the active turn.

## Options / Props

### Essentials

| Action | macOS | Windows and Linux |
| --- | --- | --- |
| Search conversations | Cmd + K | Ctrl + K |
| Search files | Cmd + P | Ctrl + P |
| Focus the message box | Cmd + L / Cmd + I | Ctrl + L / Ctrl + I |
| Open model selector | Cmd + / | Ctrl + / |
| New conversation | Cmd + N | Ctrl + N |
| Cancel active response | Ctrl + C | Ctrl + D |

### Search and navigation

| Action | macOS | Windows and Linux |
| --- | --- | --- |
| Search conversations | Cmd + K | Ctrl + K |
| Search files | Cmd + P | Ctrl + P |
| Search commands | Cmd + Shift + P | Ctrl + Shift + P |
| Search projects | Cmd + Shift + K | Ctrl + Shift + K |
| Search across workspace code | Cmd + Shift + F | Ctrl + Shift + F |
| Find in conversation or file | Cmd + F | Ctrl + F |
| Go back | Cmd + \[ | Ctrl + \[ |
| Go forward | Cmd + \] | Ctrl + \] |
| Open **Settings** | Cmd + , | Ctrl + , |
| Search **Settings** | Cmd + Option + , | Ctrl + Alt + , |
| Open **Shortcuts** | Cmd + Option + / | Ctrl + Shift + / |

### Conversations

| Action | macOS | Windows and Linux |
| --- | --- | --- |
| New conversation | Cmd + N | Ctrl + N |
| Previous conversation | Option + Up | Alt + Up |
| Next conversation | Option + Down | Alt + Down |
| Jump to previous turn | Cmd + Option + \[ (or \[) | Ctrl + Alt + \[ (or \[) |
| Jump to next turn | Cmd + Option + \] (or \]) | Ctrl + Alt + \] (or \]) |
| Split right | Cmd + D | Ctrl + D |
| Split down | Cmd + Shift + D | Ctrl + Shift + D |
| Pin or unpin conversation | Cmd + Option + P | Alt + Shift + P |
| Archive conversation | Cmd + Option + A | Ctrl + Alt + A |

### Message box and agent control

| Action | macOS | Windows and Linux |
| --- | --- | --- |
| Focus the message box | Cmd + L / Cmd + I | Ctrl + L / Ctrl + I |
| Send your message | Enter | Enter |
| Start a new line | Shift + Enter | Shift + Enter |
| Cancel active response | Ctrl + C | Ctrl + D |
| Accept waiting agent step | Option + Enter | Alt + Enter |
| Reject waiting agent step | Option + Shift + Backspace | Alt + Shift + Backspace |
| Open model selector | Cmd + / | Ctrl + / |
| Open project selector | Cmd + ; | Ctrl + ; |
| Open environment selector | Cmd + . | Ctrl + . |
| Start or stop voice input | Ctrl + M | Ctrl + M |
| Mute or unmute voice mic | Option + M | Alt + M |
| Mute or unmute voice speaker | Option + Shift + M | Alt + Shift + M |

You can also click **Cancel** (the red square) in an empty message box to stop the agent while it is working. When you have text selected in an agent response, an artifact, a file, or a diff, Cmd + L (Ctrl + L) quotes that selection instead of only focusing the input. On some plans, voice input records only while you hold Ctrl + M.

### Selected text

| Action | macOS | Windows and Linux |
| --- | --- | --- |
| Quote selected text | Cmd + L / Cmd + I | Ctrl + L / Ctrl + I |
| Comment on selected text | c / Cmd + Option + M | c / Ctrl + Alt + M |
| Ask a side question about selection | Cmd + E | Ctrl + E |

### Panels and layout

| Action | macOS | Windows and Linux |
| --- | --- | --- |
| Show or hide sidebar | Cmd + B | Ctrl + B |
| Show or hide side panel | Cmd + Shift + B | Ctrl + Shift + B |
| Maximize or restore side panel | Cmd + Shift + M | Ctrl + Shift + M |
| New side panel tab | Cmd + T | Ctrl + T |
| Reopen last closed tab | Cmd + Shift + T | Ctrl + Shift + T |
| Next side panel tab | Ctrl + Tab | Ctrl + Tab |
| Previous side panel tab | Ctrl + Shift + Tab | Ctrl + Shift + Tab |
| Close current side panel tab | Cmd + W | Ctrl + W |
| Show or hide terminal | Cmd + J / Ctrl + \` | Ctrl + J / Ctrl + \` |
| Show or hide **Overview** | Cmd + Option + O | Ctrl + Alt + O |
| Zoom in | Cmd + \= | Ctrl + \= |
| Zoom out | Cmd + \- | Ctrl + \- |
| Reset zoom | Cmd + 0 | Ctrl + 0 |

### Antigravity App slash commands

Available in the App (not the CLI):

| Command | What it does | Available on |
| :-- | :-- | :-- |
| `/automation` | Sets up a recurring background task that you manage in the Automations tab. | App, Web |
| `/generative_ui` | Builds an interactive widget, such as a diagram, chart, or explainer, in the side panel or inline in the conversation. | App |
| `/mcp-app-development` | Loads the MCP Apps development guide so the agent can build, theme, package, or debug interactive MCP App plugins. | App |

## Notes

- **Customize shortcuts**: In Antigravity App `v2.29.0` and later, you can edit shortcuts directly in **Settings** > **Shortcuts**. The list groups shortcuts into **Recommended**, **Navigation**, **Conversation**, and **Layout Controls**. Select any command to record a new key combination, add or remove bindings, or reset shortcuts back to their defaults. If a combination conflicts with another command, the recorder highlights the conflict before saving.
- **Using Antigravity on the web**: Installing as a standalone desktop PWA uses the same shortcuts above. In a regular browser tab, browser-reserved keys switch to these alternates: focus, quote, or mention uses Cmd + I (Ctrl + I) instead of L; new conversation uses Cmd + Shift + O or L (Ctrl + Shift + O or L) instead of N; show or hide side panel uses Cmd + Option + B (Ctrl + Alt + B); next or previous side panel tab uses Cmd + Shift + . and , (Ctrl + Shift + . and ,) instead of Ctrl + Tab. New/reopen/close tab (T, Shift + T, W), maximize side panel (Shift + M), back/forward, and zoom are handled by your browser.
- If the side panel is closed, Cmd + W (Ctrl + W) closes the focused split pane instead, or leaves the conversation if the view isn't split.
- Source: https://antigravity.google/docs/cheatsheet (retrieved 2026-12-23)

## Related

- [Cheat sheet: CLI](./cheatsheet-cli.md)
- [Cheat sheet: slash commands and customization](./cheatsheet-slash-and-customize.md)
- [Features: Antigravity App](./features-app.md)

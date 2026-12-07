---
source: https://geminicli.com/docs/reference/configuration
---

# ui

Settings under the top-level `ui` category of `settings.json`: theme, window title, footer, rendering and accessibility options.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/reference/configuration (Example `settings.json`).

```json
  "ui": {
    "theme": "GitHub",
    "hideBanner": true,
    "hideTips": false,
    "customWittyPhrases": [
      "You forget a thousand things every day. Make sure this is one of ’em",
      "Connecting to AGI"
    ]
  },
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `ui.debugRainbow` | boolean | `false` | Enable debug rainbow rendering. Only useful for debugging rendering bugs and performance issues. Requires restart: Yes |
| `ui.theme` | string | `undefined` | The color theme for the UI. See the CLI themes guide for available options. |
| `ui.autoThemeSwitching` | boolean | `true` | Automatically switch between default light and dark themes based on terminal background color. |
| `ui.terminalBackgroundPollingInterval` | number | `60` | Interval in seconds to poll the terminal background color. |
| `ui.customThemes` | object | `{}` | Custom theme definitions. |
| `ui.hideWindowTitle` | boolean | `false` | Hide the window title bar. Requires restart: Yes |
| `ui.inlineThinkingMode` | enum | `"off"` | Display model thinking inline: off or full. Values: `"off"`, `"full"` |
| `ui.showStatusInTitle` | boolean | `false` | Show Gemini CLI model thoughts in the terminal window title during the working phase |
| `ui.dynamicWindowTitle` | boolean | `true` | Update the terminal window title with current status icons (Ready: ◇, Action Required: ✋, Working: ✦) |
| `ui.showHomeDirectoryWarning` | boolean | `true` | Show a warning when running Gemini CLI in the home directory. Requires restart: Yes |
| `ui.showCompatibilityWarnings` | boolean | `true` | Show warnings about terminal or OS compatibility issues. Requires restart: Yes |
| `ui.hideTips` | boolean | `false` | Hide helpful tips in the UI |
| `ui.escapePastedAtSymbols` | boolean | `false` | When enabled, @ symbols in pasted text are escaped to prevent unintended @path expansion. |
| `ui.showShortcutsHint` | boolean | `true` | Show the "? for shortcuts" hint above the input. |
| `ui.compactToolOutput` | boolean | `true` | Display tool outputs (like directory listings and file reads) in a compact, structured format. |
| `ui.hideBanner` | boolean | `false` | Hide the application banner |
| `ui.hideContextSummary` | boolean | `false` | Hide the context summary (GEMINI.md, MCP servers) above the input. |
| `ui.footer.items` | array | `undefined` | List of item IDs to display in the footer. Rendered in order |
| `ui.footer.showLabels` | boolean | `true` | Display a second line above the footer items with descriptive headers (e.g., /model). |
| `ui.footer.hideCWD` | boolean | `false` | Hide the current working directory in the footer. |
| `ui.footer.hideSandboxStatus` | boolean | `false` | Hide the sandbox status indicator in the footer. |
| `ui.footer.hideModelInfo` | boolean | `false` | Hide the model name and context usage in the footer. |
| `ui.footer.hideContextPercentage` | boolean | `true` | Hides the context window usage percentage. |
| `ui.hideFooter` | boolean | `false` | Hide the footer from the UI |
| `ui.collapseDrawerDuringApproval` | boolean | `true` | Whether to collapse the UI drawer when a tool is awaiting confirmation. |
| `ui.showMemoryUsage` | boolean | `false` | Display memory usage information in the UI |
| `ui.showLineNumbers` | boolean | `true` | Show line numbers in the chat. |
| `ui.showCitations` | boolean | `false` | Show citations for generated text in the chat. |
| `ui.showModelInfoInChat` | boolean | `false` | Show the model name in the chat for each model turn. |
| `ui.showUserIdentity` | boolean | `true` | Show the signed-in user's identity (e.g. email) in the UI. |
| `ui.useAlternateBuffer` | boolean | `false` | Use an alternate screen buffer for the UI, preserving shell history. Requires restart: Yes |
| `ui.renderProcess` | boolean | `true` | Enable Ink render process for the UI. Requires restart: Yes |
| `ui.terminalBuffer` | boolean | `false` | Use the new terminal buffer architecture for rendering. Requires restart: Yes |
| `ui.useBackgroundColor` | boolean | `true` | Whether to use background colors in the UI. |
| `ui.incrementalRendering` | boolean | `true` | Enable incremental rendering for the UI. This option will reduce flickering but may cause rendering artifacts. Only supported when useAlternateBuffer is enabled. Requires restart: Yes |
| `ui.showSpinner` | boolean | `true` | Show the spinner during operations. |
| `ui.loadingPhrases` | enum | `"off"` | What to show while the model is working: tips, witty comments, all, or off. Values: `"tips"`, `"witty"`, `"all"`, `"off"` |
| `ui.errorVerbosity` | enum | `"low"` | Controls whether recoverable errors are hidden (low) or fully shown (full). Values: `"low"`, `"full"` |
| `ui.customWittyPhrases` | array | `[]` | Custom witty phrases to display during loading. When provided, the CLI cycles through these instead of the defaults. |
| `ui.accessibility.enableLoadingPhrases` | boolean | `true` | @deprecated Use ui.loadingPhrases instead. Enable loading phrases during operations. Requires restart: Yes |
| `ui.accessibility.screenReader` | boolean | `false` | Render output in plain-text to be more screen reader accessible. Requires restart: Yes |

## Notes

- Source inconsistency: the table gives `ui.showCitations` a default of `false`, while the core overview page (https://geminicli.com/docs/core) says citations are "enabled by default but can be disabled with the ui.showCitations setting". Both are reproduced as written in the source.
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [general](./settings-general.md)
- [command-line-arguments](./command-line-arguments.md)

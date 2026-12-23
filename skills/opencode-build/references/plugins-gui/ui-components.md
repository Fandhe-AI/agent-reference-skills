---
source: https://opencode.ai/docs/build/plugins/gui/#widgets
---

# Widgets and native views

Standard controls that follow the active desktop theme, and nodes that show heavy built-in surfaces.

## Signature / Usage

Standard controls follow the active desktop theme.

```ts
ui.col({ gap: 10 }, [
  ui.tabs({
    value: tab,
    variant: "underline",
    items: [
      { id: "overview", label: "Overview" },
      { id: "files", label: "Files" },
    ],
    onChange: view.Handler((ev) => {
      tab = ev.value ?? "overview"
      changed.Fire()
    }),
  }),
  ui.progressBar({ value: 78, max: 100, tone: "success", height: 6 }),
  ui.slider({
    key: "strength",
    label: "Strength",
    value: strength,
    min: 0,
    max: 1,
    step: 0.05,
    showValue: true,
    onChange: view.Handler((ev) => {
      strength = ev.numberValue ?? strength
      changed.Fire()
    }),
  }),
])
```

| Node | Notes |
| --- | --- |
| `ui.tabs`, `ui.collapsible`, `ui.progressBar` | Tabs, disclosure sections, and determinate or indeterminate progress bars |
| `ui.slider` | Emits `{ numberValue, committed }` from `onChange` so `UiEvent.value` stays a `string` |
| `ui.table` | Controlled data table with sticky header and row selection; sorting is owned by your code |
| `ui.tree` | Expandable tree view with selection and toggle callbacks |
| `ui.chart` | `line`, `bar` (plots `series[0]`), and `sparkline`; `onHover` fires on `line` and `bar` only |
| `ui.segmented`, `ui.badge` | `showLabels` on segmented controls; variants and icons on badges |
| `ui.icon` | `spin` and `essential` (rotates at 30 fps) |
| `ui.surface` | `captureKeys` forwards keys to the plugin except OS quit shortcuts |
| `ui.field` | Multiline auto-grow and `onPaste` (not wired on the native-window `filter` variant) |
| `ui.markdown` | Mermaid diagrams, `onLink`, and `selectable` |

### Native views

Heavy built-in surfaces use dedicated nodes backed by handles from host services such as `Terminal.Create` or
`Workspace.OpenDocument`.

Adapted (not in the official docs): `Terminal.Create` gets the required `directory`, and `ui.terminalSurface` gets the terminal as `session`.

```ts
const Terminal = ctx.GetService("Terminal")
const pty = Terminal.Create({ directory })

ui.terminalSurface({ session: pty, w: "full", h: 240 })
```

Available native nodes are `ui.terminalSurface`, `ui.browserSurface`, `ui.codeView`, `ui.diffView`, `ui.fileTree`,
`ui.genUi`, and `ui.embed` (desktop only).

## Options / Props

### Native nodes

Heavy engines stay native in the host. JavaScript plugins compose them as opaque nodes and drive them through services.

| Node | Engine | Stays native | Moves to JS |
| --- | --- | --- | --- |
| `ui.code` | Code view syntax highlighter | Tokenizing, theme color mapping, line numbers and optional wrapping | Code text, language, wrapping and display limits |
| `ui.markdown` | Markdown renderer with Mermaid diagrams | Parsing and AST caching, paragraph shaping, code fences, Mermaid layout | What to show, streaming state, highlights |
| `ui.virtualList` | Virtualized rows | Viewport windowing, height cache, scroll anchoring, incremental mounting | Row count, version and each row's content |
| `ui.terminalSurface` | Terminal emulator over the server's PTY stream | VT parsing, scrollback, cell grid, IME and key encoding, the PTY stream | Tabs and their titles, commands, the + menu row, the narrow view |
| `ui.terminalTabLabel` | The terminal's rename | Double-click and the label's menu rename it in a field over the title | The title it shows |
| `ui.browserSurface` | Embedded browser engine | The out-of-process browser, GPU texture sharing, the DevTools transport, input forwarding | Address bar, history, element picker notes, commands, MCP tools |
| `ui.codeView` | Code view with an asynchronous highlighter | Highlighting, the line buffer, the virtualized gutter, selection, find in file | Tab routing, breadcrumb header, line links, viewer choice, MCP tools |
| `ui.diffView` | Diff engine and code view | Hunk layout, intraline diffing, highlighting, virtualized hunks, comment anchors | Source switcher, totals, split and unified toggle, contracts, MCP tools |
| `ui.fileTree` | Tree model | Tree flattening, file icons, keyboard navigation | Folder loading, filter input, expanded state, open and context menus |
| `ui.panelSidebar` | Pointer capture | The resize drag and the width it leaves | Whether it shows and what it holds |
| `ui.openInButton` | The system's app registry | Finding installed apps and their marks, launching them, the remembered choice | Which path it opens |
| `ui.officePages` | Office engines and a GPU vector renderer | Layout, the page column, scenes drawn at the display's scale, near-viewport loading, zoom | Opening the file, its binary placeholder, the words |
| `ui.officeSheet` | Office engines and a GPU vector renderer | Frames of the sheet drawn as it scrolls, headers, the selection (click, Shift-click, drag, header and corner presses, Excel's keys), copying cells as tab-separated text and an HTML table, and the cell text screen readers read | Opening the file, the sheet tabs, the words |
| `ui.genUi` | UI outline renderer | Outline parsing, widget primitives and their motion | Which blocks render, through `AddCodeBlock` |
| `ui.embed` | Embedded browser engine | Out-of-process isolated private web surface, GPU texture sharing, URL policy enforcement and input forwarding | Panel, dialog, slot or floating window composition and embed lifecycle orchestration |
| `ui.perfChart` | Rune vector shape renderer | Frame/alloc/tape bars, analytic vertical gradients, p99.5 polylines, stage donut annulus triangles and process memory area sparklines | Layout, axis text labels, stage legend rows, controls and memo revision keys |

### Terminal service

Terminal sessions on the server, for `ui.terminalSurface`. Halves: window, app. Requires capability: `"terminal"`.

| Member | Type | Description |
| --- | --- | --- |
| `.Create` | `(spec: TerminalSpec) => PtySession` | Starts a terminal session. |
| `.Attach` | `(id: string) => PtySession \| null` | Reattaches to a running session by id. |
| `.List` | `(sessionId: string, open?: string[]) => TerminalInfo[]` | Session `sessionId`'s terminals in strip order. Until the server lists them, the stored tabs `open` names, hidden; after a list that failed, those tabs shown. |
| `.Available` | `() => boolean` | This window can start terminals: its server has them and the window isn't read-only. |
| `.New` | `(sessionId?: string) => void` | Starts a terminal in the session (the routed one by default) and opens its tab beside its others, or where Settings place a first one; it takes the keyboard. |
| `.Toggle` | `() => void` | `terminal.toggle`: a new terminal when the routed session has none; the active terminal's pane hides while its tab shows; otherwise its tab opens and takes the keyboard. |
| `.Select` | `(sessionId: string, id: string, focus: boolean) => void` | Makes terminal `id` the session's active one, and with `focus` gives it the keyboard. |
| `.OpenAsync` | `(sessionId: string, newTerminal?: boolean) => Promise<TerminalOpened>` | Shows session `sessionId`'s terminal tab, starting a terminal when `newTerminal` or it has none, and leaves the keyboard where it was. Async (`Promise`). |

### TerminalSpec

A terminal session to start on the server.

| Field | Type | Description |
| --- | --- | --- |
| `directory` | `string` | The workspace folder. |
| `cwd` | `string \| undefined` | The shell's working folder. Defaults to `directory`. |
| `title` | `string \| undefined` | Its initial title. |
| `command` | `string \| undefined` | A program to run instead of the user's shell. |
| `args` | `string[] \| undefined` | Its arguments. |

### PtySession

A terminal session for `ui.terminalSurface`.

| Member | Type | Description |
| --- | --- | --- |
| `.Id` | `string` | The server's id for it. |
| `.Title` | `() => string` | Its title, as the shell sets it. |
| `.Running` | `() => boolean` | Its process has not exited. |
| `.Write` | `(text: string) => void` | Types text into it. |
| `.Close` | `() => void` | Ends it. |
| `.Exited` | `Signal<[number \| undefined]>` | Fires with the exit code as its process exits. |
| `.TitleChanged` | `Signal<[string]>` | Fires with the new title. |

## Notes

- Adapted from the official docs: the native view example calls `Terminal.Create({ cwd: directory })` and passes `terminal: pty`. The type declarations at v2.6.7 require `directory` (`cwd` is optional and defaults to it) and name the property `session`, so the official example does not type-check.
- `ui.table` is capped at 64 columns and 2,000 rows, and `ui.tree` at a depth of 32 and 2,000 visible nodes.
- The plugin API reference lists the props of every node (`UiTabsProps`, `UiSliderProps`, `UiTableProps` and so on).
- Experimental: the GUI plugin API may change between releases.
- Source: https://opencode.ai/docs/build/plugins/gui/#widgets (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/api.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- Source: https://github.com/anomalyco/opencode/blob/v2.6.7/packages/desktop/crates/opencode-plugin-spec/docs/writing-a-plugin.md (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)
- OpenCode GUI plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Build UI](./build-ui.md)
- [Browser and embeds](./embeds.md)
- [Review changes](./review-changes.md)
- [Capabilities](./capabilities.md)

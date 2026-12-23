# winapp CLI: UI Automation

`winapp ui` inspects and interacts with running Windows app UIs from the terminal, built on Windows UI Automation (UIA). It works with WPF, WinForms, Win32, and WinUI 3 apps, with limited support for Electron and basic support for Flutter; no test project or SDK reference is needed. Most commands drive the app through UIA patterns. The exceptions inject real OS-level input ([input commands](./winapp-cli-ui-input.md)). Screenshots and video are covered in [screenshot and record](./winapp-cli-ui-capture.md).

## Signature / Usage

```bash
# Connect to any app and see its UI tree
winapp ui inspect -a notepad

# Find specific elements
winapp ui search Button -a notepad

# Activate an element
winapp ui invoke Close -a notepad

# Take a screenshot
winapp ui screenshot -a notepad
```

Scope a query with `--root`, `--type`, and `--class-name`:

Adapted (not in the official docs): the `<dialog-HWND>` placeholder is written as the dummy value `123456`, because shells parse `<` and `>` as redirection. Get the real HWND from `winapp ui list-windows`.

```powershell
winapp ui search "Welcome to MyApp" -a myapp --root MailRow --type Text --class-name TextBlock
winapp ui get-value Subject -w 123456 --root MailRow --type TextBox
winapp ui get-property Subject -a myapp --root MailRow --type Edit --property Value
winapp ui wait-for Subject -a myapp --root MailRow --type Edit --value "Ready" --timeout 10000
winapp ui invoke Open -w 123456 --type Button
winapp ui set-value "Text editor" "hello" -a notepad --type Document

# No text selector: --type and --class-name can be the whole query
winapp ui search --class-name CalendarSurface -a myapp
winapp ui click --class-name CalendarSurface -a myapp
```

Perform one specific operation on exactly the selected element:

Adapted (not in the official docs): `<dialog-HWND>` is written as the dummy value `123456` here too.

```powershell
winapp ui invoke SettingsCategory -a myapp --action select
winapp ui invoke AgreeCheckbox -a myapp --action toggle-on --json
winapp ui invoke SizeComboBox -a myapp --action expand
winapp ui invoke Open -w 123456 --root Actions --type Button --class-name Button --action invoke
winapp ui invoke SubmitButton -a myapp
```

Smoke test in CI (each `wait-for` asserts through its exit code):

Adapted (not in the official docs): added `Assert-ExitCode` so that a failed command stops the script. PowerShell keeps running after a native command returns a non-zero exit code.

```powershell
function Assert-ExitCode([string]$Step) {
    if ($LASTEXITCODE -ne 0) { throw "$Step failed with exit code $LASTEXITCODE" }
}

# Launch
$app = winapp run .\build-output --detach --json | ConvertFrom-Json
Assert-ExitCode "Launch"

# Verify app loaded
winapp ui wait-for "Main Page" -a $app.ProcessId -t 30000
Assert-ExitCode "Wait for main page"

# Interact and assert
winapp ui invoke "Add Item" -a $app.ProcessId
Assert-ExitCode "Add item"
winapp ui set-value "Item Name" "Test Item" -a $app.ProcessId
Assert-ExitCode "Set item name"
winapp ui invoke "Save" -a $app.ProcessId
Assert-ExitCode "Save"
winapp ui wait-for "Test Item" -a $app.ProcessId -t 5000              # assert item appeared in list
Assert-ExitCode "Wait for item"
winapp ui wait-for "Save" -a $app.ProcessId --gone -t 3000            # assert save dialog closed
Assert-ExitCode "Wait for save dialog to close"
```

Optional last step, only on a runner with an unlocked, interactive desktop (`screenshot` can fail without one):

Adapted (not in the official docs): split from the smoke test above, so that a runner without a usable desktop can skip it. It uses `$app` and `Assert-ExitCode` from that script.

```powershell
# Visual verification
winapp ui screenshot -a $app.ProcessId -o smoke-test.png
Assert-ExitCode "Screenshot"
```

## Options / Props

| Command | What it does |
|---------|--------------|
| `status` | Connect to an app and show connection info |
| `inspect` | View the element tree; `--depth N`, `--interactive`, `--ancestors <sel>`, `--hide-disabled`, `--hide-offscreen` |
| `search <text>` | Find matching elements; `--max N` limits results; non-invokable matches surface the nearest invokable ancestor |
| `get-property <selector>` | Read properties, including pattern state and whole-document text formatting; `--property` / `-p` names are case-sensitive |
| `get-value <selector>` | Read the value: TextPattern → ValuePattern → SelectionPattern → Name |
| `screenshot [selector]` | Capture PNG ([details](./winapp-cli-ui-capture.md)) |
| `record` | Record a window or element region to H.264 MP4 ([details](./winapp-cli-ui-capture.md)) |
| `invoke <selector>` | Activate an element through UIA patterns; `--action` picks one operation |
| `click` | Mouse click at an element or `--at x,y` ([details](./winapp-cli-ui-input.md)) |
| `drag <from> <to>` | Mouse drag between selectors or screen points ([details](./winapp-cli-ui-input.md)) |
| `touch` | Synthetic touch gestures ([details](./winapp-cli-ui-input.md)) |
| `pen` | Synthetic pen taps and ink strokes ([details](./winapp-cli-ui-input.md)) |
| `hover` | Move the mouse over an element or point ([details](./winapp-cli-ui-input.md)) |
| `send-keys <keys>` | Synthetic keyboard input ([details](./winapp-cli-ui-input.md)) |
| `set-value <selector> <value>` | Programmatic write: ValuePattern → RangeValuePattern → LegacyIAccessible; no keystrokes |
| `focus [selector]` | Focus a control; without a selector, restore and activate the window |
| `scroll-into-view <selector>` | Scroll an element into the visible area |
| `wait-for <selector>` | Poll for an element or value; `--timeout` / `-t` (milliseconds), `--gone`, `--value`, `--property`, `--contains`; exit 0 on match, 1 on timeout |
| `scroll <selector>` | `--direction` / `--to` use `ScrollPattern`; `--wheel` / `--wheel-horizontal` inject wheel input ([details](./winapp-cli-ui-input.md)); pass exactly one |
| `get-focused` | Show the element that has keyboard focus in the app |
| `list-windows` | List visible windows, including popups and dialogs; `--show-hidden` |
| `yield` | Release a workflow's UI turn early |

| Targeting / global option | Description |
|---------------------------|-------------|
| `-a <name\|pid\|title>` | Process name (partial match), window title, or PID; lists candidates with HWNDs when several windows match |
| `-w <hwnd>` | Specific window, in decimal or `0x` hex; stable across title changes |
| `--root <selector>` | Search only descendants of one uniquely matching root |
| `--type <control-type>` | UIA control type, ignoring case; the only aliases are `TextBox` → `Edit` and `TextBlock` → `Text` |
| `--class-name <literal>` | Whole UIA `ClassName`, ignoring case (not a substring, wildcard, or regex) |
| `--on sandbox` | Run the command in Windows Sandbox; keep it on every guest command |
| `--json` | Structured output |
| `--quiet` | Suppress informational output |

| `invoke --action` | Operation |
|-------------------|-----------|
| `invoke` | InvokePattern.Invoke |
| `select` | SelectionItemPattern.Select |
| `toggle` | TogglePattern.Toggle, exactly once |
| `toggle-on` / `toggle-off` | Read ToggleState; change only if needed, then verify |
| `expand` / `collapse` | ExpandCollapsePattern.Expand / Collapse |

## Notes

### Framework support

- Electron exposes the Chromium tree: `search` is limited, and `invoke` and `set-value` vary by app. Flutter has only basic `inspect` and `search`, minimal `invoke`, and no `set-value`. `screenshot` works for both.

### Selectors and filters

- An **AutomationId** is shown directly when unique and is the most stable selector. A **semantic slug** (`prefix-name-hash`, e.g. `btn-close-d1a0`) is generated otherwise; the hash detects a replaced element ("Element may have changed. Re-run inspect."). Plain text is a case-insensitive substring search on Name / AutomationId.
- When a text selector matches several elements, single-element commands choose: an exact AutomationId match, then the only element whose Name is exactly the text (ignoring case), then the only invokable element. Otherwise they list the matches with slugs.
- `--root`, `--type`, and `--class-name` work on `inspect`, `search`, `get-property`, `get-value`, `wait-for`, `invoke`, `set-value`, `click`, `focus`, `hover`, `scroll`, `scroll-into-view`, `screenshot`, `record`, `touch`, and `pen`, but not on `drag` or `send-keys --target`. The selector and every filter must match the same element.
- With filters, every command except `search` needs exactly one match and fails with `ambiguous_selector` otherwise. `--root` alone is not a query. For `set-value` with filters only, pass `""` as the selector.
- Filtered queries use UIA's Control View, the view `inspect` shows.

### invoke, set-value, focus

- `--action` never tries another pattern or an invokable ancestor, even if the requested action fails. Without `--action` and without filters, `invoke` tries InvokePattern, TogglePattern, SelectionItemPattern, then ExpandCollapsePattern, with an invokable-ancestor retry when needed.
- v0.9.0: if the element has the pattern but the call fails inside the app (for example its Click handler threw), `invoke` stops, exits with code `2`, and reports `invoke_failed` with the HRESULT under `--json`.
- `set-value` cannot write to WinUI 3 `RichEditBox` or WPF `RichTextBox` (read-only Text pattern); use `send-keys`, which needs an unlocked, foregrounded desktop.
- `focus` restores a minimized window first and needs an unlocked, interactive desktop. If it fails with `foreground_not_target`, activate the window manually and check for a blocking dialog.
- `get-focused --json` returns `hasFocus:false` when no focused element can be verified as belonging to the target.
- `get-text` is listed in the usage reference as another name for `get-value`.

### Concurrent workflows

- Arbitration is always on: commands that touch the physical desktop take a turn, and read-only commands (`status`, `list-windows`, `inspect`, `search`, `get-property`, `get-value`, `get-focused`, `wait-for`) never wait. A process that cannot access `%USERPROFILE%\.winapp` still runs, but without taking turns, and prints a warning.
- `set-value`, `scroll-into-view`, `scroll --direction` / `--to`, and `record` wait for the turn but do not take the desktop. `invoke`, `click`, `drag`, `hover`, `scroll --wheel` / `--wheel-horizontal`, `touch`, `pen`, `focus`, `send-keys`, and `screenshot` take it exclusively.
- To keep the desktop across commands, pass the same `WINAPP_UI_WORKFLOW_ID` to each. A workflow with an id keeps its turn if the next command starts within four seconds. Run `winapp ui yield` when finished:

```powershell
$env:WINAPP_UI_WORKFLOW_ID = [guid]::NewGuid().ToString()

winapp ui invoke File -a notepad
winapp ui click "Save As..." -a notepad
winapp ui set-value txt-filename-a1b2 "notes.txt" -a notepad
winapp ui yield                      # done — a waiting workflow starts now, not in four seconds
```

- `yield` without `WINAPP_UI_WORKFLOW_ID` fails with `invalid_arguments`; with a command of the same workflow still running it fails with `ui_turn_busy`.

### Sandbox, DevTools, CI

- To keep automation off your desktop, add `--on sandbox` to the run and UI commands:

```powershell
winapp run . --on sandbox --detach
winapp ui inspect --on sandbox -a MyApp
winapp ui invoke --on sandbox SubmitButton -a MyApp
```

- v0.9.0 docs: `inspect` and `search` leave the DevTools in-app toolbar out of results, but other UI Automation tools (Narrator, Appium, WinAppDriver, etc.) still see it. For your own UI tests, run the app with `winapp run . --devtools off`.
- In `--json` mode, a `search` with no match and a timed-out `wait-for` still write a parseable envelope to stdout and return exit code 1.
- Adapted from the official docs: the CI smoke test checks `$LASTEXITCODE` after every command. In the official example a timed-out `wait-for` in the middle does not stop the script, so a later successful command can hide the failure. The screenshot is a separate, optional step.
- Adapted from the official docs: `<dialog-HWND>` was replaced with the dummy value `123456`.
- Chain PowerShell commands with `;`, not `&&`: PowerShell's `&&` can freeze when a native CLI writes to stderr or uses ANSI escape sequences.
- `winapp ui` is a direct CLI, unlike WinAppDriver / Appium, which use a WebDriver server and session.
- `dump` is not a command; the official page uses `winapp ui dump` as an example of an unknown command (exit code 1 with suggestions).
- The Learn page for this topic matches the v0.8.0 CLI docs; items marked v0.9.0 come from the CLI repository.
- Source: https://github.com/microsoft/winappCli/blob/v0.9.0/docs/ui-automation.md (tag v0.9.0; fetched 2026-12-23).
- Source: https://github.com/microsoft/winappCli/blob/v0.9.0/docs/usage.md (`get-text`; fetched 2026-12-23).
- Source: https://learn.microsoft.com/en-us/windows/apps/dev-tools/winapp-cli/ui-automation (fetched 2026-12-23).

## Related

- [winapp CLI: UI input commands](./winapp-cli-ui-input.md)
- [winapp CLI: screenshot and record](./winapp-cli-ui-capture.md)
- [UI Testing with WinAppDriver / Appium](./ui-testing-winappdriver.md)
- [winapp CLI: Package-Identity Debugging](./winapp-cli-debugging.md)
- [Running Windows App Tests in CI](./ci-testing.md)

# AI-Assisted Testing

The `winapp ui` commands and the `winui-ui-testing` skill let an AI agent inspect, interact with, and validate a WinUI 3 app's UI, describing what it sees in natural language so you can iterate without writing test harness code first.

## Signature / Usage

```powershell
dotnet run
```

Then ask the agent a natural-language question, for example: "Look at the running app and report whether the Save button is visible and enabled when the form is empty." The agent uses `winapp ui inspect` and `winapp ui screenshot` to examine the app and respond. Tree inspection and screenshots alone don't establish keyboard reachability or screen reader usability.

Starter prompt for generating a formal test:

```text
Write an xUnit UI test for my WinUI 3 app that:
1. Launches the app with dotnet run
2. Verifies the main window title is "My App"
3. Clicks the button with AutomationId "SaveButton"
4. Verifies a success message appears
Use the winapp ui commands for element interaction.
```

Set AutomationIds so `winapp ui click` can target elements reliably:

```xml
<Button AutomationProperties.AutomationId="SaveButton"
        Content="Save" />
<TextBox AutomationProperties.AutomationId="TitleInput" />
```

Starter prompt for a combined automated and manual accessibility check:

```text
Check the running app's main user task:
1. Inspect the UI Automation tree for interactive controls and meaningful
   images without suitable accessible names.
2. Complete the task using actual keyboard input, not UI Automation
   invocation. Use Tab, Shift+Tab, control-specific arrow keys, and
   activation keys as appropriate.
3. Record the observed focus sequence, visible focus indication, task
   outcome, and focus restoration after closing dialogs or flyouts.
4. Report expected versus actual behavior and prioritize the findings.
   Mark checks that weren't performed as not tested or blocked.
   Don't infer keyboard reachability from tree inspection.
```

CI workflow (GitHub Actions, Windows runner):

Adapted (not in the official docs): `actions/checkout` and `actions/setup-dotnet` are pinned to commit SHAs instead of the mutable `@v4` tags.

```yaml
name: UI tests
on: [push, pull_request]
jobs:
  ui-test:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4
      - name: Setup .NET
        uses: actions/setup-dotnet@67a3573c9a986a3f9c594539f4ab511d57bb3ce9 # v4
        with:
          dotnet-version: '9.0.x'
      - name: Install winapp CLI
        run: winget install --id Microsoft.WinAppCli --silent --accept-package-agreements --accept-source-agreements --disable-interactivity
      - name: Build
        run: dotnet build
      - name: Run UI tests
        run: dotnet test --filter Category=UITest
```

## Options / Props

| Command | What it does |
|---------|--------------|
| `winapp ui inspect` | Dumps the accessibility tree of the running app |
| `winapp ui screenshot` | Captures a screenshot of the app window |
| `winapp ui click <selector>` | Clicks a button or selects an item |
| `winapp ui invoke <selector>` | Invokes the default action on a control |
| `winapp ui search <text>` | Searches the element tree by name or AutomationId |
| `winapp ui set-value <selector> <value>` | Sets the value of a TextBox or ComboBox |

## Notes

- The `winui-ui-testing` skill is included in the `winui@awesome-copilot` plugin; if you installed the plugin during the official quickstart setup, no additional install is required. This is a Copilot-plugin skill, unrelated to Claude Code Agent Skills (SKILL.md) in this repository.
- The generated tests use `winapp ui` commands as the interaction layer, so they run without a separate UI automation framework.
- `winapp ui` commands interact with the live accessibility tree of a running process. Tests must launch the app as part of the test setup (or in a `TestInitialize` step) and close it in teardown.
- The CI tests require a graphical session; use a Windows runner with `runs-on: windows-latest`.
- Caveat (from the winapp CLI: UI Automation page, not stated on this official page): `winapp ui click`, `hover`, `drag`, `touch`, `pen`, `scroll --wheel` / `--wheel-horizontal` and `send-keys --via send-input` inject real OS-level input and fail with `no_interactive_desktop` on a locked or non-interactive desktop; `focus` also needs an unlocked, interactive desktop. A `windows-latest` runner alone does not guarantee an unlocked interactive desktop, so for such commands use a runner configured with an interactive session, and for ordinary CI prefer the UIA-based commands (`invoke`, `wait-for`, `search`, `set-value`, `inspect`).
- Adapted from the official docs: the CI example pins `actions/checkout` and `actions/setup-dotnet` to the commit SHAs of the v4 tags (resolved 2026-11-14) instead of the mutable `@v4` tags.
- The WinGet ID in the official CI example is `Microsoft.WinAppCli`.
- For the keyboard step of the starter prompt, have the agent use `winapp ui send-keys --via send-input` on an unlocked, interactive desktop. The default `post-message` transport does not reach WinUI 3 / UWP controls: the keys are dropped while the command still exits 0 (from the winapp CLI documentation, not stated on this official page).
- Use `winapp ui inspect` as a first pass over exposed names, types, states, and AutomationIds. It does not exercise Tab navigation, control-specific keyboard interaction, focus restoration, or screen reader announcements, and invoking a control through UI Automation does not prove a keyboard user can reach and activate it.
- An `AutomationId` is a test identifier, not an accessible name. Inspect the name exposed to assistive technologies as well.
- Also check with Accessibility Insights for Windows and test names, roles, states, and dynamic updates directly with Narrator. If the agent can't observe the assistive technology output, record that limitation and have a tester perform the check rather than marking it passed.
- Full command reference, selectors, and exit codes are in the winapp CLI: UI Automation, UI input, and screenshot and record pages; this page covers only the AI-agent workflow.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/ai-assisted/testing (page ms.date 2026-12-14; fetched 2026-12-23).

### Review visual design separately

Functional tests don't establish visual quality. Start with the Windows design guidelines, then review the app against the applicable guidance:

| Area | What to review |
|------|----------------|
| Hierarchy and grouping | Typography, alignment, spacing, and primary actions; have a person review whether the design communicates the intended tasks clearly |
| Layout and scaling | Representative narrow, default, and wide windows; text scaling separately from display scaling, including long labels and filenames |
| Themes and interaction states | Light, Dark, and high-contrast themes, including focus, selection, disabled, and error states; custom graphics as well as standard controls |
| Data and operation states | Empty, populated, loading, error, and canceled states; status and essential information understandable without color alone |

For each check, record the app build, settings, steps, expected result, observed result, and supporting screenshot or assistive technology observation. Keep passed, failed, not tested, and blocked outcomes distinct. Screenshots, tree inspection, and automated checks complement human review; none alone establishes that the app follows every design guideline or is fully accessible.

## Related

- [winapp CLI: UI Automation](./winapp-cli-ui-automation.md)
- [Test Your Windows App Before You Ship](./test-before-you-ship.md)
- [Running Windows App Tests in CI](./ci-testing.md)
- [UI Testing with WinAppDriver / Appium](./ui-testing-winappdriver.md)

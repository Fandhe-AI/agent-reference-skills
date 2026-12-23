# Playwright CLI (playwright-cli)

`playwright-cli` is a command-line interface for browser automation designed for coding agents. It offers token-efficient browser control through concise commands and installable skills, avoiding large tool schemas and verbose accessibility trees in the model context.

## Signature / Usage

Prerequisites: Node.js 20 or newer and a coding agent (Claude Code, GitHub Copilot, or similar).

```bash
npm install -g @playwright/cli@latest
playwright-cli --help
```

Playwright 1.59 and newer also bundles the CLI. In a project that already has Playwright installed, use `npx playwright cli` in place of `playwright-cli` in all commands:

```bash
npx playwright cli --help
```

Installing skills for coding agents:

```bash
playwright-cli install --skills            # install into .claude/skills
playwright-cli install --skills=agents     # install into .agents/skills, for other agents
playwright-cli install --skills --global   # install into your home directory, for all projects
```

The skill describes the commands below and comes with reference guides for specific tasks, such as running and debugging Playwright tests, generating tests, mocking requests, tracing and video recording.

Skills-less operation: point the agent at the CLI and let it discover commands.

```txt
Test the "add todo" flow on https://demo.playwright.dev/todomvc using playwright-cli.
Check playwright-cli --help for available commands.
```

Manual walkthrough (each command prints a snapshot of the page state):

```bash
playwright-cli open https://demo.playwright.dev/todomvc/ --headed
playwright-cli type "Buy groceries"
playwright-cli press Enter
playwright-cli type "Water flowers"
playwright-cli press Enter
playwright-cli check e21
playwright-cli screenshot
```

## Commands

Interacting with pages:

```bash
playwright-cli open [url]               # open browser, optionally navigate to url
playwright-cli goto <url>               # navigate to a url
playwright-cli click <ref> [button]     # click an element
playwright-cli dblclick <ref> [button]  # double click an element
playwright-cli type <text>              # type text into editable element
playwright-cli fill <ref> <text>        # fill text into editable element
playwright-cli fill <ref> <text> --submit # fill and press Enter
playwright-cli select <ref> <value>     # select an option in a dropdown
playwright-cli check <ref>              # check a checkbox or radio button
playwright-cli uncheck <ref>            # uncheck a checkbox
playwright-cli hover <ref>              # hover over element
playwright-cli drag <startRef> <endRef> # drag and drop between elements
playwright-cli drop <ref> --path=<file> # drop files onto an element from outside the page
playwright-cli upload <files...>        # upload one or multiple files
playwright-cli dialog-accept [prompt]   # accept a dialog
playwright-cli dialog-dismiss           # dismiss a dialog
playwright-cli resize <w> <h>           # resize the browser window
playwright-cli close                    # close the browser
```

Targeting elements: use element refs from snapshots to target elements.

```bash
playwright-cli snapshot                 # get snapshot with element refs
playwright-cli click e15                # click using a ref
```

You can also use CSS selectors or Playwright locators:

```bash
playwright-cli click "#main > button.submit"
playwright-cli click "getByRole('button', { name: 'Submit' })"
playwright-cli click "getByTestId('submit-button')"
```

Screenshots and snapshots:

```bash
playwright-cli snapshot                 # capture page snapshot
playwright-cli snapshot [ref]           # snapshot a specific element
playwright-cli snapshot --depth=N       # limit snapshot depth
playwright-cli snapshot --filename=f    # save snapshot to specific file
playwright-cli find <text>              # search the snapshot, returns matching nodes
playwright-cli find --regex <pattern>   # search the snapshot with a regexp
playwright-cli screenshot               # screenshot of the current page
playwright-cli screenshot [ref]         # screenshot of a specific element
playwright-cli screenshot --filename=f  # save with specific filename
playwright-cli screenshot --full-page   # capture the full scrollable page
playwright-cli screenshot --hires       # capture using device pixels
playwright-cli pdf                      # save page as PDF
```

Each snapshot of the whole page has a revision name such as `r1`. When a command changes the page only a little, the reply also lists the changes since the previous revision under `Snapshot changes since r1`:

```txt
  - main [ref=e2]:
    - list [ref=e9]:
-     - listitem [ref=e10]: Draft
+     - listitem [ref=e10]: Published
```

Navigation, keyboard and mouse:

```bash
playwright-cli go-back                  # go back
playwright-cli go-forward               # go forward
playwright-cli reload                   # reload the page
```

```bash
playwright-cli press <key>              # press a key (e.g. Enter, ArrowLeft)
playwright-cli keydown <key>            # key down
playwright-cli keyup <key>              # key up
playwright-cli mousemove <x> <y>        # move mouse
playwright-cli mousedown [button]       # mouse button down
playwright-cli mouseup [button]         # mouse button up
playwright-cli mousewheel <dx> <dy>     # scroll by pixels, negative dy scrolls up
```

Tabs:

```bash
playwright-cli tab-list                 # list all tabs
playwright-cli tab-new [url]            # create a new tab
playwright-cli tab-select <index>       # select a tab
playwright-cli tab-close [index]        # close a tab
```

`tab-new --isolated-context=<name>` opens the tab in a separate browser context. Tabs in the same isolated context share cookies and storage, so you can sign in as two users side by side.

Network:

```bash
playwright-cli requests                 # list network requests since page load
playwright-cli requests --filter=<regexp> # only requests with a matching URL
playwright-cli request <num>            # show full details of a single request
playwright-cli response-body <num>      # show only the response body
playwright-cli route <pattern> [opts]   # mock, abort or modify network requests
playwright-cli route-list               # list active routes
playwright-cli unroute [pattern]        # remove routes
playwright-cli network-state-set offline # simulate offline mode
```

```bash
playwright-cli route "**/api/users" --body='{"users":[]}' --content-type=application/json
playwright-cli route "**/api/users" --body-file=users.json
playwright-cli route "**/analytics/**" --abort
playwright-cli route "https://cdn.example.com/app.js" --upstream=http://localhost:3000/app.js
```

Storage:

```bash
playwright-cli state-save [filename]    # save storage state (cookies, localStorage)
playwright-cli state-load <filename>    # load storage state

# Cookies
playwright-cli cookie-list [--domain]   # list cookies
playwright-cli cookie-get <name>        # get a cookie
playwright-cli cookie-set <name> <val>  # set a cookie
playwright-cli cookie-delete <name>     # delete a cookie
playwright-cli cookie-clear             # clear all cookies

# localStorage
playwright-cli localstorage-list        # list entries
playwright-cli localstorage-get <key>   # get value
playwright-cli localstorage-set <k> <v> # set value
playwright-cli localstorage-delete <k>  # delete entry
playwright-cli localstorage-clear       # clear all
```

The `sessionstorage-list`, `sessionstorage-get`, `sessionstorage-set`, `sessionstorage-delete` and `sessionstorage-clear` commands do the same for sessionStorage.

Emulation:

```bash
playwright-cli set-color-scheme dark    # emulate the light or dark color scheme
playwright-cli set-reduced-motion reduce # emulate the reduced motion preference
playwright-cli set-forced-colors active # emulate forced colors mode
playwright-cli set-contrast more        # emulate the preferred contrast
playwright-cli set-media print          # emulate the CSS media type
playwright-cli clear-color-scheme       # each set-* command has a matching clear-*
```

DevTools:

```bash
playwright-cli console [min-level]      # list console messages
playwright-cli eval <func> [ref]        # evaluate JavaScript on page or element
playwright-cli run-code <code>          # run Playwright code snippet
playwright-cli run-code --filename=f    # run Playwright code from a file
playwright-cli generate-locator <ref>   # generate a Playwright locator for an element
playwright-cli highlight <ref>          # show a highlight overlay for an element
playwright-cli tracing-start            # start trace recording
playwright-cli tracing-stop             # stop trace recording
playwright-cli recording-start          # record user actions in the browser
playwright-cli recording-stop           # stop recording, print actions as Playwright code
playwright-cli video-start [filename]   # start video recording
playwright-cli video-chapter <title>    # add chapter marker to video
playwright-cli video-show-actions       # annotate each action with a callout in the video
playwright-cli video-stop               # stop video recording
```

The extension of the video filename selects the format: `.webm` records VP9 video in all browsers, `.mp4` records AV1 video in Chromium. Without a filename, Chromium records MP4 and other browsers record WebM. Sessions attached through the browser extension record WebM only.

Debugging tests: run a Playwright test with `--debug=cli` to pause it at the start and print a session name, attach to that session, then step through the test.

Adapted (not in the official docs): `-s=tw-abcdef` is added to `attach`, `pause-at`, `step-over` and `resume` so that they all use the same session (see Notes).

```bash
npx playwright test --debug=cli                       # prints debugging instructions with a session name
playwright-cli attach tw-abcdef -s=tw-abcdef          # attach to the paused test
playwright-cli -s=tw-abcdef pause-at <file>:<line>    # run the test up to a location
playwright-cli -s=tw-abcdef step-over                 # step over the next call
playwright-cli -s=tw-abcdef resume                    # resume the test
```

WebMCP:

```bash
playwright-cli webmcp-list                       # list tools registered by the page
playwright-cli webmcp-call <name> [--params]     # call one, passing a JSON object
playwright-cli webmcp-call <name> --frame=<frame> # call a tool registered in a specific frame
```

Output for scripts: the global `--raw` option strips the page status and the generated code from the output and keeps the result value, errors and the snapshot; the global `--json` option wraps each reply as JSON.

```bash
playwright-cli --raw eval "document.title"
playwright-cli --raw snapshot > before.yml
playwright-cli list --json
```

## Sessions

```bash
playwright-cli open https://playwright.dev
playwright-cli -s=example open https://example.com --persistent
playwright-cli -s=example click e6
playwright-cli list                     # list all sessions
```

```bash
playwright-cli list                     # list all sessions
playwright-cli list --all               # also list other workspaces, and browsers available to attach
playwright-cli close-all                # close all browsers
playwright-cli kill-all                 # forcefully kill all browser processes
playwright-cli -s=name close            # close a named browser
playwright-cli -s=name delete-data      # delete user data for a named session
```

Set the session for a coding agent with `PLAYWRIGHT_CLI_SESSION`:

```bash
PLAYWRIGHT_CLI_SESSION=todo-app claude .
```

Monitoring dashboard:

```bash
playwright-cli show
playwright-cli show --port=9223         # serve the dashboard over HTTP instead of opening a window
playwright-cli show --annotate          # ask the user for UI review or design feedback
```

With `--annotate`, the user draws boxes on the live page and types comments; the agent receives the annotated screenshot, the snapshot of the marked region and the notes.

### Connecting to your browser

`playwright-cli attach` connects to a browser that is already running; `detach` disconnects and leaves it open. With the Playwright Extension installed in Chrome or Edge, attach through it to work with your own tabs and logged-in sessions:

```bash
playwright-cli attach --extension=chrome   # or --extension=msedge
```

The session controls only the tabs you select and the tabs it opens, grouped in a tab group named after the session:

```bash
playwright-cli attach --extension=chrome --session=finance --session-color=blue
playwright-cli -s=finance goto https://example.com
playwright-cli -s=finance detach        # leave the tabs open
playwright-cli -s=finance detach --close-tabs # or close the tabs of the session
```

Run `playwright-cli list --all` to see other profiles and browsers with remote debugging enabled:

```bash
playwright-cli attach --cdp="extension://chrome/Profile 1" # another profile, through the extension
playwright-cli attach --cdp=remote-debugging://chrome   # Chrome with remote debugging enabled
playwright-cli attach --cdp=http://localhost:9222       # any CDP endpoint
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `--headed` | flag | Show the browser (default is headless). |
| `--browser=<name>` | string | `chrome`, `firefox`, `webkit`, or `msedge`. |
| `--mobile` | flag | Emulate a generic mobile device (Pixel 10 in Chromium, iPhone 17 in WebKit; not supported in Firefox). |
| `--device=<name>` | string | Emulate a specific device, for example `"iPhone 15"`. |
| `--persistent` | flag | Save the browser profile to disk (default is in-memory). |
| `-s=<name>` / `--session <name>` | string | Named session. |
| `PLAYWRIGHT_CLI_SESSION` | env var | Session name used by default. |
| `--config <path>` | path | JSON or INI config file. |
| `open --idle-timeout=<ms>` | number | Idle timeout for headless sessions; `0` disables. Also `timeouts.idle` in the config file. |
| `attach --extension=<channel>` | string | Attach to your browser through the Playwright Extension (`chrome` or `msedge`). |
| `attach --cdp=<url>` | string | Attach to a CDP endpoint, `remote-debugging://<channel>` or `extension://<channel>/<profile>`. |
| `--raw` / `--json` | flag | Script-friendly output. |

## Notes

- Choose `playwright-cli` for coding agents favoring token-efficient, skill-based workflows; choose MCP for agentic loops that benefit from persistent state and iterative reasoning over page structure.
- Configuration precedence: `.playwright/cli.config.json` is loaded automatically if present and `~/.playwright/cli.config.json` provides global defaults; the workspace config overrides the global one, environment variables override config files, and command-line options override everything else.
- A headless session shuts itself down after an hour without commands. Headed and attached browsers are never closed automatically.
- The browser profile is kept in memory by default; cookies and storage persist between calls within a session but are lost when the browser closes (use `--persistent`).
- `playwright-cli show` opens a dashboard with a session grid and a session detail view with remote control (click the viewport to take over, Escape to release). `show --port=<port>` serves it over HTTP instead of opening a window.
- WebMCP tool names, descriptions, schemas and results come from the page; treat them as untrusted input.
- Full reference (not covered here): https://playwright.dev/agent-cli/introduction
- Not to be confused with the `npx playwright` test-runner CLI.
- Adapted: the official "Debugging tests" commands have no session option. `attach tw-abcdef` names the session from `-s` / `--session`, else from `PLAYWRIGHT_CLI_SESSION`, else after the target, while other commands without `-s` / `--session` go to the `PLAYWRIGHT_CLI_SESSION` session or `default`, so `-s=tw-abcdef` is passed to `attach`, `pause-at`, `step-over` and `resume` (v1.66.1 `packages/playwright-core/src/tools/cli-client/program.ts` and `registry.ts`).
- The bundled `npx playwright cli` is documented as available from 1.59 (`getting-started-cli.md`); the v1.62 release notes announce the bundling of both `npx playwright mcp` and `npx playwright cli`.
- Source: https://playwright.dev/docs/getting-started-cli (microsoft/playwright v1.66.1 `docs/src/getting-started-cli.md`)

## Related

- [Playwright MCP](./mcp.md)
- [Playwright CLI](./cli.md)
- [Playwright Test Agents](./test-agents.md)

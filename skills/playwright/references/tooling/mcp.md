# Playwright MCP

The Playwright MCP server (`@playwright/mcp`) provides browser automation through the Model Context Protocol, letting LLMs interact with web pages using structured accessibility snapshots. It works with VS Code, Cursor, Windsurf, Claude Desktop, and any other MCP client, with no vision models required.

## Signature / Usage

Prerequisites: Node.js 20 or newer and an MCP client.

Standard configuration:

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": [
        "@playwright/mcp@latest"
      ]
    }
  }
}
```

Client-specific installation:

```bash
# VS Code
code --add-mcp '{"name":"playwright","command":"npx","args":["@playwright/mcp@latest"]}'

# Claude Code
claude mcp add playwright npx @playwright/mcp@latest

# Codex
codex mcp add playwright npx "@playwright/mcp@latest"
```

Cursor: `Cursor Settings` -> `MCP` -> `Add new MCP Server`, command type with `npx @playwright/mcp@latest`. Claude Desktop: use the standard config above. Other clients: the standard configuration works with most MCP clients, including Windsurf, Cline, Copilot CLI, Gemini CLI, Goose, Kiro, opencode, and others. Consult your client's MCP documentation for where to place the config.

First interaction:

```txt
Navigate to https://demo.playwright.dev/todomvc and add a few todo items.
```

## Core Features

### Accessibility snapshots

Tools return a structured snapshot of the page's accessibility tree (not pixels). The LLM uses the element refs to act on the page:

```txt
- heading "todos" [level=1]
- textbox "What needs to be done?" [ref=e5]
- listitem:
  - checkbox "Toggle Todo" [ref=e10]
  - text: "Buy groceries"
```

Each snapshot has a revision name such as `r1`. When an action changes the page only a little, the response also lists the changes since the previous revision:

```txt
  - listitem:
-   - checkbox "Toggle Todo" [ref=e10]
+   - checkbox "Toggle Todo" [checked] [ref=e10]
```

On a large page, the `browser_find` tool searches the snapshot for text or a regular expression and returns only the matching nodes with their refs.

### Core tools

- Navigation: open URLs and go back in history.
- Clicking and typing: click, type, fill forms, select dropdowns.
- Screenshots: current page or specific elements.
- Keyboard and mouse: press keys, hover, drag and drop.
- Files: upload files through a file chooser, or drop files and data onto an element.
- Dialogs: accept or dismiss.
- Tabs: create, close, switch.
- Waiting: wait for text to appear or disappear.
- Emulation: resize the window, switch the color scheme and other media features.
- Network and console: list the requests of the page and of its service workers since page load, look at the headers and body of a single request, read console messages.

- Running Playwright code with `browser_run_code_unsafe`:

```txt
Run this Playwright code to verify the todo count:
async (page) => {
  const count = await page.getByTestId('todo-count').textContent();
  return count;
}
```

- WebMCP tools: pages can register tools through the experimental WebMCP API; tools of the current tab are offered as MCP tools named `webmcp_<tool>`.

### Opt-in capabilities

Network mocking, storage and other tool groups are not on by default. Enable them with `--caps`:

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": [
        "@playwright/mcp@latest",
        "--caps=network,storage"
      ]
    }
  }
}
```

| Capability | Tools |
| --- | --- |
| `network` | Mock, abort or modify requests that match a URL pattern, and simulate offline mode |
| `storage` | Save and restore the storage state; read and change cookies, localStorage and sessionStorage |
| `devtools` | Record traces and videos, record user actions as code, highlight elements, ask the user to annotate the page |
| `testing` | Generate locators and verify that elements, text and values are present |
| `vision` | Click, move and drag the mouse by coordinates, for elements that are not in the snapshot |
| `pdf` | Save the page as PDF |

## Options / Props

Command-line arguments passed in `args`:

| Name | Type | Description |
| --- | --- | --- |
| `--headless` | flag | Run headless. Default is headed. |
| `--browser=<name>` | string | `chrome`, `firefox`, `webkit`, or `msedge`. |
| `--user-data-dir` | path | Override the persistent profile location. |
| `--isolated` | flag | Each session starts fresh; load initial state with `--storage-state`. |
| `--storage-state` | path | Initial storage state for an isolated session. |
| `--extension` | flag | Connect to existing browser tabs via the Playwright Extension. |
| `--profile-dir-name` | string | Browser profile the extension connects to, for example `"Profile 2"`. |
| `--session-name` / `--session-color` | string | Name and color of the extension tab group. |
| `--caps=<list>` | string | Opt-in tool groups: `network`, `storage`, `devtools`, `testing`, `vision`, `pdf`. |
| `--device=<name>` / `--mobile` | string / flag | Device emulation (`--mobile`: Pixel 10 in Chromium, iPhone 17 in WebKit). |
| `--init-script` / `--init-page` | path | JavaScript evaluated in every page before the page's own scripts / TypeScript file that receives the Playwright page object. |
| `--host <host>` / `--allowed-hosts` | string | Listen address of the HTTP server (localhost by default) and the host names that clients use to reach it. |
| `--idle-timeout=<ms>` | number | Close the browser after this long without tool calls; `0` disables. |
| `--config <path>` | path | JSON config file (browser options, context options, network rules, timeouts, ...). |
| `--port <n>` | number | Start a standalone HTTP-transport server (e.g. `--port 8931`). |
| `--cdp-endpoint` | string | Attach to a running browser: a CDP endpoint URL, or `remote-debugging://chrome`. |
| `--shared-browser-context` | flag | Share one browser context across clients. |

Environment variable: `PLAYWRIGHT_MCP_PING_TIMEOUT_MS` sets the HTTP heartbeat timeout in ms (default five seconds, `0` disables).

Standalone server client config:

```json
{
  "mcpServers": {
    "playwright": {
      "url": "http://localhost:8931/mcp"
    }
  }
}
```

### Connecting to your browser

With the Playwright Extension installed in Chrome or Edge, pass `--extension`:

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": [
        "@playwright/mcp@latest",
        "--extension"
      ]
    }
  }
}
```

On the first tool call, the browser opens a page where you approve the connection and select the tabs that the client can control. The client reaches only these tabs and the tabs it opens.

### Initial page state

Pass `--init-script` with a JavaScript file that is evaluated in every page before the page's own scripts, or `--init-page` with a TypeScript file that receives the Playwright page object:

```js
export default async ({ page }) => {
  await page.context().grantPermissions(['geolocation']);
  await page.context().setGeolocation({ latitude: 37.7749, longitude: -122.4194 });
};
```

### Docker

The `mcr.microsoft.com/playwright/mcp` image runs the server with headless Chromium:

```json
{
  "mcpServers": {
    "playwright": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "--init", "--pull=always", "mcr.microsoft.com/playwright/mcp"]
    }
  }
}
```

## Notes

- Playwright MCP is not a security boundary. Options such as `--allowed-origins`, `--blocked-origins` and `--secrets`, and the file access limited to the workspace by default, guard against mistakes of the LLM, not against a deliberate attack. Rely on the permissions of your MCP client.
- The HTTP server listens on localhost. `--host 0.0.0.0` listens on all interfaces; list the client-facing host names in `--allowed-hosts`, and restrict network access to the port (the docs describe no authentication for it).
- A persistent profile can be used by one browser at a time. To run several MCP clients in the same workspace in parallel, start the additional clients with `--isolated` or with their own `--user-data-dir`.
- Full reference (not covered here): https://playwright.dev/mcp/introduction
- The `mcpServers` JSON shape is client-specific; what is common across clients is the server command (`npx`) and args (`@playwright/mcp@latest`). For example, Codex registers MCP servers in `config.toml` under `[mcp_servers.<name>]` or via `codex mcp add` (see the openai-codex skill).
- Profile modes: persistent (default; stored in `ms-playwright/mcp-{channel}-{workspace-hash}` in the platform cache directory), isolated (`--isolated`), browser extension (`--extension`).
- Idle timeout: a headless browser launched by the server is closed after an hour without tool calls. Headed browsers and browsers attached over `--cdp-endpoint` or `--extension` are never closed automatically; an explicit timeout on attached browsers only disconnects. With `--isolated`, in-memory cookies and storage are lost on an idle close.
- `browser_run_code_unsafe` runs arbitrary JavaScript in the Playwright server process and is RCE-equivalent; enable it only for trusted MCP clients.
- WebMCP tool names, descriptions, schemas and results come from the page; treat them as untrusted input. WebMCP is enabled by default in Playwright MCP and `--no-webmcp` disables it (v1.64).
- Playwright bundles the MCP server, runnable with `npx playwright mcp` (v1.62).
- Full config schema: `config.d.ts` in the microsoft/playwright-mcp repository.
- This is the MCP (tool-schema, persistent-state) route. For token-efficient, skill-based agent workflows, see the `playwright-cli` page.
- Source: https://playwright.dev/docs/getting-started-mcp (microsoft/playwright v1.66.1 `docs/src/getting-started-mcp.md`)
- With `--isolated`, cookies and storage kept in memory are lost on an idle close. Each client has its own timer: the context of an idle client is closed while other clients keep working, and the browser is closed once no client has a context (v1.65 docs).

## Related

- [Playwright CLI (playwright-cli)](./playwright-cli.md)
- [Playwright Test Agents](./test-agents.md)
- [Playwright CLI](./cli.md)

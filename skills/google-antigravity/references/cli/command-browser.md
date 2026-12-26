---
source: https://antigravity.google/docs/commands/browser
---

# /browser

Hand a web task to the `browser` subagent to open pages, interact with your running app, inspect console and network activity, capture screenshots, and verify visual fixes.

## Signature / Usage

```prompt
/browser Open http://localhost:3000/dashboard, verify that the analytics charts render, and report any console errors
```

App example:

```prompt
/browser Open http://localhost:3000, resize to a 390px-wide mobile viewport, verify the navigation drawer opens and closes, and capture a screenshot of each state
```

More examples:

```prompt
/browser Reload http://localhost:5173/settings and confirm the save button is no longer disabled after editing the display name
```

```prompt
/browser Go to http://localhost:3000/checkout, add any item to the cart, and report the full text and stack of any console errors
```

```prompt
/browser Load http://localhost:3000 with a Slow 3G network profile and a 375px viewport, then screenshot the hero section once it finishes loading
```

```prompt
/browser Open the Astro docs for content collections and summarize how to define a schema with zod
```

## Options / Props

| Capability | Built-in browser (App, eligible accounts) | Chrome DevTools MCP (CLI, IDE, and App Chrome fallback) |
| --- | --- | --- |
| **Navigate and manage tabs** | Open URLs, wait for pages, and run multiple `browser` subagents in parallel isolated tabs. | Open a URL, create or close pages, switch tabs, and wait for elements or text. |
| **Interact with the page** | Click, double-click, right-click, hover, drag, scroll, press keys, type text, select options, and upload or download approved files, with live cursor visualization and **Stop** takeover. | Click, hover, drag, press keys, type text, fill fields or forms, upload files, and handle dialogs. |
| **Inspect state** | Capture page snapshots and screenshots, and read console messages and sanitized network requests. | Capture accessibility snapshots and screenshots, list console messages and network requests, and record optional interaction videos (MP4 in Antigravity CLI `v1.5.9+`). |
| **Debug, profile, and emulate** | Resize the viewport and verify live hot-reload changes without external setup. | Evaluate JavaScript (`evaluate_script`), run performance traces and Lighthouse audits, take heap snapshots, and emulate slow networks or CPU throttling. |

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions, Antigravity IDE (IDE `v2.6.0+`, VS Code extension `v1.9.0+`, local workspaces). In Google Cloud-managed Gemini Enterprise, browser access is off by default: until an administrator turns on **Browser access** in **Gemini Enterprise > Settings > AI developer tools** in the Google Cloud console, the built-in browser and `/browser` are unavailable and Chrome DevTools MCP tools, including the Chrome DevTools plugin, fail with a permission error. In the Gemini Admin Console (Google Workspace pay-as-you-go, Gemini Team plans, and Gemini Enterprise plans managed there), **Browser** is enabled by default unless an administrator turns it off.
- Typing `/browser` makes the main agent delegate to the `browser` subagent in its own isolated context window. In the App the built-in side-panel browser is used with no setup on personal Google Accounts, Google Workspace pay-as-you-go and Gemini Team plans, Gemini Enterprise (when **Browser access** is enabled by your administrator), and unmanaged Google Cloud pay-as-you-go projects; on these accounts plain-language prompts also start `browser` subagents automatically.
- The CLI, IDE workspaces, free-tier or unmanaged Google Workspace accounts in the App (without Workspace pay-as-you-go, Gemini Team, Gemini Enterprise, or a connected Google Cloud project), and older App builds use the Chrome DevTools MCP server (started automatically via `npx`, or the App's bundled Node.js) to control a running local Google Chrome `v144+` on the same machine as the workspace (not over remote SSH, Dev Container, or cloud workstation sessions; in an SSH window it connects to Chrome on the remote host). Chrome must already be running; it doesn't need to be signed in. This MCP usage is Antigravity-internal and separate from MCP setups in Claude Code, OpenAI Codex, or OpenCode.
- Set up Chrome: ensure Node.js is installed (CLI/IDE), open Chrome `v144+`, go to `chrome://inspect/#remote-debugging`, and turn on **Allow remote debugging for this browser instance**. If off, Antigravity shows **Remote Debugging Required**; click **Allow** within 60 seconds when Chrome asks.
- In the CLI press Alt + J or run `/agents` to switch into the subagent's conversation, or Ctrl + K to approve a site request.
- App settings (`v2.30.0+`): **Settings** > **Browser** > **Browser Subagent**: **Browser Actuation Rules** (Execute URLs, Download files; see https://antigravity.google/docs/ide/allowlist-denylist) and **Browser Javascript Execution Policy** (Chrome DevTools MCP only): **Request Review** (default), **Always Proceed**, **Disabled**.
- Describe a clear end condition in the task so the subagent knows when to return.
- Source: https://antigravity.google/docs/commands/browser (retrieved 2026-12-26)

## Related

- [command-btw.md](./command-btw.md)
- [reference-slash-commands.md](./reference-slash-commands.md)

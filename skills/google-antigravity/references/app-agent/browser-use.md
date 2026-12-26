---
source: https://antigravity.google/docs/browser
---

# Browser use

The agent can open web pages, interact with your running application, inspect console errors and failed network requests, take screenshots, and verify visual fixes before finishing a task.

## Signature / Usage

In the Antigravity App, when signed in with a personal Google Account, a Google Workspace pay-as-you-go, Gemini Team, or Gemini Enterprise plan (with **Browser access** enabled), or a connected Google Cloud pay-as-you-go project, you don't need to set up Chrome or type a slash command first: describe what you want verified and the main agent starts a `browser` subagent automatically in the built-in browser:

```prompt
Playtest Annual billing with promo code LAUNCH15 on http://localhost:5174/checkout, fix any bug you hit, and verify the updated total in the browser.
```

Invoke `/browser` explicitly to direct a request straight to the browser subagent:

```prompt
/browser Open http://localhost:3000, switch to a 390px mobile viewport, verify that the navigation drawer opens and closes cleanly, and report any console errors.
```

In the Antigravity CLI, after connecting Chrome, run `/browser` followed by the task and a clear completion check:

```prompt
/browser Open http://localhost:3000/dashboard, verify that the analytics charts render, and report any console or failed network requests.
```

## Options / Props

### Availability by surface or mode

| Surface or mode | Availability |
| --- | --- |
| **Built-in browser and browser agent** _(Antigravity App)_ | Available on macOS, Windows, and Linux with zero external browser setup for **personal Google Accounts** (Free, Plus, Google AI Pro, Google AI Ultra), **Google Workspace pay-as-you-go** and **Gemini Team plans** (`v2.40.0+`, enabled by default unless turned off by your administrator), **Gemini Enterprise** (`v2.41.0+`, when **Browser access** is enabled by your administrator), and unmanaged **Google Cloud pay-as-you-go** projects (`v2.41.0+`). Unavailable on free-tier or unmanaged Google Workspace accounts (without Workspace pay-as-you-go, Gemini Team, Gemini Enterprise, or a connected Google Cloud project) and SSH windows. For cloud runs, see Remote Agents. |
| **Chrome DevTools subagent** (`/browser`) | Available in **Antigravity CLI**, on free-tier or unmanaged Google Workspace accounts and older **Antigravity App** builds (unless disabled by your administrator), and in local workspaces in **Antigravity IDE** and the **Google Antigravity VS Code extension**. |
| **Antigravity Mobile** _(Android, iOS, iPadOS)_ | Tap **Watch live** on running `browser` cards (Cloud and Remote Control); tap **Take control** / **Hand back** (Android) or **Take Control** / **Hand Back** (iOS/iPadOS) on paired Remote Control hosts to interact or sign in. |

### Compare browser modes

| Capability | Antigravity App (built-in browser, eligible accounts) | Antigravity CLI and App Chrome fallback (`/browser`) | Antigravity IDE `v2.6.0+` & VS Code `v1.9.0+` (IDE browser) |
| --- | --- | --- | --- |
| **Browser engine & setup** | Built-in side-panel browser (zero external browser or Node.js setup) | Local Google Chrome (`v144+`) via Chrome DevTools MCP (`npx` / Node.js in CLI; bundled runtime in App) | Local Google Chrome (`v144+`) via Chrome DevTools MCP (`npx` / Node.js; local workspaces) |
| **How to start** | Plain-language prompts (auto-invoked) or `/browser <task>` | `/browser <task>` | `/browser <task>` |
| **Parallel browser subagents** | Yes, each in its own isolated built-in browser tab | Single active Chrome debugging connection per instance | Single active Chrome debugging connection per instance |
| **Cookie and sign-in profile** | Isolated persistent profile per Antigravity account, with pause-and-resume login handoff | Your running Google Chrome profile | Your running Google Chrome profile |
| **Visual playback and artifacts** | Watch live in the side panel with animated cursor and **Stop** button; ask the agent to save screenshots as artifacts | Screenshots in subagent steps and optional session recordings (MP4 in Antigravity CLI `v1.5.9+`) | Screenshots and optional WebM browser recordings |
| **DevTools profiling & Lighthouse** | Console errors and sanitized failed/recent network requests | Full DevTools performance traces, Lighthouse audits, heap snapshots, network/CPU throttling, and `evaluate_script` | Full DevTools performance traces, Lighthouse audits, console/network logs, throttling, and `evaluate_script` (per JS policy) |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web, IDE extensions, Antigravity IDE.

### Availability across surfaces and accounts

- Which accounts and builds get the built-in browser agent, the Chrome DevTools subagent, and Antigravity Mobile controls is listed in the **Surface or mode** table above.
- The manual built-in browser is available in the Antigravity App on personal Google Accounts, Google Workspace pay-as-you-go, Gemini Team, and Gemini Enterprise plans (with **Browser access** enabled), and connected Google Cloud pay-as-you-go projects. Free-tier or unmanaged Google Workspace accounts without Workspace pay-as-you-go, Gemini Team, Gemini Enterprise, or a connected Google Cloud project don't include the built-in browser.
- Antigravity IDE doesn't include a built-in browser and always runs browser tasks in your local Google Chrome when you invoke `/browser`. In the IDE and the VS Code extension, plain-language prompts don't auto-launch the browser subagent.
- Check which browser backend is active: open **Settings** > **Browser** and look under **Browser Actuation Rules**. Accounts with the built-in browser active show "It runs in the built-in browser, so no separate browser install is needed." Free-tier or unmanaged Google Workspace accounts (without Workspace pay-as-you-go, Gemini Team, Gemini Enterprise, or a connected Google Cloud project) or older App builds show "Requires Google Chrome", and `/browser` connects to local Chrome. If your organization administrator disables **Browser access**, both the built-in browser and `/browser` are unavailable and **Settings** > **Browser** shows an administrator notice.
- For quick questions answered by static documentation text, the agent reads pages directly without opening a browser tab. It delegates to the `browser` subagent when a task needs live rendering, clicks or form input, responsive layout checks, visual screenshots, console or network inspection, or pages where you're signed in.

### Model usage

Each `browser` subagent runs in its own isolated context window so page snapshots and screenshots don't crowd your main conversation.

- Default model: browser subagents run on a Gemini Flash model by default. To run the browser subagent on a specific model from your model picker, ask for it in your prompt.
- Quota fallback: if Gemini Flash quota runs out or isn't available, the agent stops and asks how you want to proceed instead of switching to another model automatically.

### Antigravity CLI: connect Chrome

The `browser` subagent drives your local Google Chrome (version 144 or later) on the same machine through the Chrome DevTools MCP server (launched with `npx`):

1. Make sure Node.js (`npx` on your `PATH`) and Google Chrome (`v144+`) are installed on the machine where `agy` is running.
2. Open Google Chrome and go to `chrome://inspect/#remote-debugging`.
3. Turn on **Allow remote debugging for this browser instance**.
4. In your `agy` session, run `/browser` followed by the task and a clear completion check.
5. When Chrome prompts you to allow remote debugging, click **Allow** within 60 seconds.
6. Run `/agents` or press Alt + J to monitor the browser subagent or respond to site permission prompts, or press Ctrl + K to approve a pending request from your main conversation.

### Watch, browse alongside, and take over (Antigravity App)

The built-in browser lives in the side panel next to your conversation.

- Tab and cursor indicators: while an agent controls a tab, the tab's icon changes to an agent cursor arrow (with a spinning ring while a page loads). On the page, an animated cursor moves between targets, adapts for scrolling and typing, and displays a status pill describing the current step (or **Thinking…** while the subagent plans its next move).
- No focus theft: browser subagents run without taking keyboard focus away from your conversation box or other tabs. Scrolling or clicking inside an agent-controlled tab doesn't abort the run.
- Foreground tab protection: if you're actively reading a tab in the side panel when the agent starts browsing, new browser subagents open their own tabs in the background.
- Parallel tabs: the agent can launch multiple `browser` subagents concurrently. Each subagent owns its own dedicated tab and cannot navigate, inspect, or close another subagent's tab or tabs that you opened yourself.
- Stop and take over: click the red **Stop** button at the bottom of any agent-controlled tab to halt that browser subagent immediately and return the tab to your manual control (**Browser: you took over**). Stopping the main conversation also stops its active browser subagents.
- Sign in and resume: the built-in browser keeps an isolated, persistent cookie profile for each account you sign in with in Antigravity, separate from your Chrome profile. When a task hits Google Sign-In, a third-party OAuth or SSO provider (such as Microsoft, Apple, Okta, or Auth0), multi-factor authentication, a passkey prompt, or a CAPTCHA, the agent leaves the login page open in the tab, pauses, and asks you to finish signing in. Sign in directly in that tab, then reply in the conversation (for example, `Signed in, continue`) and the browser subagent reclaims the authenticated tab and picks up where it stopped.

### Antigravity IDE browser recordings

When the `/browser` subagent interacts with a page, such as clicking, typing, or filling in a form, Antigravity IDE can record those actions as a WebM video. Recording isn't guaranteed: sessions that only open pages or take screenshots don't produce a recording, and a session that interacts with a page might not produce one either. A produced recording is saved as `recording.webm` in the browser subagent's artifacts after the subagent finishes.

- Source: https://antigravity.google/docs/browser (retrieved 2026-12-26)

## Related

- [browser-safety.md](./browser-safety.md)
- [browser-built-in-manual.md](./browser-built-in-manual.md)
- [screenshots.md](./screenshots.md)
- [side-panel.md](./side-panel.md)
- Antigravity docs (plain text, other scopes): Browser command /browser (https://antigravity.google/docs/commands/browser), IDE browser (https://antigravity.google/docs/ide/browser), Remote Agents browser use (https://antigravity.google/docs/remote-agents#browser-use), Verification and guardrails (https://antigravity.google/docs/learn/verification-and-guardrails), Build a playable 3D browser world (https://antigravity.google/docs/learn/build-3d-browser-world)

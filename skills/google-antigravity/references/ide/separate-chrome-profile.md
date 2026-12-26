---
source: https://antigravity.google/docs/ide/separate-chrome-profile
---

# Chrome profile

Which browser profile the browser subagent uses depends on where it runs. Available on: Antigravity App, IDE extensions, Antigravity IDE.

## Signature / Usage

Connect the subagent to Chrome:

1. Open Google Chrome (version 144 or later).
2. Go to `chrome://inspect/#remote-debugging`.
3. Turn on **Allow remote debugging for this browser instance**.

```text
chrome://inspect/#remote-debugging
```

When the subagent connects, Chrome asks whether to allow remote debugging—click **Allow** within 60 seconds. Chrome must be running on the same local machine as your workspace (and in the Antigravity IDE or CLI, Node.js must be installed so `npx` is on your `PATH`).

## Options / Props

| Where the subagent runs | Profile behavior |
| --- | --- |
| Built-in browser in the Antigravity App (personal Google Accounts, Google Workspace pay-as-you-go, Gemini Team, and Gemini Enterprise plans (with **Browser access** enabled), and connected Google Cloud pay-as-you-go projects) | Runs directly inside the App's built-in side-panel browser rather than Google Chrome. Keeps an isolated, persistent cookie profile per Antigravity account, separate from Chrome. |
| Google Chrome via `/browser` (Antigravity IDE, Antigravity CLI, VS Code, and free-tier or unmanaged Google Workspace accounts in the Antigravity App) | Doesn't create a separate Chrome profile. Connects to the Google Chrome that's already running on your computer through Chrome's remote debugging and works in that browser. |

## Notes

- Because the Chrome-based `/browser` subagent works in your own Chrome, it shares the same cookies and sign-ins as your normal Chrome browsing. It can open pages on sites where you're signed in, so allow only the sites that you want it to act on.
- The Antigravity App's built-in browser opens web pages in the side panel with its own cookies and sign-ins for each account that you use in Antigravity, persisting across tabs and app restarts. To manage cookies by site or clear browsing history, cookies, and site data for your signed-in account, go to **Settings** > **Browser** (`v2.30.0+`) > **Built-in Browser** and click **Manage** or **Clear** next to **Browsing data**. To clear cookies and storage for a specific open site, click the connection security icon in the address bar and select **Cookies and site data** > **Clear cookies and site data**. The Antigravity IDE doesn't include a built-in browser.
- Source: https://antigravity.google/docs/ide/separate-chrome-profile (retrieved 2026-12-26)

## Related

- [browser](./browser.md)
- [allowlist-denylist](./allowlist-denylist.md)

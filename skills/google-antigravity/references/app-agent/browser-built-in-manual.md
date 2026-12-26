---
source: https://antigravity.google/docs/browser
---

# Built-in browser: manual use and settings

You can use the Antigravity App's built-in browser on personal Google Accounts, Google Workspace pay-as-you-go, Gemini Team, and Gemini Enterprise plans (with **Browser access** enabled), and connected Google Cloud pay-as-you-go projects to preview local servers, read docs next to your code, and send page context back to the agent; browser settings live in **Settings** > **Browser** (`v2.30.0+`).

## Signature / Usage

To open a local HTTP server in a built-in browser tab, include `http://`, such as:

```text
http://localhost:3000
```

Press Cmd + T (macOS) or Ctrl + T (Windows and Linux), or click **New Tab** (**+**) in the side panel, and choose **Browser** (or type a URL or search query directly into **Search or enter a URL**).

## Options / Props

### Opening links

| Action | How |
| --- | --- |
| Open in built-in browser | Click a link in an agent response or artifact. |
| Background built-in tab (`v2.30.0+`) | Hold Cmd (macOS) or Ctrl (Windows and Linux) while clicking a link, or middle-click it. |
| New foreground tab | Hold Cmd + Shift (macOS) or Ctrl + Shift (Windows and Linux). |
| System default external browser (`v2.30.0+`) | Hold Shift (or Option on macOS / Alt on Windows and Linux) while clicking a link. |

### Built-in browser settings

| Setting | Description |
| --- | --- |
| **Open Links In** | Choose whether clicking web links in chat opens them in the **Built-in Browser** (default) or your **External Browser**. |
| **Download Location** | View, **Change…**, or **Reset** the folder where built-in browser downloads are saved (`~/Downloads` by default). |
| **Browsing data** | Click **Manage** to open **Cookies by Site** and delete cookies for individual sites. Click **Clear** to open **Clear Browsing Data?** and clear **Browsing history** (visited URLs and address-bar autocomplete suggestions), **Cookies and other site data**, or both. |

### Browser subagent settings

| Setting | Description |
| --- | --- |
| **Browser Actuation Rules** | Click **Edit** to open **Browser Actuation Permissions**, where you can add **Allow**, **Ask**, or **Deny** rules under **Execute URLs** (sites the subagent may open) and **Download files** (sites the subagent may download from). |
| **Browser Javascript Execution Policy** | Shown when using Chrome DevTools MCP. Controls whether the Chrome-based `/browser` subagent asks before running `evaluate_script` (**Request Review**, default), runs without asking (**Always Proceed**), or blocks custom in-page scripts (**Disabled**). When the built-in browser agent is active, arbitrary in-page JavaScript execution isn't used, so this setting is hidden. |
| **Organization controls** | If your organization's administrator disables the browser subagent, the **Browser Subagent** section shows a notice instead of these controls. |

## Notes

- Available on: Antigravity App, on the accounts listed above. Free-tier or unmanaged Google Workspace accounts without Workspace pay-as-you-go, Gemini Team, Gemini Enterprise, or a connected Google Cloud project don't include the built-in browser.
- Toolbar controls: **Back**, **Forward**, and **Reload**; the connection security icon in the address bar shows TLS certificate details or **Cookies and site data** > **Clear cookies and site data** for that site (`v2.30.0+`); **Downloads** lists downloaded files; **Add screenshot to conversation** (the camera icon) attaches a snapshot of the visible viewport to your prompt; **Open in external browser**.
- Comment or quote selected text (`v2.30.0+`): select text on a page and right-click to choose **Comment** or **Quote**. **Comment** (or press C) attaches feedback anchored to the passage and sends it with your next message. **Quote** (or press Cmd + L on macOS / Ctrl + L on Windows and Linux) inserts the selected passage and page URL into your message box.
- Connect hardware devices (`v2.30.0+`): during manual browsing, sites that use WebUSB, WebHID, or Web Serial display a device picker below the address bar so you can choose a device and click **Connect**.
- To clear cookies and storage for a specific site, click the security icon in that site's address bar and choose **Cookies and site data** > **Clear cookies and site data**.
- For matching rules and enterprise domain restrictions, see the Allowlist and denylist page. For IDE browser settings (**Antigravity** > **Open Settings** > **Browser**), see the IDE browser overview.
- Source: https://antigravity.google/docs/browser (retrieved 2026-12-26)

## Related

- [browser-use.md](./browser-use.md)
- [browser-safety.md](./browser-safety.md)
- [side-panel.md](./side-panel.md)
- Antigravity docs (plain text, other scopes): Allowlist and denylist (https://antigravity.google/docs/ide/allowlist-denylist), IDE browser (https://antigravity.google/docs/ide/browser)

---
source: https://docs.grok.com/build/agents-window/agent/tools/browser
---

# Browser

Agent can control a web browser to test applications, audit accessibility, convert designs into code, and more, with full access to console logs and network traffic.

## Signature / Usage

```text
@browser Check color contrast ratios, verify semantic HTML and ARIA labels, test keyboard navigation, and identify missing alt text
```

```text
@browser Fill out forms with test data, click through workflows, test responsive designs, validate error messages, and monitor console for JavaScript errors
```

```text
@browser Analyze this design mockup, extract colors and typography, and generate pixel-perfect HTML and CSS code
```

```text
@browser Compare current UI against this design screenshot and adjust spacing, colors, and typography to match
```

## Options / Props

### Browser tools

| Tool | Description |
| --- | --- |
| Navigate | Visit URLs, follow links, go back and forward in history, and refresh pages. |
| Click | Click, double-click, right-click, and hover on any visible element. |
| Type | Fill out forms, submit data, and interact with form fields, search boxes, and text areas. |
| Scroll | Scroll to reveal additional content, find specific elements, and explore lengthy documents. |
| Screenshot | Capture visual representations of web pages. |
| Console Output | Read browser console messages, errors, and logs. |
| Network Traffic | Monitor HTTP requests and responses made by the page. Currently only available in the Agent panel, coming soon to the layout. |

### Approval modes (Agent Settings)

| Mode | Description |
| :--- | :---------- |
| **Manual approval** | Review and approve each browser action individually (recommended) |
| **Allow-listed actions** | Actions matching your allow list run automatically; others require approval |
| **Auto-run** | All browser actions execute immediately without approval (use with caution) |

## Notes

- Native integration: browser actions and screenshots are displayed in the chat, and the browser window appears in a separate window or an inline pane. Logs are written to files Agent can grep; screenshots are integrated with the file reading tool; Agent is prompted to detect running development servers and use the correct ports. No external tools need installing.
- Session persistence: cookies, `localStorage` / `sessionStorage`, and IndexedDB persist between Agent sessions, isolated per workspace.
- Security: runs as a secure web view controlled by an MCP server running as an extension. A random authentication token is generated before each browser session; each tab has a unique random ID; tokens regenerate for each new session. Browser tools require approval by default. Allow and block lists are under **Settings > Agents > Auto-Run** and give best-effort protection. Never use auto-run with untrusted code or unfamiliar websites.
- Recommended models: Grok Build recommends Sonnet 5.5 and Auto.
- Enterprise: browser controls are governed by the MCP allowlist or denylist. Enable via Settings Dashboard > **MCP Configuration** > toggle "browser features".
- Origin allowlist (must be enabled for your organization; contact your Grok Build account team): under **MCP Configuration** open **Browser origin allowlist** and enter origins one per line (for example `http://localhost:3000`, `https://internal.example.com`). Leave empty to allow all origins. When configured, the agent's `browser_navigate` tool only visits listed origins, MCP tools only run on listed origins, users can still navigate manually, and once the browser is on a non-allowed origin browser tools (click, type, navigate) are blocked. Edge cases: links from an allowed domain, redirects, and client-side navigation (`window.location`) to non-allowed origins succeed, so protection is best-effort.
- See the Web Development cookbook (https://docs.grok.com/build/agents-window/guides/web-development) for use with design systems and project management tools.
- Distinct from Claude Code, OpenAI Codex, and OpenCode browser tooling; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/agent/tools/browser (retrieved 2026-12-07)
- See also: MCP (https://docs.grok.com/build/agents-window/mcp)

## Related

- [Design mode](./design-mode.md)
- [Agent security](./agent-security.md)

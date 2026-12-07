---
source: https://antigravity.google/docs/ide/extensions/eclipse
---

# Eclipse

The Google Antigravity extension, available on the Eclipse Marketplace (https://marketplace.eclipse.org/content/google-antigravity), brings the Antigravity agent directly into Eclipse: delegate complex coding tasks, run multi-step agentic workflows, and review proposed file changes without leaving your Eclipse workspace.

## Signature / Usage

Installation:

1. Open Eclipse.
2. Click **Help** in the top menu bar, then select **Eclipse Marketplace…** from the drop-down menu.
3. Search for **Google Antigravity** (published by **Antigravity Eclipse Publisher**).
4. Click **Install** and finish the installation wizard.
5. Restart Eclipse when prompted. On first launch after installation, the **Antigravity** view opens automatically on the right side of the editor area. Confirm that you trust the project folders to continue.

To open or hide the **Antigravity** view at any time, select **Antigravity** > **Toggle Chat** in the top menu bar (or press Cmd + Option + E on macOS or Ctrl + Alt + K on Windows and Linux).

Snippet taken from https://antigravity.google/docs/ide/review-changes-editor (the Review changes in the editor page lists Eclipse among the supported surfaces):

```text
Alt+Enter
Alt+Shift+Enter
```

## Options / Props

| Account type | Sign-in |
| --- | --- |
| Individual accounts | Sign in with your personal Google Account. |
| Enterprise accounts | Select **Use Business Account**, then under **Business Account Sign In**: **Continue with Google Cloud** for standard Google Cloud, Google Workspace, or Cloud Identity accounts; or, for BYOID / Workforce Identity Federation (WIF), skip it, expand **Use Advanced SSO Config**, paste your administrator's provider resource name into **WIF Config**, and click **Sign In with SSO**. After authenticating in your browser, select your billing model and license (or **Google Cloud Project** and **Region** when prompted). |

## Notes

- **Prerequisites**: Eclipse 2026-06 or later on macOS, Linux, or Windows (https://www.eclipse.org/downloads/); a Google Account with any Antigravity plan (including the free tier) or an enterprise account enabled for Gemini Enterprise (https://antigravity.google/docs/enterprise).
- On first launch, follow the sign-in prompt in the Antigravity panel to authenticate in your browser. To switch accounts, change authentication methods, or configure AI model and MCP server preferences later, select **Antigravity** > **Settings…** in the top menu bar.
- See also Gemini Enterprise authentication (https://antigravity.google/docs/enterprise) and the Antigravity App overview (https://antigravity.google/docs/overview).
- Source: https://antigravity.google/docs/ide/extensions/eclipse (retrieved 2026-12-07)

## Related

- [extensions](./extensions.md)
- [agent-side-panel](./agent-side-panel.md)
- [review-changes-editor](./review-changes-editor.md)

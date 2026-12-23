---
source: https://antigravity.google/docs/ide/extensions/android-studio
---

# Android Studio

Antigravity inside the Android Studio Agent tool window.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/ide/extensions/acp (the command any ACP client runs to launch Antigravity CLI):

```bash
agy acp
```

In **Android Studio**, Antigravity is available directly from the ACP Registry (https://agentclientprotocol.com/get-started/registry).

### Prerequisites

Ensure that you meet the following prerequisites before installing the agent:

- **Android Studio**: An Android Studio release with Bring Your Own Agent (https://developer.android.com/studio/releases#bring-your-own-agent) (ACP) support.
- **Antigravity entitlement**: A Google Account with any Antigravity plan (including the free tier) or **Gemini Enterprise**.

### Installation and setup

To start a session:

1. Open the **Agent** tool window.
2. Click the agent picker at the top of the panel and choose **Google Antigravity**. If it isn’t installed yet, Android Studio installs it for you.
3. Sign in when prompted.
4. Type a prompt. The model and thinking level pickers appear below the prompt box.

You can also install and manage agents in **Settings > Tools > AI > Agents**, on the **Marketplace** tab. To learn more, refer to Bring Your Own Agent (https://developer.android.com/studio/releases#bring-your-own-agent) in the Android Studio documentation.

> **Note**: **Upgrading from an earlier ACP extension release?** Android Studio now runs on the Antigravity CLI ACP server (`agy acp`). Sign in once when prompted after updating; your existing conversations are imported automatically when you reopen them.

### Permissions and file access

Antigravity in Android Studio uses the Antigravity CLI permission model to control which files, directories, and tools the agent can access.

To configure allow/deny rules or restrict access to sensitive files, see [Antigravity CLI permissions](../customize/permissions-cli.md).

> **Note**: `.aiexclude` files are not used by the Antigravity agent’s built-in tools. Use Antigravity permission rules to restrict file access instead.

## Notes

- This page covers Antigravity as an ACP agent in Android Studio; for Android app development APIs see the android-* skills.
- Source: https://antigravity.google/docs/ide/extensions/android-studio (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.

## Related

- [ACP](./acp.md)
- [ACP authentication](./acp-authentication.md)
- [Extensions overview](./extensions.md)
- [Antigravity CLI permissions](../customize/permissions-cli.md)

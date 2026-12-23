---
source: https://antigravity.google/docs/ide/extensions/zed
---

# Zed

Antigravity in the Zed editor.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/ide/extensions/acp (running a local `agy` binary as a custom agent server in Zed `settings.json`):

```json
{
  "agent_servers": {
    "Antigravity": {
      "type": "custom",
      "command": "agy",
      "args": ["acp"]
    }
  }
}
```

Antigravity integrates directly into the **Zed** editor for high-performance, agentic editing within your native Rust-powered workflow.

### Prerequisites

Ensure that you meet the following prerequisites before installing the extension:

- **Zed**: Version 0.140.0 or later on macOS or Linux.
- **Antigravity entitlement**: A Google Account with any Antigravity plan (including the free tier) or **Gemini Enterprise**.

### Installation and setup

Complete the following steps to install Antigravity in Zed:

1. Open Zed.
2. Open the Command Palette (Cmd + Shift + P on macOS, Ctrl + Shift + P on Linux and Windows).
3. Enter `agent: open settings` and press Enter.
4. Navigate to **External Agents** > **Add** > **Install from Registry**.
5. Search for **Antigravity**.
6. Click **Install**.
7. Open the **Agent Panel**, click **+**, choose **Antigravity** under **External Agents**, and sign in when prompted with your Google Account or **Gemini Enterprise** credentials.

> **Note**: **Upgrading from an earlier ACP extension release?** Zed now runs on the Antigravity CLI ACP server (`agy acp`). Sign in once when prompted after updating; your existing conversations are imported automatically when you reopen them.

### Permissions and file access

Antigravity in Zed uses the Antigravity CLI permission model to control which files, directories, and tools the agent can access.

To configure allow/deny rules or restrict access to sensitive files, see [Antigravity CLI permissions](../customize/permissions-cli.md).

## Notes

- Source: https://antigravity.google/docs/ide/extensions/zed (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.

## Related

- [ACP](./acp.md)
- [ACP authentication](./acp-authentication.md)
- [Extensions overview](./extensions.md)
- [Antigravity CLI permissions](../customize/permissions-cli.md)

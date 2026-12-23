---
source: https://antigravity.google/docs/ide/extensions/jetbrains
---

# IntelliJ-based IDEs

Antigravity in IntelliJ-based IDEs, version 2026.2.1 or later.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/ide/extensions/acp (running a local `agy` binary as a custom agent in `~/.jetbrains/acp.json`):

```json
{
  "agent_servers": {
    "Antigravity": {
      "command": "/absolute/path/to/agy",
      "args": ["acp"]
    }
  }
}
```

Antigravity supports the full suite of **IntelliJ-based IDEs**—including IntelliJ IDEA, PyCharm, WebStorm, GoLand, CLion, Rider, and more—starting with version **2026.2.1+**.

### Prerequisites

Ensure that you meet the following prerequisites before installing the extension:

- **IntelliJ-based IDE**: Any IntelliJ-based IDE version 2026.2.1 or later on macOS, Linux, or Windows.
- **Antigravity entitlement**: A Google Account with any Antigravity plan (including the free tier) or **Gemini Enterprise**.

### Installation and setup

Complete the following steps to install the Antigravity extension:

1. Open your IntelliJ-based IDE.
2. Open **JetBrains AI** > **Settings** > **Agents**.
3. Search for **Antigravity**.
4. Click **Install**.
5. Open the **AI Chat** tool window, select **Antigravity** from the agent selector, and sign in when prompted with your Google Account or **Gemini Enterprise** credentials.

> **Note**: **Upgrading from an earlier ACP extension release?** JetBrains IDEs now run on the Antigravity CLI ACP server (`agy acp`). Sign in once when prompted after updating; your existing conversations are imported automatically when you reopen them.

### Permissions and file access

Antigravity in JetBrains IDEs uses the Antigravity CLI permission model to control which files, directories, and tools the agent can access.

To configure allow/deny rules or restrict access to sensitive files, see [Antigravity CLI permissions](../customize/permissions-cli.md).

## Notes

- Source: https://antigravity.google/docs/ide/extensions/jetbrains (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.

## Related

- [ACP](./acp.md)
- [ACP authentication](./acp-authentication.md)
- [Extensions overview](./extensions.md)
- [Antigravity CLI permissions](../customize/permissions-cli.md)

---
source: https://antigravity.google/docs/getting-started
---

# Install IDE Extensions and Antigravity IDE

Install the official Google Antigravity extension for your editor (VS Code, JetBrains, Android Studio, Visual Studio, Zed, Xcode, Eclipse), or download the standalone Antigravity IDE.

## Signature / Usage

Zed installs through the Command Palette command `agent: open settings`:

```text
agent: open settings
```

### Per-editor install

| Editor | Requirements | Install |
| --- | --- | --- |
| VS Code | Visual Studio Code 1.90 or later on macOS, Linux, or Windows. | [Install from VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=Google.google-antigravity). Open the Extensions sidebar (Cmd + Shift + X on macOS or Ctrl + Shift + X on Windows/Linux), search for **Google Antigravity**, and click **Install**. |
| JetBrains | Any IntelliJ-based IDE (IntelliJ IDEA, PyCharm, WebStorm, GoLand, CLion, Rider) version 2026.2.1 or later. | Open **JetBrains AI** > **Settings** > **Agents**, search for **Antigravity**, and click **Install**. |
| Android Studio | An Android Studio release with [Bring Your Own Agent](https://developer.android.com/studio/releases#bring-your-own-agent) (ACP) support. | Open the **Agent** tool window, click the agent picker at the top of the panel, and choose **Google Antigravity** (or install it from **Settings** > **Tools** > **AI** > **Agents** on the **Marketplace** tab). |
| Visual Studio | Visual Studio 2026 (version 17.8 or higher) on Windows 10/11. | [Download from Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=Google.GoogleAntigravity). Navigate to **Extensions** > **Manage Extensions**, search for **Google Antigravity**, click **Download**, and restart Visual Studio to complete the VSIX installation. |
| Zed | Zed version 0.140.0 or later on macOS or Linux. | Open the Command Palette (Cmd + Shift + P / Ctrl + Shift + P), run `agent: open settings`, and navigate to **External Agents** > **Add** > **Install from Registry** to install **Antigravity**. |
| Xcode | Xcode 27 beta 6 or later on macOS. | Open **Xcode** > **Settings** (Cmd + ,), select the **Intelligence** panel, and click **Get** next to **Antigravity**. |
| Eclipse | Eclipse 2026-06 or later on macOS, Linux, or Windows. | [Install from Eclipse Marketplace](https://marketplace.eclipse.org/content/google-antigravity). Select **Help** > **Eclipse Marketplace...**, search for **Google Antigravity**, click **Install**, and restart Eclipse when prompted. |
| Antigravity IDE | macOS 12 (Monterey)+, Windows 10 (64-bit)+, or Linux / ChromeOS (Linux development environment) / Googlebook (glibc >= 2.28, glibcxx >= 3.4.25). | Download the standalone **Antigravity IDE** installer for your platform from antigravity.google/download. |

### Antigravity IDE updates

When a new version is available on macOS or Windows, Antigravity IDE downloads it in the background and prompts you to click **Restart to Update** (a system-wide Windows installation shows **Install Update** instead). On Linux, an **Update Available** button appears in the title bar and a badge appears on your account icon. Click **Update Available** for instructions: if you installed Antigravity IDE with a package manager such as apt, update it through your system's update process; if you installed it from the tarball, download the new tarball yourself.

### Basic navigation (Editor and Agent panel)

The agent runs in the **Agent** side panel on the right side of the editor. Press Cmd + L (Ctrl + L on Windows/Linux) to move to the panel. From the editor, this also adds the selected lines (or the current line) to your prompt as context. Press Cmd + Shift + L (Ctrl + Shift + L) to start a new conversation. To show or hide the panel, click **Toggle Agent** in the title bar.

### Sign in

Sign in with your personal Google Account, Google Workspace account, or **Gemini Enterprise** credentials (business and enterprise sign-in is available in IDE extensions for VS Code, Visual Studio, JetBrains, Android Studio, Zed, Xcode, and Eclipse) when prompted in the Antigravity panel or settings.

### Open the agent panel

Open the Antigravity panel or agent view in your IDE (for example, click the Antigravity icon in the VS Code Activity Bar, press Ctrl + \\, Ctrl + Alt + L in Visual Studio, select **Antigravity** > **Toggle Chat** in Eclipse, or select Antigravity in JetBrains AI, Android Studio's **Agent** tool window, Zed External Agents, or Xcode Intelligence). Open your workspace folder, repository, or solution first, then enter a task prompt in the conversation panel to start an agent session that shares context and customizations with the rest of the Antigravity ecosystem.

## Options / Props

Editor commands and shortcuts:

| IDE | Shortcut / Command | Action |
| --- | --- | --- |
| VS Code | Cmd + Shift + X / Ctrl + Shift + X | Open Extensions sidebar to install or manage **Google Antigravity** |
| Visual Studio | Ctrl + \\, Ctrl + Alt + L | Open the Antigravity tool window |
| Zed | Cmd + Shift + P / Ctrl + Shift + P -> `agent: open settings` | Open Agent settings to configure **External Agents** |
| JetBrains | **JetBrains AI** > **Settings** > **Agents** | Install or configure the **Antigravity** agent |
| Android Studio | **Agent** tool window | Select **Google Antigravity** from the agent picker |
| Xcode | Cmd + , -> **Intelligence** | Manage and authenticate **Antigravity** in Xcode Settings |
| Eclipse | Cmd + Option + E / Ctrl + Alt + K | Toggle the **Antigravity** chat view |

## Notes

- Antigravity IDE (standalone) is for personal Google Accounts only (https://antigravity.google/docs/workspace, re-checked 2026-12-26).
- Source: https://antigravity.google/docs/getting-started (retrieved 2026-12-23)

## Related

- [Authenticate IDE extensions](./authenticate-ide-extensions.md)
- [Install the App](./install-app.md)
- [Start a project (IDE)](./start-a-project.md)

---
source: https://antigravity.google/docs/ide/extensions
---

# IDE extensions

Antigravity IDE extensions bring Google's agentic development platform into your editor: converse with agents in dedicated side panels, review granular inline diffs, inspect interactive plans, and execute multi-step engineering tasks natively.

## Signature / Usage

Editors that support the Agent Client Protocol (ACP) can run Antigravity through the ACP server in Antigravity CLI:

```bash
agy acp
```

Sign-in for individual developers:

1. Click the Antigravity icon in your editor's activity bar or tool window and click **Sign In**.
2. Complete authentication in your default web browser.
3. Your session automatically connects to your account to use your plan's model credits and rate limits (including the free tier).

## Options / Props

### Supported IDEs and editors

| Editor | Description | Page |
| --- | --- | --- |
| Visual Studio Code | Lightweight extension in the VS Code Marketplace for macOS, Linux, and Windows. | [vscode.md](./vscode.md) |
| Visual Studio | Official VSIX extension for Visual Studio 2026 and .NET solution architectures. | [visual-studio.md](./visual-studio.md) |
| JetBrains | One-click installation for IntelliJ IDEA, PyCharm, WebStorm, GoLand, CLion, Rider, and more. | [jetbrains.md](./jetbrains.md) |
| Android Studio | Agentic coding with Google Antigravity inside the Android Studio Agent tool window via the ACP Registry. | [android-studio.md](./android-studio.md) |
| Zed | High-performance, native agentic editing in the Zed editor. | [zed.md](./zed.md) |
| Xcode | Native agentic development inside Xcode for macOS, iOS, iPadOS, watchOS, and visionOS. | [xcode.md](./xcode.md) |
| Eclipse | Agentic workflows, multi-step task execution, and diff reviews inside Eclipse on macOS, Linux, and Windows. | [eclipse.md](./eclipse.md) |
| Other editors (ACP) | Connect VS Code, Zed, JetBrains IDEs, Android Studio, Xcode, and other ACP clients to Antigravity CLI. | [acp.md](./acp.md) |

## Notes

### Authentication and licensing

Antigravity uses a unified authentication system across all IDE extensions, the Antigravity CLI, and the Antigravity App (desktop). Your sign-in determines your model entitlements, quota limits, and data privacy policies.

### Enterprise teams and organizations

For enterprise developers, Antigravity integrates directly with **Gemini Enterprise**, **Google Workspace pay-as-you-go**, and Google Cloud governance:

1. Open the Antigravity panel or agent view in your editor (VS Code, Visual Studio, Eclipse, IntelliJ-based IDEs, Android Studio, Zed via `agy acp`, or **Xcode > Settings > Intelligence**) and choose your organization's sign-in method:
    - **Google Cloud, Google Workspace, or Cloud Identity accounts**: Click **Continue with Google** (or **Sign In**).
    - **BYOID / Workforce Identity Federation (WIF)**: Expand **Use enterprise SSO (Workforce Identity Federation)**, paste your administrator's sign-in URL or provider path into **Workforce Identity Federation URL**, and click **Sign in with SSO**.
2. Complete browser authentication, then choose your assigned license under **Your plans** on **Select plan** (or select **Other plan options** to connect a Google Cloud project and choose **Global**, **United States**, or **Europe**). For headless or API key configuration, see Enterprise authentication (https://antigravity.google/docs/business/authentication) and [acp](./acp.md).
3. **Enterprise guarantees**:
    - **Data privacy**: Your code, prompts, and agent transcripts are **never** used to train Google foundation models.
    - **Compliance**: Agent interactions on **Gemini Enterprise** and Google Cloud projects operate under the Google Cloud Terms of Service. Interactions on **Gemini Team plans** and **Google Workspace pay-as-you-go** operate under the Antigravity Terms of Service.
    - **Security**: For **Gemini Enterprise** and Google Cloud projects, Antigravity respects your organization's IAM policies, VPC Service Controls (VPC-SC), and custom dual-region or sovereign cloud boundaries.

- Antigravity CLI includes an ACP server, `agy acp`, that ACP editors launch to run the agent in their own chat panel. Available features depend on the editor. This is Antigravity's own ACP server, not Claude Code, OpenAI Codex, or OpenCode (anthropic-claude-code-surfaces, openai-codex, opencode-usage skills).
- Source: https://antigravity.google/docs/ide/extensions (retrieved 2026-12-23)

## Related

- [acp](./acp.md)
- [agent-side-panel](./agent-side-panel.md)

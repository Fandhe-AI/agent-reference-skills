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

For enterprise developers, Antigravity integrates directly with **Gemini Enterprise** and Google Cloud governance (currently in **Preview** for Android Studio):

1. In VS Code, Visual Studio, or Eclipse, open the Antigravity panel and select **Use Business Account**. (For IntelliJ-based IDEs, Zed, and Xcode, configure your authentication method in JSON settings instead; see Agent configuration at https://antigravity.google/docs/install?tab=ide#agent-configuration-authtype.)
2. Under **Business Account Sign In**, choose your organization's sign-in method:
    - **Standard Google Cloud, Google Workspace, or Cloud Identity accounts**: Click **Continue with Google Cloud**.
    - **BYOID / Workforce Identity Federation (WIF)**: Skip **Continue with Google Cloud**, expand **Use Advanced SSO Config**, paste your administrator's provider resource name into **WIF Config**, and click **Sign In with SSO**.
3. Complete browser authentication, then select your billing model and license (or target **Google Cloud Project** and **Region** when prompted).
4. **Enterprise guarantees**:
    - **Data privacy**: Your code, prompts, and agent transcripts are **never** used to train Google foundation models.
    - **Compliance**: All agent interactions operate under the enterprise-grade Google Cloud Terms of Service.
    - **Security**: Respects your organization's IAM policies, VPC Service Controls (VPC-SC), and custom dual-region or sovereign cloud boundaries.

- Antigravity CLI includes an ACP server, `agy acp`, that ACP editors launch to run the agent in their own chat panel. Available features depend on the editor. This is Antigravity's own ACP server, not Claude Code, OpenAI Codex, or OpenCode (anthropic-claude-code-surfaces, openai-codex, opencode-usage skills).
- Source: https://antigravity.google/docs/ide/extensions (retrieved 2026-12-07)

## Related

- [acp](./acp.md)
- [agent-side-panel](./agent-side-panel.md)

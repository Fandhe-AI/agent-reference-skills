---
source: https://antigravity.google/docs/ide/extensions#authentication-and-licensing
---

# Authenticate: IDE Extensions

Unified sign-in across IDE extensions, the Antigravity CLI, and the desktop App.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/ide/extensions/acp#authentication (passing an API key through the editor, for example in Zed):

```json
{
  "agent_servers": {
    "Antigravity": {
      "type": "custom",
      "command": "agy",
      "args": ["acp"],
      "env": { "GEMINI_API_KEY": "<your-api-key>" }
    }
  }
}
```

Antigravity uses a unified authentication system across all IDE extensions, the Antigravity CLI, and the Antigravity App (desktop). Your sign-in determines your model entitlements, quota limits, and data privacy policies.

#### Individual developers

If you are an individual developer, you can sign in with any personal Google Account:

1. Click the Antigravity icon in your editor’s activity bar or tool window and click **Sign In**.
2. Complete authentication in your default web browser.
3. Your session automatically connects to your account to use your plan’s model credits and rate limits (including the free tier).

Antigravity pricing and plansExplore available plans, credit limits, and developer pricing.

#### Enterprise teams and organizations

For enterprise developers, Antigravity integrates directly with **Gemini Enterprise**, **Google Workspace pay-as-you-go**, and Google Cloud governance:

1. Open the Antigravity panel or agent view in your editor—VS Code, Visual Studio, Eclipse, IntelliJ-based IDEs, Android Studio, Zed (via `agy acp`), or **Xcode > Settings > Intelligence**—and choose your organization’s sign-in method:
    - **Google Cloud, Google Workspace, or Cloud Identity accounts**: Click **Continue with Google** (or **Sign In**).
    - **BYOID / Workforce Identity Federation (WIF)**: Expand **Use enterprise SSO (Workforce Identity Federation)**, paste your administrator’s sign-in URL or provider path into **Workforce Identity Federation URL**, and click **Sign in with SSO**.
2. Complete browser authentication, then choose your assigned license under **Your plans** on **Select plan** (or select **Other plan options** to connect a Google Cloud project and choose **Global**, **United States**, or **Europe**). See Enterprise authentication and Agent Client Protocol (ACP) for headless/API key configuration.
3. **Enterprise guarantees**: Review the following enterprise protections:
    - **Data privacy**: Your code, prompts, and agent transcripts are **never** used to train Google foundation models.
    - **Compliance**: Agent interactions on **Gemini Enterprise** and Google Cloud projects operate under the Google Cloud Terms of Service (https://cloud.google.com/terms). Interactions on **Gemini Team plans** and **Google Workspace pay-as-you-go** operate under the Antigravity Terms of Service.
    - **Security**: For **Gemini Enterprise** and Google Cloud projects, Antigravity respects your organization’s IAM policies, VPC Service Controls (VPC-SC), and custom dual-region or sovereign cloud boundaries.

Gemini Enterprise documentationLearn more about enterprise deployment, IAM role mapping, VPC Service Controls, and data residency.

## Notes

- Source: https://antigravity.google/docs/ide/extensions (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.
- The earlier `auth.type` JSON settings are no longer in the official docs; editors that use `agy acp` sign in as described on the ACP authentication page.

## Related

- [Install IDE extensions](./install-ide-extensions.md)
- [Enterprise sign-in](./enterprise-sign-in.md)
- [ACP authentication](../ide/acp-authentication.md)

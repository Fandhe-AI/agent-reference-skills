---
source: https://antigravity.google/docs/install
---

# Authenticate: IDE Extensions

Unified sign-in across IDE extensions, plus the JSON `auth.type` configuration for editors that configure external agents (IntelliJ-based IDEs, Zed, Xcode).

## Signature / Usage

Antigravity uses a unified authentication system across all IDE extensions (Visual Studio Code, IntelliJ-based IDEs, Visual Studio, Zed, Xcode, and Eclipse), the Antigravity CLI, and Antigravity App.

- **Individual developers**: Click the Antigravity icon in your editor's activity bar or tool window (or select **Antigravity** and use the **...** button under **Xcode** > **Settings** > **Intelligence** in Xcode) and click **Sign In** to complete authentication in your default web browser.
- **Enterprise teams and organizations**:
  - **VS Code, Visual Studio, and Eclipse**: Select **Use Business Account**, then under **Business Account Sign In**:
    - **Standard Google Cloud, Google Workspace, or Cloud Identity accounts**: Click **Continue with Google Cloud**.
    - **BYOID / Workforce Identity Federation (WIF)**: Skip **Continue with Google Cloud**, expand **Use Advanced SSO Config**, paste your administrator's provider resource name into **WIF Config**, and click **Sign In with SSO**. After authenticating in your browser, select your billing model and license (or your **Google Cloud Project** and **Region** `global`, `us`, or `eu` when prompted).
  - **IntelliJ-based IDEs, Zed, and Xcode**: Configure your authentication method and Google Cloud project in JSON settings below.

### Agent configuration (`auth.type`)

Google Accounts (individual Google AI subscription plans, including Free, Pro, and Ultra):

```json
{
  "auth": {
    "type": "oauth-personal"
  }
}
```

Gemini Enterprise (reach out to your cloud administrator for your GCP Project ID and Region):

```json
{
  "auth": {
    "type": "oauth-business"
  },
  "gcp": {
    "project": "<YOUR_GCP_PROJECT_ID>",
    "location": "<YOUR_GCP_REGION>"
  }
}
```

Gemini API (authenticate using a Gemini API key):

```json
{
  "auth": {
    "type": "gemini-api-key"
  }
}
```

API / ADC (authenticate with Gemini Enterprise using an API Key or Application Default Credentials (ADC) (Preview); when using ADC, specify your GCP Project ID and Region):

```json
{
  "auth": {
    "type": "agent-platform"
  },
  "gcp": {
    "project": "<YOUR_GCP_PROJECT_ID>",
    "location": "<YOUR_GCP_REGION>"
  }
}
```

## Notes

- Source: https://antigravity.google/docs/install (retrieved 2026-12-07)

## Related

- [Install IDE extensions](./install-ide-extensions.md)
- [Enterprise sign-in](./enterprise-sign-in.md)
- [Shortcuts and commands (auth.type table)](./shortcuts-and-commands.md)

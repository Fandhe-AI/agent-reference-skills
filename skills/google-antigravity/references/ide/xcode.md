---
source: https://antigravity.google/docs/ide/extensions/xcode
---

# Xcode

Access Antigravity directly inside Apple's Xcode to build across Apple platforms (including macOS, iOS, iPadOS, watchOS, and visionOS) without leaving your native development environment.

## Signature / Usage

Installation:

1. Open **Xcode** (Xcode 27 beta 6 or later).
2. Navigate to **Xcode** > **Settings** (or press Cmd + ,).
3. Select the **Intelligence** settings panel.
4. Install Antigravity by clicking **Get**.
5. After Antigravity installs, select **Antigravity** and click **…** to start authentication.

Authentication for individual Google AI subscription plans (including Free, Pro, and Ultra):

```json
{
  "auth": {
    "type": "oauth-personal"
  }
}
```

## Options / Props

| Auth method | `auth.type` | Extra settings | Description |
| --- | --- | --- | --- |
| Individual Google AI plans (Free, Pro, Ultra) | `oauth-personal` | — | See the example under Signature / Usage |
| Gemini Enterprise | `oauth-business` | `gcp.project`, `gcp.location` | Ask your cloud administrator for the GCP Project ID and Region |
| Gemini API | `gemini-api-key` | — | Authenticate using a Gemini API key |
| API / ADC | `agent-platform` | `gcp.project`, `gcp.location` (when using ADC) | Authenticate with Gemini Enterprise using an API Key or Application Default Credentials (ADC) (Preview) |

## Notes

- **Prerequisites**: Xcode 27 beta 6 or later on macOS; a Google Account with any Antigravity plan (including the free tier) or Gemini Enterprise.
- Xcode can also run Antigravity through `agy acp`; see the ACP page.
- This page covers Antigravity as an agent inside Xcode; for Apple platform APIs see the apple-* skills.
- Source: https://antigravity.google/docs/ide/extensions/xcode (retrieved 2026-12-07)

### Gemini Enterprise

Reach out to your cloud administrator for your GCP Project ID and Region:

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

### Gemini API

Authenticate using a Gemini API key:

```json
{
  "auth": {
    "type": "gemini-api-key"
  }
}
```

### API / ADC

Authenticate with Gemini Enterprise using an API Key or Application Default Credentials (ADC) (Preview). When using ADC, specify your GCP Project ID and Region:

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

## Related

- [acp](./acp.md)
- [extensions](./extensions.md)

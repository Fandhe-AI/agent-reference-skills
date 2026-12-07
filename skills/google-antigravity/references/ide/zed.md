---
source: https://antigravity.google/docs/ide/extensions/zed
---

# Zed

Antigravity integrates into the Zed editor for high-performance, agentic editing within your native Rust-powered workflow.

## Signature / Usage

Installation:

1. Open Zed.
2. Open the Command Palette (Cmd + Shift + P on macOS, Ctrl + Shift + P on Linux and Windows).
3. Enter `agent: open settings` and press Enter.
4. Navigate to **External Agents** > **Add** > **Install from Registry**.
5. Search for **Antigravity**.
6. Click **Install**.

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

- **Prerequisites**: Zed version 0.140.0 or later on macOS or Linux; a Google Account with any Antigravity plan (including the free tier) or Gemini Enterprise.
- Zed can also run Antigravity as a custom ACP agent server through `agy acp`; see the ACP page.
- Source: https://antigravity.google/docs/ide/extensions/zed (retrieved 2026-12-07)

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

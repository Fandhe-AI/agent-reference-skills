---
source: https://antigravity.google/docs/ide/extensions/android-studio
---

# Android Studio

In Android Studio, Antigravity is available directly via the ACP Registry (https://agentclientprotocol.com/get-started/registry).

## Signature / Usage

To start a session:

1. Open the **Agent** tool window.
2. Click the agent picker at the top of the panel and choose **Google Antigravity**. If it isn't installed yet, Android Studio installs it for you.
3. Sign in when prompted.
4. Type a prompt. The model and thinking level pickers appear below the prompt box.

You can also install and manage agents in **Settings > Tools > AI > Agents**, on the **Marketplace** tab.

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
| Gemini Enterprise | `oauth-business` | `gcp.project`, `gcp.location` | Ask your cloud administrator for the GCP Project ID and Region (Preview in Android Studio) |
| Gemini API | `gemini-api-key` | — | Authenticate using a Gemini API key |
| API / ADC | `agent-platform` | `gcp.project`, `gcp.location` (when using ADC) | Authenticate with Gemini Enterprise using an API Key or Application Default Credentials (ADC) (Preview) |

## Notes

- **Prerequisites**: An Android Studio release with Bring Your Own Agent (ACP) support (https://developer.android.com/studio/releases#bring-your-own-agent); a Google Account with any Antigravity plan (including the free tier) or Gemini Enterprise (enterprise support is in Preview).
- Gemini Enterprise authentication for Android Studio is currently in **Preview**.
- This page covers Antigravity as an ACP agent in Android Studio; for Android app development APIs see the android-* skills.
- Source: https://antigravity.google/docs/ide/extensions/android-studio (retrieved 2026-12-07)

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

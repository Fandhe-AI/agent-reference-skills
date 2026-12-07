---
source: https://antigravity.google/docs/ide/extensions/jetbrains
---

# IntelliJ-based IDEs

Antigravity supports the full suite of IntelliJ-based IDEs (IntelliJ IDEA, PyCharm, WebStorm, GoLand, CLion, Rider, and more) starting with version 2026.2.1+.

## Signature / Usage

Installation:

1. Open your IntelliJ-based IDE.
2. Open **JetBrains AI** > **Settings** > **Agents**.
3. Search for **Antigravity**.
4. Click **Install**.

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

- **Prerequisites**: Any IntelliJ-based IDE version 2026.2.1 or later on macOS, Linux, or Windows; a Google Account with any Antigravity plan (including the free tier) or Gemini Enterprise.
- JetBrains IDEs can also run Antigravity as a custom ACP agent via `~/.jetbrains/acp.json`; see the ACP page.
- Source: https://antigravity.google/docs/ide/extensions/jetbrains (retrieved 2026-12-07)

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

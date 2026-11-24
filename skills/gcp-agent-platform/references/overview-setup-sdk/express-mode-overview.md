---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview
---

# Agent Platform in express mode

Express mode (Preview) lets developers with a `@gmail.com` Google Account sign up and build generative AI applications with an API key, without managing organization, billing, or project setup. New Google Cloud users get a free tier for up to 90 days within quotas, with no billing information required.

## Signature / Usage

### Python with an API key

Adapted (not in the official docs): the API key is read from the `GOOGLE_API_KEY` environment variable instead of a string literal in code; the model is `gemini-2.5-flash`, listed in the express mode table in Options / Props, instead of the source's `gemini-3.5-flash` (Notes); the example-response comment lines after `print(response.text)` are left out.

```python
import os

from google import genai

API_KEY = os.environ["GOOGLE_API_KEY"]

client = genai.Client(vertexai=True, api_key=API_KEY)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain bubble sort to me.",
)

print(response.text)
```

### Endpoint after upgrading from express mode

After you upgrade, specify your project ID and location instead of your API key, and authenticate with ADC or an OAuth access token ([authentication.md](./authentication.md)):

```bash
https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:streamGenerateContent
```

For `global`, the host has no `LOCATION-` prefix; `us` and `eu` use `aiplatform.us.rep.googleapis.com` and `aiplatform.eu.rep.googleapis.com` (Notes).

## Options / Props

### Express mode free tier vs full Agent Platform

| Item | Agent Platform express mode in the free tier | Full Agent Platform |
|---|---|---|
| Time limit | 90 days | Unlimited |
| Available services | Basic generative AI services. | All Google Cloud services, including Agent Platform. |
| Data sources | Google Drive | All data sources available in Google Cloud. |
| Quota | Free tier limits. See [Available models and rate limits in express mode](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview#models). | Standard pay-as-you-go limits. See [Rate limits](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas). |
| Standard format of API endpoints | Use the global endpoint without a project ID or location, and pass your API key in the `x-goog-api-key` HTTP header (or the `key` query parameter). For example: `https://aiplatform.googleapis.com/v1/publishers/google/models/MODEL_ID:streamGenerateContent` (prefer the `x-goog-api-key` header; Notes) | Specify a project ID and location. For example: `https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:streamGenerateContent` |

### Available models and rate limits in express mode

| Model category | Available models | Maximum requests per minute |
|---|---|---|
| Gemini | `gemini-3-pro-image` | Dynamic |
| Gemini | `gemini-3.1-flash-image` | Dynamic |
| Gemini | `gemini-3.1-pro-preview` | Dynamic |
| Gemini | `gemini-3-flash-preview` | Dynamic |
| Gemini | `gemini-2.5-pro` | 10 |
| Gemini | `gemini-2.5-flash-image` | 10 |
| Gemini | `gemini-2.5-flash` | 10 |
| Gemini | `gemini-2.5-flash-lite` | 10 |

## Notes

- Preview: subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- Only the models in the table are supported in express mode. Dedicated Gemini Live API models, such as `gemini-3.8-live` and `gemini-live-2.5-flash-native-audio`, are not supported, and Gemini Live API isn't available in the Google Cloud console in express mode; upgrade to a standard Google Cloud account to use them.
- Source inconsistency: the official sample calls `gemini-3.5-flash`, but the same page says "Only the models listed in the preceding table are supported in express mode." and its table does not list that model. Adapted from the official docs: the example here uses `gemini-2.5-flash`, which the table lists.
- Express mode is separate from, and not available through, the Google Cloud Free Program.
- If you are an existing Google Cloud user or after enabling billing, the 90 day free tier is removed and you move to a paid tier.
- Pass the API key in the `x-goog-api-key` header. Adapted from the official docs: the source's literal header example would put the key in curl's arguments and can leave it in shell history, so in the api-keys.md subshell (the only place `KEY` is set; it stops on an unreadable or empty key) replace `GOOGLE_API_KEY="$KEY" YOUR_COMMAND` with `curl -q -H @<(printf 'x-goog-api-key: %s\n' "$KEY") ...`. The source allows the `key` query parameter only if the client can't set HTTP headers; a key in a URL can be recorded in logs (not in the official docs). In the express mode REST reference, `{model}` stands for the full publisher model path `publishers/google/models/MODEL_ID`; `v1` and `v1beta1` templates resolve to the same endpoint URL.
- The location chosen at sign-up is used throughout; ignore documentation about organizations and projects.
- Adapted from the official docs: the source writes `API_KEY = "YOUR_API_KEY"` with a `# TODO(developer): Update below line` comment; a literal key in code is replaced by an environment variable. Do not check API keys into source control.
- `GOOGLE_API_KEY` is the environment variable that google-genai 3.6.1 itself reads for the API key (`google/genai/_api_client.py`, which prefers it over `GEMINI_API_KEY`). The example passes `vertexai=True`, which the SDK's `client.py` documents as the "Legacy flag for `enterprise`"; both forms are accepted by google-genai 3.6.1.
- "Dynamic" in the rate-limit table links to the dynamic shared quota page (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/resources/throughput-quota).
- The source also shows the Console steps for sign-up, key management, billing, and upgrade (**Activate now** in Agent Studio).
- Express mode API keys do not generate customer-accessible `DATA_READ` audit logs.
- Express mode API keys are Google Cloud API keys for the Agent Platform endpoint (`vertexai=True`); Gemini Developer API keys from Google AI Studio and the Gen AI SDK against that API are the `google-gemini-api` skill.
- Not on this official page: for `global`, the host is `aiplatform.googleapis.com` and the path keeps `locations/global`, as the official function calling page writes it. For exactly `us` and `eu`, the locations page lists `aiplatform.us.rep.googleapis.com` and `aiplatform.eu.rep.googleapis.com` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [api-keys.md](./api-keys.md)
- [gcp-auth.md](./gcp-auth.md)
- [sdks-overview.md](./sdks-overview.md)

---
source: https://firebase.google.com/docs/ai-logic/faq-and-troubleshooting
---

# FAQ and troubleshooting: status and general questions

Status dashboards and general questions about Firebase AI Logic and its two Gemini API providers: differences, required APIs, permissions, supported models, rate limits, latency, monitoring, and MIME types. Changes and security questions are in [part 2](./faq-and-troubleshooting-2.md).

## Signature / Usage

Both providers can be used in one app; switch by setting the backend service. The Agent Platform initialization looks like this.

Snippet taken from <https://firebase.google.com/docs/ai-logic/faq-and-troubleshooting> (the rebranding question in the Changes FAQ).

```javascript
import { getAI, getGenerativeModel, AgentPlatformBackend } from "firebase/ai";

// ...

// Initialize FirebaseApp

// Initialize the Agent Platform Gemini API backend service (formerly branded Vertex AI).
// For the `AgentPlatformBackend` syntax, the default location is `global`, so
// specifying a location is usually optional since most models are supported in `global`.
const ai = getAI(firebaseApp, { backend: new AgentPlatformBackend('LOCATION') });

// ...
```

## Notes

- Source: https://firebase.google.com/docs/ai-logic/faq-and-troubleshooting (retrieved 2026-12-23)
- Also see [error codes](./error-codes.md), [pricing](https://firebase.google.com/docs/ai-logic/pricing), and [rate limits and quotas](https://firebase.google.com/docs/ai-logic/quotas).

### Status dashboards

- [Firebase AI Logic](https://status.firebase.google.com/)
- [Gemini Developer API](https://aistudio.google.com/status)
- [Agent Platform Gemini API](https://status.cloud.google.com/#:%7E:text=Vertex%20Gemini%20API) (listed as `Vertex Gemini API`)

### Differences between the Gemini Developer API and the Agent Platform Gemini API

In general, however you access them:

| Topic | Gemini Developer API | Agent Platform Gemini API (formerly Vertex AI) |
| --- | --- | --- |
| Pricing plan | No-cost Spark or pay-as-you-go Blaze (1) | Always requires Blaze when used with Firebase AI Logic (1) |
| Rate limits (quota) | Explicit rate limits | Dynamic shared quota (DSQ) shared by everyone using that model in that region; provisioned throughput (PT) available |
| Specifying the model location | Not supported | Supported |
| Cloud Storage URLs | Not supported (2) | Public files and files protected by Firebase Security Rules |
| YouTube and browser URLs | YouTube URLs only | YouTube URLs and browser URLs |

1. The providers have different pay-as-you-go pricing. $300 Free Trial credits cannot be used for the Gemini Developer API, and as of November 16, 2026 their applicability changed for the Agent Platform Gemini API (see [part 2](./faq-and-troubleshooting-2.md)).
2. The Gemini Developer API [Files API](https://ai.google.dev/api/files) is not supported through the Firebase AI Logic SDKs.

With the Firebase AI Logic client SDKs, both providers support Gemini models, the [Live API](./live-api.md), [App Check](./app-check.md), [Remote Config](./solutions-remote-config.md), and [AI monitoring](https://firebase.google.com/docs/ai-logic/monitoring#ai-monitoring-in-console).

**Note:** with Firebase AI Logic, grounding with Google Image Search, fine-tuning, embeddings generation, and semantic retrieval are not supported.

### How to use both providers

Enable both in your Firebase project and use both APIs in your app; switch by [setting the backend service](./get-started.md) in code.

**Important:** if your project is on the Blaze plan (required for the Agent Platform Gemini API and several other Firebase and Google Cloud products), all calls to the Gemini Developer API are pay-as-you-go.

### Required APIs and how to enable them

| Provider | APIs that must be enabled |
| --- | --- |
| Gemini Developer API | [Gemini Developer API](https://console.cloud.google.com/apis/library/generativelanguage.googleapis.com?project=_) (`generativelanguage.googleapis.com`), [Firebase AI Logic API](https://console.cloud.google.com/apis/library/firebasevertexai.googleapis.com?project=_) (`firebasevertexai.googleapis.com`) |
| Agent Platform Gemini API | [Agent Platform API](https://console.cloud.google.com/apis/library/aiplatform.googleapis.com?project=_) (`aiplatform.googleapis.com`), [Firebase AI Logic API](https://console.cloud.google.com/apis/library/firebasevertexai.googleapis.com?project=_) (`firebasevertexai.googleapis.com`) |

For the Gemini Developer API, enable them in the Firebase console: **AI Services** > [**AI Logic**](https://console.firebase.google.com/project/_/ailogic/?useAutoProject=true) > **Get started**, then choose the Gemini Developer API. The guided workflow enables both APIs, provisions a Google-managed service account (P4SA) for authorizing the Gemini API, and adds the Firebase AI Logic API to the allowlist of your Firebase API key.

### How to disable APIs in a Firebase project

You can disable the APIs of a provider or of Firebase AI Logic you no longer use.

**Warning:** before you disable an API:

- If your app relies on a disabled required API, that feature breaks in all versions of the app.
- Disabling the Gemini Developer API or the Agent Platform API disables it for all use cases in the project, not just Firebase AI Logic (for example Genkit, GenAI server SDKs, ADK).
- Check the usage level on the API page in the Google Cloud console first.

### Disable APIs for the Gemini Developer API

To stop using Firebase AI Logic completely:

1. Open each of the two API pages (table above) and click **Manage**.
2. Verify on the **Metrics** tab that there is no usage.
3. Click **Disable API**.
4. Remove the Firebase AI Logic API from the APIs that can be called with your Firebase API keys (see the [allowlist FAQ](https://firebase.google.com/docs/projects/api-keys#faq-required-apis-for-restricted-firebase-api-key)).

To keep Firebase AI Logic but switch to the Agent Platform Gemini API: open the Gemini Developer API page, click **Manage**, verify on **Metrics** that there is no usage, click **Disable API**, and make sure the APIs that the Agent Platform Gemini API requires are enabled.

### Disable APIs for the Agent Platform Gemini API

To stop using Firebase AI Logic completely, follow the same four steps with the Agent Platform API and the Firebase AI Logic API.

To keep Firebase AI Logic but switch to the Gemini Developer API: open the Agent Platform API page, click **Manage**, verify on **Metrics** that there is no usage, click **Disable API**, and make sure the APIs that the Gemini Developer API requires are enabled.

### Required permissions

| Action | Required IAM permissions | Roles that include them by default |
| --- | --- | --- |
| Upgrade billing to Blaze | `firebase.billingPlans.update`, `resourcemanager.projects.createBillingAssignment`, `resourcemanager.projects.deleteBillingAssignment` | [Owner](https://firebase.google.com/docs/projects/iam/roles-basic) |
| Enable APIs in the project | `serviceusage.services.enable` | [Editor, Owner](https://firebase.google.com/docs/projects/iam/roles-basic) |
| Create a Firebase app | `firebase.clients.create` | [Firebase Admin](https://firebase.google.com/docs/projects/iam/roles-predefined-all-products), [Editor, Owner](https://firebase.google.com/docs/projects/iam/roles-basic) |

### Supported models

See the [list of supported models](https://firebase.google.com/docs/ai-logic/models#available-model-names).

- Supported with both providers: most of the Gemini foundation models.
- Not supported with either provider: fine-tuned models, embedding, Veo, Lyria, robotics, computer use, Gemini Omni, and Gemini Cyber models.
- Gemma-based models are supported only in some [hybrid or on-device](./hybrid.md) configurations.

### How to set a per-user rate limit

The default is 100 requests per minute (RPM) per user. To change it, adjust the quota settings of the Firebase AI Logic API; see [quotas](https://firebase.google.com/docs/ai-logic/quotas) for how to view and edit them.

### How to reduce latency and high token usage

High latency or token usage is likely due to the [thinking level](./thinking.md). Gemini 3 and later models always use an internal thinking process. A lower thinking level reduces latency and token usage. If none is set, the model's default applies, which varies by model (for some, such as `gemini-4-hydrogen`, it is `HIGH`). If requests are slow or time out, set a lower level explicitly.

### AI monitoring dashboards are not displaying data

- The [AI monitoring](https://firebase.google.com/docs/ai-logic/monitoring#ai-monitoring-in-console) dashboard shows only the last 14 days. With no monitored requests in that window it shows no data (for example **No metrics detected yet**).
- The date picker defaults to **Last 24 hours**; try **Last 7 days** or **Last 14 days**.
- Telemetry is kept in Google Cloud Observability: 6 weeks in Cloud Monitoring, 30 days in Cloud Trace, and 30 days by default (customizable) in Cloud Logging. For data older than 14 days use the [dashboards in the Google Cloud console](https://firebase.google.com/docs/ai-logic/monitoring#ai-monitoring-outside-of-console) (Metrics, Trace, and Logs Explorer).

### MIME type requirements for multimodal requests

Every multimodal request (images, PDFs, video, audio) must provide the file's `mimeType` and the file itself, either as inline data or by URL. See [supported input files](./input-file-requirements.md).

### Exception to including the MIME type

The exception applies only to inline image input from native Android and Apple platform apps, whose SDKs convert images to JPEG on the client.

### Features not yet available

Supported by various models and providers but not available through Firebase AI Logic: grounding with Google Image Search, model fine-tuning, embeddings generation, and semantic retrieval. You can request or vote for them on [Firebase UserVoice](https://firebase.uservoice.com/forums/948424-general?category_id=501080).

### Data usage for training models

See [data governance](./overview.md#data-governance) and the official [Data governance and Responsible AI](https://firebase.google.com/docs/ai-logic/data-governance) page.

## Related

- [FAQ: changes and security](./faq-and-troubleshooting-2.md)
- [Error codes](./error-codes.md)
- [Get started](./get-started.md)

---
source: https://firebase.google.com/docs/ai-logic/monitoring
---

# Monitor costs, usage, and metrics

Ways to watch the cost, usage, and behavior of AI features in a production app: the Firebase console's Usage and Billing dashboard and AI monitoring, plus project-level API metrics in the Google Cloud console.

## Signature / Usage

### Costs

The [Usage and Billing dashboard](https://console.firebase.google.com/u/0/project/_/usage?useAutoProject=true) shows the project's costs for calling the Agent Platform Gemini API (formerly Vertex AI) and the Gemini Developer API (when on the Blaze pricing plan).

The displayed costs are **not necessarily specific to Firebase AI Logic**. They cover any calls to those Gemini APIs, including the Firebase AI Logic client SDKs, the Google GenAI server SDKs, Genkit, the Firebase Extensions for the Gemini API, REST calls, the AI Studios, and other API clients.

On Blaze, set up [budget alerts](https://firebase.google.com/docs/projects/billing/budget-alerts) and [spend caps](https://firebase.google.com/docs/projects/billing/spend-caps) to avoid surprise bills. A budget alert is **not** a budget cap: it only sends warning emails at thresholds. You need a *spend cap budget* if you want the service paused when the budget is reached.

### Enable AI monitoring

Enable it in either place:

- During the initial guided setup, from **AI Services** > [**Firebase AI Logic** page](https://console.firebase.google.com/project/_/ailogic/?useAutoProject=true)
- At any time in **AI Services** > **AI Logic** > [**Settings** tab](https://console.firebase.google.com/project/_/ailogic/settings?useAutoProject=true)

Requirements:

- You are a project Owner, Editor, or Firebase Vertex AI Admin.
- The app uses at least Web SDK v11.8.0.
- Opt-in data collection is enabled in the app (enabled by default).

No further change in the app or console is needed. Data appears in **AI Services** > **AI Logic** > [**AI monitoring** tab](https://console.firebase.google.com/project/_/ailogic/monitoring?useAutoProject=true), sometimes after a delay of up to 5 minutes.

### Disable storing prompts and responses

AI monitoring stores the **actual** prompts and responses of each sampled request in Cloud Logging, including any sensitive information such as Personally Identifiable Information (PII). To stop storing them, add this **exclusion filter** to your [Cloud Logging sink](https://cloud.google.com/logging/docs/export/configure_export_v2#filter-examples) (typically the `_Default` sink):

```text
resource.type="firebasevertexai.googleapis.com/Model"
```

## Options / Props

| Capability / setting | Description |
| --- | --- |
| Quantitative metrics | Request volume, latency, errors, and per-modality token usage for each app |
| Traces | Request attributes, inputs, and outputs, for debugging and quality improvement |
| Slicing | By request status, minimum latency, model name, and more |
| Sampling rate | Proportion of requests whose trace details are collected: 1 to 100%, default 100%. Set in the **Settings** tab |

| Product | Stores | Retention |
| --- | --- | --- |
| Cloud Monitoring | Metrics: number of requests, success rate, request latency | 6 weeks |
| Cloud Trace | A trace per request, typically associated with logs | 30 days |
| Cloud Logging | Input, output, and configuration metadata | 30 days by default (customizable) |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/monitoring (retrieved 2026-12-23)
- AI monitoring does **not** support calls to the Gemini Live API models.
- The dashboards are more in-depth than the basic token counts of the [Count Tokens API](./count-tokens.md).
- The Firebase console shows **up to the last 14 days** only. With no monitored requests in that window it shows no metrics or traces. Older data, up to each product's retention period, is in the Google Cloud console.
- Lowering the sampling rate reduces cost and the number of traces you can monitor. The dashboard graphs still reflect the true traffic volume.
- **Important:** if you use [Grounding with Google Search](./grounding-google-search.md), you are responsible for making sure the retention period (default or custom) fits your use case and any compliance requirements of your Gemini API provider: [Gemini Developer API terms](https://ai.google.dev/gemini-api/terms#grounding-with-google-search), or for the Agent Platform Gemini API the [Service Terms](https://cloud.google.com/terms/service-terms) section in the Service Specific Terms. You may need to [adjust the retention period in Cloud Logging](https://cloud.google.com/logging/docs/buckets).
- For costs of the products behind your calls, see [Pricing](./pricing.md).

### AI monitoring pricing

- **Spark (no-cost) plan**, available only with the Gemini Developer API: the underlying services are free of charge.
- **Blaze plan**: you pay for the Google Cloud Observability Suite usage of AI monitoring, whichever Gemini API provider you use. Each product has generous no-cost tiers. See [Observability pricing](https://cloud.google.com/products/observability/pricing).

### Outside the Firebase console

- [Vertex AI Model Garden dashboards](https://console.cloud.google.com/monitoring/dashboards/integration/vertex_ai.vertex-ai-model-garden): further latency and throughput trends for managed models.
- [Google Cloud Observability Suite](https://cloud.google.com/products/observability): explore the telemetry in Trace Explorer and Logs Explorer (linked from individual traces), build custom dashboards, set up alerts.

### Project-level API metrics in the Google Cloud console

These pages do **not** include request or response content or token counts; use AI monitoring for those.

1. Open the **Metrics** page of the API (on an API "overview page", click **Manage**, then the **Metrics** tab):
   - [Agent Platform API](https://console.cloud.google.com/apis/library/aiplatform.googleapis.com?project=_): *any* request to the Agent Platform Gemini API (Firebase AI Logic SDKs, Google GenAI server SDKs, Genkit, the Gemini API extensions, REST, Agent Studio, and so on).
   - [Gemini Developer API](https://console.cloud.google.com/apis/library/generativelanguage.googleapis.com?project=_), shown as "Generative Language API": *any* request to it (the same kinds of clients, and Google AI Studio).
2. Use the drop-down menus to view traffic by response code, errors by API method, overall latency, and latency by API method.

The [Firebase AI Logic API](https://console.cloud.google.com/apis/library/firebasevertexai.googleapis.com?project=_), the proxy service, has its own metrics that reflect requests **only** from the Firebase AI Logic client SDKs.

## Related

- [Production checklist](./production-checklist.md)
- [Quotas and rate limits](./quotas.md)
- [Cloud Audit Logs](./cloud-audit-logs.md)

---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/migrate-google-ai
---

# Migrate from the Gemini Developer API to Agent Platform

Moving Gemini API (Google AI Studio) apps to Agent Platform: feature differences, APIs to enable, and three migration steps (prompts, training data, deleting unused API keys).

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview (configure the Gen AI SDK for the Agent Platform endpoint):

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

Not in the official docs: `genai.Client()` arguments override these variables; drop `vertexai=False` / `api_key=`, unset `GOOGLE_API_KEY` / `GEMINI_API_KEY`, check that an ADC call to your `projects/PROJECT_ID/locations/LOCATION` succeeds, then do Step 3 (Notes).

## Options / Props

### Gemini API vs Agent Platform

| Feature | Gemini API | Gemini Enterprise Agent Platform |
|---|---|---|
| Endpoint names | `generativelanguage.googleapis.com` | `aiplatform.googleapis.com` |
| Sign up | Google Account | Google Cloud account (with terms agreement and billing) |
| Authentication | API Key or [OAuth](https://ai.google.dev/gemini-api/docs/oauth) (if connected to Google Cloud project) | Google Cloud service account (also user ADC, and API keys on methods that support them; Notes) |
| User interface playground | Google AI Studio | Agent Studio on Gemini Enterprise Agent Platform |
| API \& SDK | Server and mobile/web client SDKs - Server: Python, JavaScript/TypeScript, Go, Java, C#, ABAP - Mobile/Web client (via [Firebase AI Logic](https://firebase.google.com/docs/ai-logic)): Android (Kotlin/Java), Swift, Web, Flutter, and Unity | Server and mobile/web client SDKs - Server: Python, JavaScript/TypeScript, Go, Java, C#, ABAP - Mobile/Web client (via [Firebase AI Logic](https://firebase.google.com/docs/ai-logic)): Android (Kotlin/Java), Swift, Web, Flutter, and Unity |
| No-cost usage of API \& SDK | Yes, [where applicable](https://ai.google.dev/gemini-api/docs/billing#is-Gemini-free-in-EEA-UK-CH) | $300 Google Cloud credit for new users |
| Quota (requests per minute) | Varies based on model and pricing plan (see [detailed information](https://ai.google.dev/pricing)) | Varies based on model and region (see [detailed information](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas)) |
| Commercial terms | Standard Terms of Service. Doesn't count toward Google Cloud commitments. All customers pay the same price. | Enterprise-ready terms for data processing, security, and privacy. Counts toward Google Cloud commitments. Custom contracts and discounts available for large volume workloads (contact sales). |
| Enterprise support and SLA | No enterprise-level support or Service Level Agreements (SLAs). | 24/7 enterprise-level support and SLAs for service availability. |
| Compliance and governance | No compliance certifications (for example, HIPAA, SOC2). Regulated customers should use Gemini Enterprise Agent Platform instead. | Supports compliance with certifications like HIPAA and SOC2. Provides data residency, Customer-managed encryption keys, and Access Transparency. |
| Security | API key authentication. | Authentication using IAM (service accounts, OAuth) for increased security. Enhanced security through Virtual Private Cloud. |
| Infrastructure | Global endpoint. | Global endpoint and regional endpoints. |
| Dedicated capacity | No access to dedicated capacity. | Access to Provisioned Throughput for dedicated capacity. |
| Model access | Access to Google's models. | Access to a broad selection of Google and third-party models in the Model Garden. |
| Google model improvement | - **Free tier**: Your prompts and responses may be used to improve Google products. - **Paid tier**: Your prompts, responses, and data are never used to improve Google products. | Your prompts, responses, and data are never used to improve Google products. |
| Advanced features | Standard feature set. | Full support for features like model tuning and a wider variety of embedding models. |
| MLOps | No | Full MLOps on Gemini Enterprise Agent Platform (examples: model evaluation, Gemini Enterprise Agent Platform Model Monitoring, Model Registry) |

## Notes

- Enable APIs: you must enable the Gemini Enterprise Agent Platform API (`aiplatform.googleapis.com`, https://console.cloud.google.com/apis/library/aiplatform.googleapis.com). To build and deploy agents with features like Agent Runtime or Agent Studio you might also need the Cloud Storage (`storage.googleapis.com`), Cloud Logging (`logging.googleapis.com`), Cloud Monitoring (`monitoring.googleapis.com`), Cloud Trace (`cloudtrace.googleapis.com`), Cloud Resource Manager (`cloudresourcemanager.googleapis.com`) and Artifact Registry (`artifactregistry.googleapis.com`) APIs.
- Migration steps assume prompt data from Google AI Studio saved in Google Drive. You can reuse the Google Cloud project that generated the Gemini API key or create a new one.
- Supported regions can differ between the Gemini API and Agent Platform. Any models created in Google AI Studio must be retrained in Agent Platform.
- Step 1, prompts: download from the **AI_Studio** folder in Drive, rename `.txt` to `.json`, then use Agent Studio **Prompt management** > **Import prompt**; bulk upload requires manually combining prompts into a single JSON file.
- Step 2, training data: upload to a Cloud Storage bucket (see the tuning introduction).
- Step 3, delete unused API keys: deleting takes a few minutes to propagate, after which traffic using the key is rejected. If you delete a key still used in production, recover it with `gcloud beta services api-keys undelete`. The gcloud 593.0.0 help for `gcloud services api-keys undelete KEY` says "API Keys that are deleted will be retained in the system for 30 days." and gives `KEY` as "ID of the key or fully qualified identifier for the key" (for example `projects/myproject/locations/global/keys/1234`); `--key-string` would put the key in the command's arguments (not in the official docs). Confirm the key is unused before deleting.
- Agent Gateway and Google Workspace integrations might require enabling additional APIs.
- This page is about the Agent Platform endpoint and IAM; the Gemini Developer API and its API keys are the `google-gemini-api` skill.
- The source has no code block; the snippet is borrowed from the SDK overview page. `GOOGLE_GENAI_USE_ENTERPRISE` is read by google-genai 3.6.1 (`google/genai/_api_client.py`), which also still accepts the older `GOOGLE_GENAI_USE_VERTEXAI` used on some other pages.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/migrate-google-ai (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- The Authentication cell is the source's; Agent Platform also takes user ADC ([authentication.md](./authentication.md)) and API keys ([api-keys.md](./api-keys.md)).

## Related

- [sdks-overview.md](./sdks-overview.md)
- [api-keys.md](./api-keys.md)
- [gcp-auth.md](./gcp-auth.md)

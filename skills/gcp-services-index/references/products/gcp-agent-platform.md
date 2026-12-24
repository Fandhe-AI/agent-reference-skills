---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-agent-platform

## Signature / Usage

Owner skill: `gcp-agent-platform` (status: 収録済み). gcloud groups: `agent-identity`, `agent-registry`, `ai`, `ai-platform`, `developer-knowledge`, `gemini`, `mldiagnostics`, `vector-search`.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| Agent Gateway | — | — | — | `agentgateway.` | 1 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/agentgateway | 収録済み |
| Agent Identity API | `agentidentity.googleapis.com` (v1, v1alpha, v1beta) | — | — | `agentidentity.` | 4 | — | — | https://cloud.google.com/iam/docs/ | 収録済み |
| Agent Registry | `agentregistry.googleapis.com` (v1, v1alpha) | Agent Registry is a centralized, unified catalog that lets you store, discover, and govern Model Context Protocol (MCP) servers, tools, and AI agents within Google Cloud. | — | `agentregistry.` | 4 | — | — | https://docs.cloud.google.com/agent-registry/overview | 収録済み |
| AI Platform | `ml.googleapis.com` (v1) | An API to enable creating and using machine learning models. | — | `ml.` | 9 | — | Shut down | https://cloud.google.com/ml/ | 収録済み |
| AI Platform Data Labeling Service | `datalabeling.googleapis.com` (v1beta1) | Public API for Google Cloud AI Data Labeling Service. | — | `datalabeling.` | 4 | — | Shut down | https://cloud.google.com/data-labeling/docs/ | 収録済み |
| AutoML | — | — | — | `automl.` | 5 | — | Shut down | https://docs.cloud.google.com/iam/docs/roles-permissions/automl | 収録済み |
| Business AI Code | — | — | — | `businessaicode.` | 2 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/businessaicode | 収録済み |
| Gemini API (IAM roles only; for the API itself use the google-gemini-api skill) | — | — | — | `generativelanguage.` | 1 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/generativelanguage | 収録済み |
| Gemini Cloud Assist | — | — | — | `geminicloudassist.` | 10 | Duet AI in Google Cloud | Deprecated (Gemini Cloud Assist investigations only: creating, running and editing need Premium Support or account-team access) | https://docs.cloud.google.com/iam/docs/roles-permissions/geminicloudassist | 収録済み |
| Gemini Code Assist Management | — | — | — | `geminicodeassistmanagement.` | 1 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/geminicodeassistmanagement | 収録済み |
| Gemini Enterprise Agent Platform | `aiplatform.googleapis.com` (v1, v1beta1) | Build, scale, govern, and optimize sophisticated agents and models. | `ai` | `aiplatform.` | 48 | Vertex AI | Deprecated (some features only: Explainable AI, Feature Store (Legacy), the Generative AI module of the SDK, legacy Pipelines and the retired text-bison / chat-bison / code-gecko model IDs; also Feature Store Optimized online serving (the deprecations row recommends migrating to Bigtable online serving) and NVIDIA P100 GPUs for training / inference (end of support); the service continues) | https://cloud.google.com/vertex-ai/ | 収録済み |
| Gemini for Google Cloud API | — | — | — | `cloudaicompanion.` | 15 | Duet AI in Google Cloud | Deprecated (new Gemini Code Assist Standard and Enterprise subscriptions only) | https://docs.cloud.google.com/iam/docs/roles-permissions/cloudaicompanion | 収録済み |
| Google Cloud MCP servers | — | — | — | `mcp.` | 2 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/mcp | 収録済み |
| IAM Connectors | — | — | — | `iamconnectors.` | 4 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/iamconnectors | 収録済み |
| Recommendations | — | — | — | `automlrecommendations.` | 5 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/automlrecommendations | 収録済み |
| SecLM | — | — | — | `seclm.` | 1 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/seclm | 収録済み |
| Vector Search | — | — | `vector-search` | `vectorsearch.` | 6 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/vectorsearch | 収録済み |

```bash
gcloud --help
gcloud agent-identity --help
```

The first command shows the top-level help, which lists the GA command groups; the second lists the commands of one group (replace `agent-identity` with another group in the list above; a group without GA commands needs `gcloud alpha` or `gcloud beta` before its name). Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (364 services) as of 2026-12-23.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Lifecycle (Gemini Enterprise Agent Platform): Deprecated (some features only: Explainable AI, Feature Store (Legacy), the Generative AI module of the SDK, legacy Pipelines and the retired text-bison / chat-bison / code-gecko model IDs; also Feature Store Optimized online serving (the deprecations row recommends migrating to Bigtable online serving) and NVIDIA P100 GPUs for training / inference (end of support); the service continues). Dates: Vertex Explainable AI (deprecated March 16, 2026, sunset March 16, 2027); Vertex AI Feature Store (Legacy) and Feature Store Optimized online serving (deprecated February 17, 2026, sunset February 17, 2027; the rows also say "Beginning on May 17, 2026, no new features will be added"); Generative AI module in the Vertex AI SDK (deprecated June 24, 2025, removed June 24, 2026); Legacy AI Platform Pipelines (shutdown January 31, 2025); retired model IDs text-bison, chat-bison, code-gecko (retired April 21, 2025, model-versions page); NVIDIA P100 GPUs (end of support September 15, 2026, training/configure-compute and predictions/using-nvidia-triton pages, which link to compute/docs/eol/p100-eos). Successor: Agent Platform features named on the deprecations page; gemini-2.5-flash-lite / gemini-embedding-001 for the retired model IDs (model-versions page). Source: https://docs.cloud.google.com/vertex-ai/docs/deprecations.md.txt (retrieved 2026-11-28).
- Lifecycle (AutoML): Shut down. Dates: Legacy AutoML Vision/Video Intelligence July 31, 2024; Tables July 24, 2024; Natural Language Aug 7, 2024 (deprecated Jan 23 / Jul 31, 2023). AutoML Video July 31, 2025; AutoML Text June 15, 2025; AutoML Translation Sept 30, 2025. Successor: Vertex AI (Gemini tuning for Video/Text; Cloud Translation - Advanced for Translation). Source: https://docs.cloud.google.com/vertex-ai/docs/deprecations.md.txt (retrieved 2026-11-28).
- Lifecycle (Gemini Cloud Assist): Deprecated (Gemini Cloud Assist investigations only: creating, running and editing need Premium Support or account-team access). Dates: deprecated April 10, 2026; shutdown April 10, 2026 (restriction, not removal). Source: https://docs.cloud.google.com/cloud-assist/deprecations/features.md.txt (retrieved 2026-11-21).
- Lifecycle (Gemini for Google Cloud API): Deprecated (new Gemini Code Assist Standard and Enterprise subscriptions only). Dates: new subscriptions: October 9, 2026; annual renewals and additional licenses: January 31, 2027; monthly renewals: December 31, 2027 (no shutdown date in the table). Source: https://docs.cloud.google.com/gemini/docs/deprecations/features.md.txt (retrieved 2026-11-21).
- Lifecycle (AI Platform): Shut down. Dates: Legacy AI Platform Training: deprecated January 23, 2023, shutdown April 7, 2025; Legacy AI Platform Prediction: deprecated January 23, 2023, shutdown April 7, 2025. Successor: Agent Platform (formerly Vertex AI) custom training and inference. Source: https://docs.cloud.google.com/vertex-ai/docs/deprecations.md.txt (retrieved 2026-11-21).
- Lifecycle (AI Platform Data Labeling Service): Shut down. Dates: Legacy AI Platform Data Labeling Service: deprecated January 23, 2023, shutdown January 31, 2025; Vertex AI Data Labeling Service: deprecated June 30, 2023, shutdown October 3, 2024. Successor: Google Cloud console labels / partners (Labelbox, Snorkel via Marketplace). Source: https://docs.cloud.google.com/vertex-ai/docs/deprecations.md.txt (retrieved 2026-11-14).
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (Gemini Enterprise Agent Platform: 2026-11-28) (AutoML: 2026-11-28) (Gemini for Google Cloud API: 2026-11-21) (Gemini Cloud Assist: 2026-11-21) (AI Platform: 2026-11-21) (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-12-23; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)

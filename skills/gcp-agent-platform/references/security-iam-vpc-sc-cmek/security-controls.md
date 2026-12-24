---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls
---

# Security controls by Generative AI feature

Agent Platform implements Google Cloud security controls (data residency at rest, CMEK, VPC Service Controls and Access Transparency) for models and training data. The matrix below shows which control each Generative AI feature supports. Security controls are not supported for preview models.

## Signature / Usage

### Grant the key permission needed for CMEK on a feature

The page has no code of its own. CMEK for a feature requires giving the Agent Platform service agent access to your Cloud KMS key.

```bash
gcloud kms keys add-iam-policy-binding KEY_NAME \
  --keyring=KEY_RING_NAME \
  --location=REGION \
  --project=KMS_PROJECT_ID \
  --member=serviceAccount:service-AI_PLATFORM_PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com \
  --role=roles/cloudkms.cryptoKeyEncrypterDecrypter
```

## Options / Props

### Security controls matrix

| Model or feature group | Feature | [Data residency (at rest)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency) | [Customer-managed encryption keys (CMEK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek) | [VPC Service Controls (VPC-SC)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/vpc-service-controls) | [Access Transparency (AXT)](https://docs.cloud.google.com/assured-workloads/access-transparency/docs/overview) |
|---|---|---|---|---|---|
| Gemini Helium | Online prediction | No | Yes | Yes | Yes |
| Gemini Helium | Batch inference | No | Yes | Yes | Yes |
| Gemini Helium | Context caching | No | No | Yes | Yes |
| Gemini Helium for cyber | Online prediction | No | Yes | Yes | Yes |
| Gemini Helium for cyber | Batch inference | No | Yes | Yes | Yes |
| Gemini Helium for cyber | Context caching | No | No | Yes | Yes |
| Gemini 4 Neon | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 4 Neon | Batch inference | Yes | Yes | Yes | Yes |
| Gemini 4 Neon | Context caching | Yes | No | Yes | Yes |
| Gemini 4 Neon for cyber | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 4 Neon for cyber | Batch inference | Yes | Yes | Yes | Yes |
| Gemini 4 Neon for cyber | Context caching | Yes | No | Yes | Yes |
| Gemini 4 Hydrogen | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 4 Hydrogen | Batch inference | Yes | Yes | Yes | Yes |
| Gemini 4 Hydrogen | Context caching | Yes | No | Yes | Yes |
| Gemini 4 Carbon | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 4 Carbon | Batch inference | Yes | Yes | Yes | Yes |
| Gemini 4 Carbon | Context caching | Yes | No | Yes | Yes |
| Gemini 4 Carbon for cyber | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 4 Carbon for cyber | Batch inference | Yes | Yes | Yes | Yes |
| Gemini 4 Carbon for cyber | Context caching | Yes | No | Yes | Yes |
| Gemini 4 Argon | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 4 Argon | Batch inference | Yes | Yes | Yes | Yes |
| Gemini 4 Argon | Context caching | Yes | No | Yes | Yes |
| Gemini 4 Argon Cyber Permissive | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 4 Argon Cyber Permissive | Batch inference | Yes | Yes | Yes | Yes |
| Gemini 4 Argon Cyber Permissive | Context caching | Yes | No | Yes | Yes |
| Gemini 3.8 Live | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 3.8 Flash Cyber | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 3.8 Flash Cyber | Context caching | Yes | Yes (not durable implicit caching) | Yes | Yes |
| Gemini 3.8 Flash | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 3.8 Flash | Batch inference | Yes | Yes | Yes | No |
| Gemini 3.8 Flash | Tuning | Yes | Yes | Yes | No |
| Gemini 3.8 Flash | Context caching | Yes | Yes (not durable implicit caching) | Yes | Yes |
| Gemini Omni 1.2 Flash | Online prediction | No | No | Yes | Yes |
| Gemini 3.7 Flash | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 3.7 Flash | Batch inference | Yes | Yes | Yes | No |
| Gemini 3.7 Flash | Context caching | Yes | Yes (not durable implicit caching) | Yes | Yes |
| Gemini 3.6 Flash | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 3.6 Flash | Batch inference | Yes | Yes | Yes | No |
| Gemini 3.6 Flash | Context caching | Yes | Yes (not durable implicit caching) | Yes | Yes |
| Gemini 3.5 Flash-Lite | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 3.5 Flash-Lite | Batch inference | Yes | Yes | Yes | No |
| Gemini 3.5 Flash-Lite | Context caching | Yes | Yes (not durable implicit caching) | Yes | Yes |
| Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite) | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite) | Batch inference | Yes | No | Yes | No |
| Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite) | Context caching | Yes | Yes (not durable implicit caching) | Yes | Yes |
| Gemini 3 Pro Image | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 3 Pro Image | Batch inference | Yes | No | Yes | No |
| Gemini 3 Pro Image | Context caching | Yes | Yes (not durable implicit caching) | Yes | Yes |
| Gemini Nano Banana 3 | Online prediction | No | No | Yes | Yes |
| Gemini Nano Banana 3 | Context caching | No | No | Yes | Yes |
| Gemini Nano Banana 3 | Batch inference | No | No | Yes | No |
| Gemini Nano Banana 2.1 | Online prediction | Yes | Yes | Yes | Yes |
| Gemini Nano Banana 2.1 | Batch inference | Yes | No | Yes | No |
| Gemini Nano Banana 2.1 | Context caching | Yes | Yes (not durable implicit caching) | Yes | Yes |
| Gemini 3.1 Flash Image | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 3.1 Flash Image | Batch inference | Yes | No | Yes | No |
| Gemini 3.1 Flash Image | Context caching | Yes | Yes (not durable implicit caching) | Yes | Yes |
| Gemini 3.5 Flash | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 3.5 Flash | Batch inference | Yes | Yes | Yes | No |
| Gemini 3.5 Flash | Tuning | Yes | Yes | Yes | No |
| Gemini 3.5 Flash | Context caching | Yes | Yes (not durable implicit caching) | Yes | Yes |
| Gemini 3.1 Flash-Lite | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 3.1 Flash-Lite | Batch inference | Yes | Yes | Yes | No |
| Gemini 3.1 Flash-Lite | Context caching | Yes | Yes (not durable implicit caching) | Yes | Yes |
| Gemini 2.5 Pro (past retirement date) | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 2.5 Pro (past retirement date) | Batch inference | Yes | No | Yes | No |
| Gemini 2.5 Pro (past retirement date) | Tuning | Yes | Yes | Yes | No |
| Gemini 2.5 Pro (past retirement date) | Context caching | Yes | Yes (not durable implicit caching) | Yes | Yes |
| Gemini 2.5 Pro (past retirement date) | RAG Engine | No | Yes | Yes | No |
| Gemini 2.5 Pro (past retirement date) | Grounding with Google Search and Grounding with Google Maps | No | No | No | No |
| Gemini 2.5 Flash Image | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 2.5 Flash Image | Batch inference | Yes | No | Yes | No |
| Gemini 2.5 Flash (past retirement date) | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 2.5 Flash (past retirement date) | Batch inference | Yes | No | Yes | No |
| Gemini 2.5 Flash (past retirement date) | Tuning | Yes | Yes | Yes | No |
| Gemini 2.5 Flash (past retirement date) | Context caching | Yes | Yes (not durable implicit caching) | Yes | Yes |
| Gemini 2.5 Flash (past retirement date) | RAG Engine | No | Yes | Yes | No |
| Gemini 2.5 Flash (past retirement date) | Grounding with Google Search and Grounding with Google Maps | No | No | No | No |
| Gemini 2.5 Flash-Lite (past retirement date) | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 2.5 Flash-Lite (past retirement date) | Batch inference | Yes | No | Yes | No |
| Gemini 2.5 Flash-Lite (past retirement date) | Tuning | Yes | Yes | Yes | No |
| Gemini 2.5 Flash-Lite (past retirement date) | Context caching | Yes | Yes (not durable implicit caching) | Yes | Yes |
| Gemini 2.5 Flash-Lite (past retirement date) | RAG Engine | No | Yes | Yes | No |
| Gemini 2.5 Flash-Lite (past retirement date) | Grounding with Google Search and Grounding with Google Maps | No | No | No | No |
| Gemini 2.5 Flash with Gemini Live API native audio | Online prediction | Yes | No | Yes | Yes |
| Gemini Transcribe 1 | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 3.5 Transcribe | Online prediction | Yes | Yes | Yes | Yes |
| Gemini 4 Live Translate | Online prediction | No | No | Yes | Yes |
| Deferred tier | Deferred model calls | No | No | Yes | Yes |
| Gemini Embedding 2 | Online prediction | No | No | Yes | No |
| Embeddings for Multimodal | Online prediction | Yes | Yes | Yes | Yes |
| Embeddings for Multimodal | Batch prediction | Yes | Yes | Yes | Yes |
| Embeddings for Multimodal | Tuning | Yes | Yes | Yes | Yes |
| Embeddings for Text | Online prediction | Yes | Yes | Yes | Yes |
| Embeddings for Text | Batch prediction | Yes | Yes | Yes | Yes |
| Embeddings for Text | Tuning | Yes | Yes | Yes | Yes |
| Embeddings for Text | RAG Engine | No | Yes | Yes | No |
| Veo for Video Generation | Online prediction | Yes | No | No | Yes |
| Partner Models (MaaS) (OpenAI flagship models: see Notes) | Online prediction | Yes | Yes | Yes | Yes |
| Open Models (MaaS) | Online prediction | Yes | Yes | Yes | Yes |

### Deferred tier controls

From the section of the same name in the source: turns are queued and their state is persisted on the global endpoint. Beyond the table row, Cloud Audit Logs and FedRAMP High are supported; stateless zero data retention (ZDR), DoD IL5 and ITAR aren't. External `mcp_server` tools aren't allowed inside a VPC-SC perimeter. Deferred execution requires `store=true`: `store=false`, or enforcing the `constraints/vertexai.disableAPIStorage` organization policy, fails with HTTP 400 (`"code": "invalid_request"`).

## Notes

- Security controls are not supported for preview models.
- Not in the official docs: the data residency (at rest) `Yes` of the Context caching rows holds for durable implicit caching only with a regional or multi-regional endpoint; with the global endpoint, requests and their cached data can be served from any region ([zero-data-retention.md](./zero-data-retention.md)). Where ML processing happens also depends on the endpoint ([data-residency.md](./data-residency.md)).
- The source says prompt logging for Partner and Open Models (MaaS) is turned off by default and adheres to the Agent Platform Zero Data Retention policy. Corrected from the official docs: not for OpenAI flagship models, whose prompts, file inputs and responses Google Cloud logs by default for up to 30 days (the ZDR page says in the `us` multi-region, the abuse monitoring page's rule for non-Google Advanced AI models says in the customer-selected region or multi-region; confirm the location for your contract); ZDR for them is off by default and approved per project, and other Advanced AI models may also be subject to logging ([zero-data-retention.md](./zero-data-retention.md); https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention).
- Adapted from the official docs: the source page is one table with a heading row per model or feature group and icons labeled "Supported" / "Not supported"; here each heading is a column of its rows and the icons are `Yes` / `No`. The Markdown twin of the page, retrieved the same day, drops most heading rows and lacks the Gemini 4 Neon blocks, the Tuning row of Gemini 3.8 Flash and the Deferred tier row, so the table comes from the rendered page (retrieved 2026-11-25 and rechecked 2026-12-24). The source now writes the Gemini 4 names without the number (for example "Gemini Neon" for `gemini-4-neon`). "not durable implicit caching" is from [zero-data-retention.md](./zero-data-retention.md): "Customer-managed encryption keys (CMEK) aren't supported for durable caching."
- Adapted from the official docs: the source table doesn't mark retired models; rows marked "past retirement date" are for models whose retirement date on the model versions page has passed (as of 2026-12-24; date; replacement listed there), so don't choose them for new work: Gemini 2.5 Pro (October 20, 2026; `gemini-3.8-flash` or `gemini-3.5-flash`), Gemini 2.5 Flash (October 20, 2026; `gemini-3.8-flash` or `gemini-3.5-flash-lite`) and Gemini 2.5 Flash-Lite (October 20, 2026; `gemini-3.8-flash`, `gemini-3.5-flash-lite` or Gemma 4). Gemini 3.6 Flash and Gemini 3.7 Flash retire January 28, 2027 (`gemini-4-hydrogen`), and `gemini-live-2.5-flash-native-audio` March 31, 2027 (`gemini-3.8-live`) (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-12-24).
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/security-controls (retrieved 2026-11-25; table and Deferred tier controls rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Not in the official docs: if the key's policy has conditional bindings, gcloud 593.0.0 (`iam_util.py`) asks for a condition, and stops in non-interactive mode; then check the existing conditions and pass the condition you need with `--condition` (`None` adds an unconditional grant).

## Related

- [cmek.md](./cmek.md)
- [vpc-service-controls.md](./vpc-service-controls.md)
- [data-residency.md](./data-residency.md)
- [zero-data-retention.md](./zero-data-retention.md)

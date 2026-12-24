---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning
---

# About supervised fine-tuning for Gemini models

Supervised fine-tuning (SFT) adapts model behavior with a labeled dataset by adjusting the model's weights to minimize the difference between its predictions and the actual labels. It suits well-defined tasks with labeled data (classification, summarization, extractive question answering, chat) and can tune text, image, audio, video and document data. This page lists supported models, dataset limits per model, regions, quota and known issues.

## Signature / Usage

### Configure the tuning job region (Google Gen AI SDK)

Adapted (not in the official docs): the source's comment `# Use us-central1 for Gemini 2.5 and earlier models` is moved to Notes; for Gemini 3 and later set `GOOGLE_CLOUD_LOCATION` to `us` or `eu`.

```bash
export GOOGLE_CLOUD_PROJECT=PROJECT_ID
export GOOGLE_CLOUD_LOCATION=us
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

### Configure the tuning job region (REST `tuningJobs.create`)

Replace both instances of `TUNING_JOB_REGION` with the region where the job runs.

Gemini 3 and later:

```text
https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
```

Gemini 2.5 and earlier (listed as retired, Notes):

```text
https://TUNING_JOB_REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs
```

## Options / Props

### Dataset limits: Gemini 3.8 Flash, Gemini 3.5 Flash, Gemini 3.5 Flash-Lite

| Specification | Value |
|---|---|
| Maximum input and output tokens per training example | 131,072 |
| Maximum input and output serving tokens | Same as base Gemini model |
| Maximum number of examples in a validation dataset | 5000 examples or 30% of the number of training examples if there are more than 1000 validation examples |
| Maximum training dataset file size | 1GB for JSONL |
| Maximum training dataset size | 10M text-only examples or 300K multimodal examples |
| Adapter size | Supported values are 1, 2, 4, 8, and 16 |
| Supported endpoint for model tuning | `us` and `eu` multi-region endpoints only |
| Supported endpoint for tuned model serving | `us` and `eu` multi-region endpoints, and `global` |
| UI support | No |

### Dataset limits: Gemini 3.1 Flash-Lite

| Specification | Value |
|---|---|
| Maximum input and output tokens per training example | 131,072 |
| Maximum input and output serving tokens | Same as base Gemini model |
| Maximum number of examples in a validation dataset | 5000 examples or 30% of the number of training examples if there are more than 1000 validation examples |
| Maximum training dataset file size | 1GB for JSONL |
| Maximum training dataset size | 10M text-only examples or 300K multimodal examples |
| Adapter size | Supported values are 1, 2, 4, 8, and 16 |
| Supported endpoint for model tuning | `us` and `eu` multi-region endpoints only |
| Supported endpoint for tuned model serving | `us` and `eu` multi-region endpoints, and `global` |
| UI support | No |

### Dataset limits: Gemini 2.5 Flash, Gemini 2.5 Flash-Lite (listed as retired, Notes)

| Specification | Value |
|---|---|
| Maximum input and output tokens per training example | 131,072 |
| Maximum input and output serving tokens | Same as base Gemini model |
| Maximum number of examples in a validation dataset | 5000 examples or 30% of the number of training examples if there are more than 1000 validation examples |
| Maximum training dataset file size | 1GB for JSONL |
| Maximum training dataset size | 10M text-only examples or 300K multimodal examples |
| Adapter size | Supported values are 1, 2, 4, 8, and 16 |

### Dataset limits: Gemini 2.5 Pro (listed as retired, Notes)

| Specification | Value |
|---|---|
| Maximum input and output tokens per training example | 131,072 |
| Maximum input and output serving tokens | Same as base Gemini model |
| Maximum number of examples in a validation dataset | 5000 examples or 30% of the number of training examples if there are more than 1000 validation examples |
| Maximum training dataset file size | 1GB for JSONL |
| Maximum training dataset size | 10M text-only examples or 300K multimodal examples |
| Adapter size | Supported values are 1, 2, 4, and 8 |

## Notes

- Adapted from the official docs: the source's environment example ends `GOOGLE_CLOUD_LOCATION=us` with the comment "Use us-central1 for Gemini 2.5 and earlier models"; it is kept here, for existing Gemini 2.5 jobs and models (listed as retired), not in the example.
- Supported models (list from the source, retrieved 2026-12-24): Gemini 3.8 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Flash-Lite, Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash. Listed as retired: the model versions page gives `gemini-2.5-pro`, `gemini-2.5-flash` and `gemini-2.5-flash-lite` the retirement date October 20, 2026, so do not start new jobs on them. Current: `gemini-3.8-flash` September 2, 2027 or later, `gemini-3.5-flash-lite` July 21, 2027 or later, `gemini-3.5-flash` May 19, 2027 or later, `gemini-3.1-flash-lite` May 7, 2027 or later (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21).
- Limitations: supervised fine-tuning is not a Covered Service and is excluded from the SLO of any Service Level Agreement.
- The global region does not support Customer-Managed Encryption Keys (CMEK) and does not support Data Residency Zones (DRZ). Tuned model artifacts (adapters) for global models are stored in the US region because Cloud Storage does not offer a global bucket location.
- For models that support thinking, the source recommends the thinking level `LOW` (Gemini 3.8 Flash) or `MINIMAL` (other Gemini 3 models), or a thinking budget of `0` ("for Gemini 2.5 and earlier models") to improve performance and reduce costs for tuned tasks; SFT omits the thinking process. Set `0` only for Gemini 2.5 Flash and Flash-Lite: the thinking page says "You can't turn off thinking for Gemini 2.5 Pro." and lists 128 as its minimum budget. To tune multi-step reasoning with `HIGH` thinking level, use reinforcement learning fine-tuning.
- Known issue: applying controlled generation at inference on tuned models can decrease quality because it isn't applied during tuning. SFT already teaches structured output, so controlled generation is not needed on tuned models. Not in the official docs: this does not make a tuned model's output match a schema; if a strict schema is required, validate each response (next Note).
- Not in the official docs: the source says that controlled generation on tuned models "can result in decreased model quality" and that SFT "effectively customizes the model to generate structured output"; that a tuned model always returns a given format or schema is not stated in the official docs, so when a strict format is the contract, validate each response before using it.
- User data (the transformed dataset and the tuned model) is stored in the tuning job region. During tuning, computation can be offloaded transparently to other `US` or `EU` regions for available accelerators.
- Console tuning is available for Gemini 2.5 and earlier models only (the 2.5 models' listed retirement date is October 20, 2026, https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21), with the region chosen in the **Region** drop-down on the **Model details** page.
- Quota: enforced on the number of concurrent tuning jobs. Every project has a default quota to run at least one tuning job. This is a global quota shared across all regions and supported models; request additional quota for `Global concurrent tuning jobs`. For automatic evaluation during tuning see the Gen AI evaluation service quotas.
- Pricing: training tokens = tokens in the training dataset multiplied by the number of epochs. Inference costs for the tuned model still apply, at the same price for each stable Gemini version. Evaluations run during tuning are charged as batch prediction jobs. Prices are not copied; see https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#model-tuning.
- Use cases named by the source: classification (specific word or phrase output), summarization in a specific format (for example removing PII), extractive question answering, chat persona; also when prompts are not consistent enough, the task is too complicated to define in a prompt, or to shorten context by removing few-shot examples.
- Evaluating tuned models: tuning and validation metrics after the job, or the integrated Gen AI evaluation service (Preview), which supports these interfaces, models and regions: "**Supported interfaces**: Google Gen AI SDK and REST API."; "**Supported models**: `gemini-2.5-pro`, `gemini-2.5-flash`, and `gemini-2.5-flash-lite`." (all listed as retired, above); supported regions are listed at https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview#supported-regions.
- Agent Platform was formerly Vertex AI.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning (retrieved 2026-11-21; supported models, dataset limits and thinking settings rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Not in the official docs: the validation-dataset row is the source's wording in all four tables ("5000 examples or 30% of the number of training examples if there are more than 1000 validation examples"); the source does not say which of the two limits applies when they differ.
- The source labels the two `tuningJobs` URLs `bash`; they are URLs, not commands, so they are shown as `text`.

## Related

- [tuning.md](./tuning.md)
- [prepare-data.md](./prepare-data.md)
- [use.md](./use.md)
- [manage-tuning-jobs.md](./manage-tuning-jobs.md)

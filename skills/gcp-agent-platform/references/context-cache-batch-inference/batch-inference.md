---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference
---

# Batch inference overview

Gemini batch inference (formerly batch prediction) gives asynchronous, high-throughput, cost-effective inference for large-scale processing at a 50% discount compared to real-time inference, with a 24 hour turnaround target. Submit one batch job, then retrieve the results when processing completes.

## Signature / Usage

Request body shape for a BigQuery-based batch job (see the BigQuery page for the full flow):

```json
{
  "displayName": "my-bigquery-batch-inference-job",
  "model": "MODEL_PATH",
  "inputConfig": {
    "instancesFormat": "bigquery",
    "bigquerySource":{
      "inputUri" : "INPUT_URI"
    }
  },
  "outputConfig": {
    "predictionsFormat": "OUTPUT_FORMAT",
    "DESTINATION": {
      "OUTPUT_URI_FIELD_NAME": "OUTPUT_URI"
    }
  }
}
```

## Notes

- Limits: no predefined quota limits (a large shared pool of resources, dynamically allocated based on availability and real-time demand; jobs may queue for capacity); a job remains in queue for up to 72 hours before it expires; a single batch job may include up to 200,000 requests, and Cloud Storage input also has a 1GB file size limit; most jobs complete within 24 hours after they start running (queue time not counted), after which incomplete jobs are cancelled and you are charged only for completed requests; image output is limited to the default 1K resolution (2K and 4K are not supported).
- Embedding limits: Gemini embedding models (Preview) `gemini-embedding-001` and `gemini-embedding-2` support up to 1,000,000 rows per batch job and up to 10,000 concurrent batch jobs in the queue per project (this page's source; its relation to the embedding batch guide's "no predefined concurrency quotas" is not settled, see Notes); legacy text embedding models (all stable versions, including `text-embedding-004`, `text-embedding-005`, and `text-multilingual-embedding-002`) support up to 30,000 prompts per request.
- Discount stacking with implicit caching: on supported Gemini 3 and later models the cache and batch discounts stack, for a 95% total discount on cached input tokens compared to standard input tokens; on Gemini 2.5 models they don't stack, and the 90% cache hit discount takes precedence over the batch discount.
- Gemini models that support batch inference (list retrieved 2026-12-24): Gemini 4 Neon for cyber, Gemini 4 Neon, Gemini Nano Banana 3, Gemini Nano Banana 2.1, Gemini 4 Hydrogen, Gemini Helium for cyber, Gemini Helium, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite Image (Nano Banana 2 Lite), Gemini 3.1 Flash-Lite, Gemini 3.1 Flash Image (Nano Banana 2), Gemini 3 Pro Image (Nano Banana Pro), Gemini 3 Flash (preview), Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash Image, Gemini 2.5 Flash.
- Batch inference isn't supported for tuned Gemini 3 and later models.
- Global endpoint: supported for base Gemini models, not for tuned Gemini models. It improves availability by serving from any region supported by the model but doesn't support data residency requirements; use regional endpoints for those.
- Unsupported features: Provisioned Throughput, explicit caching and RAG. Batch implicit caching isn't supported in Gemini 2.0 Flash or Gemini 2.0 Flash-Lite. Implicit caching is enabled by default for Gemini 2.5 and later (90% discount on cached input tokens).
- Embedding batch jobs use a different input and output schema than text generation jobs, and the request limits for Gemini text generation don't apply to them (see the Get batch embeddings inferences page).
- You can cancel a job at any time; completed work is returned and you are charged only for completed work.
- Batch inference isn't a Covered Service and is excluded from the SLO of any SLA.
- Best practices: combine small jobs into one large job (one job with 200,000 requests beats 1,000 jobs with 200 each; avoid jobs under 1,000 requests); plan for queue turnaround; monitor job status; use batch for tasks that don't need an immediate response.
- Typical uses: content generation, data annotation and classification, offline analysis, embedding generation.
- Cloud Storage input: this category has no page for it. The official guide is Create a batch job with Cloud Storage (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/new-job-from-cloud-storage): "Batch inference for Gemini models accepts one JSON Lines (JSONL) file stored in Cloud Storage as input data. Each line in the batch input data is a request to the model." The BigQuery flow is in new-job-from-bigquery.md.
- The source page has no code block; the snippet is the BigQuery batch job request body from the BigQuery page.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference/new-job-from-bigquery (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/batch-inference (retrieved 2026-11-21; supported models rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency, kept as written: the batch inference page says Gemini embedding models support up to 10,000 concurrent batch jobs in the queue per project ("each project supports up to 10,000 concurrent batch jobs in the queue"), while the Gemini embedding batch page says "There are no predefined concurrency quotas." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/batch-prediction-genai-embeddings). How they relate is not settled.

## Related

- [new-job-from-bigquery.md](./new-job-from-bigquery.md)
- [context-cache-overview.md](./context-cache-overview.md)

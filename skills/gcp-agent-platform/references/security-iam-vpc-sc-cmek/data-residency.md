---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency
---

# Data residency on Agent Platform

Data you store at rest in a customer-selected location (such as custom model weights or metadata) stays there regardless of which Agent Platform endpoint a request calls (caches and logs: Notes); features without data residency at rest are marked `No` in [security-controls.md](./security-controls.md), whose Notes also give the logging exception for OpenAI flagship models. Where ML processing (training, tuning and inference) happens depends on the endpoint type: jurisdictional multi-region endpoints, locational endpoints or global endpoints. Requests to a `global` endpoint may be processed in any Google Cloud location and provide no data residency guarantees. Per-model ML processing locations follow.

## Signature / Usage

### Multi-region endpoint request (borrowed example)

The page has no code of its own. This block from the partner models page sends a model request to the `us` multi-region endpoint (`aiplatform.us.rep.googleapis.com`, location `us`); set `LOCATION=eu` for the `eu` endpoint. It uses Application Default Credentials (gcp-auth.md in overview-setup-sdk).

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). A `case` check picks the API host and stops unless `LOCATION` is `us` or `eu`, instead of the source's exported `ENDPOINT` (Notes).

```bash
PROJECT_ID=YOUR_PROJECT_ID
LOCATION=us
MODEL_ID=claude-opus-4-7
( set +x; set +a; unset TOKEN API_HOST
case "${LOCATION}" in
  us) API_HOST="aiplatform.us.rep.googleapis.com" ;;
  eu) API_HOST="aiplatform.eu.rep.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth application-default print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  "https://${API_HOST}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/anthropic/models/${MODEL_ID}:rawPredict" \
  -d '{
    "max_tokens": 300,
    "messages": [
      {
        "role": "user",
        "content": [
          {
            "type": "text",
            "text": "Why is the sky blue?"
          }
        ]
      }
    ],
    "anthropic_version": "vertex-2023-10-16"
  }' )
```

## Options / Props

### Google models

| Model | US multi-region (processing boundary, not endpoint support) | EU multi-region (processing boundary, not endpoint support) | Brazil (southamerica-east1) | Canada (northamerica-northeast1) | France (europe-west9) | Germany (europe-west3) | Netherlands (europe-west4) | United Kingdom (europe-west2) | Australia (australia-southeast1) | India (asia-south1) | Japan (asia-northeast1) | Singapore (asia-southeast1) | South Korea (asia-northeast3) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gemini 4 Neon (`gemini-4-neon`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 4 Neon for cyber (`gemini-4-neon-cyber-permissive`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 4 Hydrogen (`gemini-4-hydrogen`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 4 Carbon (`gemini-4-carbon`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 4 Carbon for cyber (`gemini-4-carbon-cyber-permissive`) | Yes |   |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 4 Argon (`gemini-4-argon`) | Yes | Yes |   |   |   |   |   | Yes |   |   |   | Yes |   |
| Gemini 4 Argon Cyber Permissive (`gemini-4-argon-cyber-permissive`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.8 Live (`gemini-3.8-live`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.8 Flash (`gemini-3.8-flash`) | Yes | Yes |   | Yes |   |   |   |   |   |   | Yes |   |   |
| Gemini 3.8 Flash Cyber (`gemini-3.8-flash-cyber`) | Yes |   |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.7 Flash (`gemini-3.7-flash`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.6 Flash (`gemini-3.6-flash`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`) | Yes | Yes |   |   |   |   |   |   |   | Yes |   |   |   |
| Gemini 3.5 Flash (`gemini-3.5-flash`) | Yes | Yes |   | Yes |   | Yes |   | Yes | Yes | Yes | Yes | Yes |   |
| Gemini Transcribe 1 (`gemini-transcribe-1, gemini-transcribe-live-1`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.5 Transcribe (`gemini-3.5-transcribe, gemini-3.5-transcribe-live`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.1 Flash Image (`gemini-3.1-flash-image`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 3.1 Flash-Lite (`gemini-3.1-flash-lite`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Flash Live API Native Audio (`gemini-live-2.5-flash-native-audio`) | Yes (single regions only) | Yes (single regions only) |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Flash, 128k (`gemini-2.5-flash`) (past retirement date) | Yes (single regions only) | Yes (single regions only) | Yes | Yes | Yes | Yes |   | Yes | Yes | Yes | Yes | Yes | Yes |
| Gemini 2.5 Flash, 1M (`gemini-2.5-flash`) (past retirement date) | Yes (single regions only) | Yes (single regions only) |   | Yes |   |   |   |   |   |   |   | Yes |   |
| Gemini 2.5 Flash Image (`gemini-2.5-flash-image`) | Yes (single regions only) | Yes (single regions only) |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Flash-Lite (`gemini-2.5-flash-lite`) (past retirement date) | Yes (single regions only) | Yes (single regions only) |   |   |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Pro, 1M (`gemini-2.5-pro`) (past retirement date) | Yes (single regions only) | Yes (single regions only) |   | Yes |   |   |   |   |   |   |   |   |   |
| Gemini 2.5 Pro, 64k (`gemini-2.5-pro`) (past retirement date) | Yes (single regions only) | Yes (single regions only) |   | Yes |   |   |   |   |   |   | Yes |   |   |
| Tuning for Gemini 2.5 Flash (`gemini-2.5-flash`) (past retirement date) | Yes (single regions only) | Yes (single regions only) |   |   |   |   |   |   |   |   |   |   |   |
| Tuning for Gemini 2.5 Flash-Lite (`gemini-2.5-flash-lite`) (past retirement date) | Yes (single regions only) | Yes (single regions only) |   |   |   |   |   |   |   |   |   |   |   |
| Tuning for Gemini 2.5 Pro (`gemini-2.5-pro`) (past retirement date) | Yes (single regions only) | Yes (single regions only) |   |   |   |   |   |   |   |   |   |   |   |
| Gemini Embeddings (`gemini-embedding-001`) | Yes (single regions only) | Yes (single regions only) |   |   |   |   |   |   |   |   |   |   |   |
| Gemini Embedding 2 (`gemini-embedding-2`) | Yes | Yes |   |   |   |   |   |   |   |   |   |   |   |
| Chirp 2: Transcription (`chirp_2`) | Blank in source (us-central1 is listed) | Blank in source (europe-west4 is listed) |   |   |   |   | Yes |   |   |   |   | Yes |   |
| Chirp 3: Transcription (`chirp_3`) | Unconfirmed (source: Yes; no US location listed) | Unconfirmed (source: Yes; no EU location listed) |   |   |   |   |   |   |   |   | Unconfirmed (source: Yes; region not listed) | Yes |   |
| Chirp 3: HD Voices | Unconfirmed (source: Yes; no US location listed) | Unconfirmed (source: Yes; no EU location listed) |   |   | Unconfirmed (source: Yes; region not listed) |   |   |   |   |   | Unconfirmed (source: Yes; region not listed) | Yes |   |
| Chirp 3: Instant Custom Voice | Unconfirmed (source: Yes; no US location listed) | Unconfirmed (source: Yes; no EU location listed) |   |   | Unconfirmed (source: Yes; region not listed) |   |   |   |   |   | Unconfirmed (source: Yes; region not listed) | Yes |   |
| Embeddings for Multimodal | Yes (single regions only) | Yes (single regions only) |   |   |   |   |   |   |   |   |   |   |   |
| Embeddings for Text (`text-embedding-004`) | Yes (single regions only) | Yes (single regions only) |   | Yes |   |   |   | Yes | Yes |   | Yes |   |   |
| Embeddings for Text (`text-embedding-005`) | Yes (single regions only) | Yes (single regions only) |   |   |   |   |   |   |   | Yes |   |   |   |
| Embeddings for Text (`text-multilingual-embedding-002`) | Yes (single regions only) | Yes (single regions only) |   | Yes |   |   |   | Yes |   |   | Yes |   |   |

### Google Cloud partner model support

| Model | US multi-region (processing boundary, not endpoint support) | EU multi-region (processing boundary, not endpoint support) | Belgium (europe-west1) | Netherlands (europe-west4) | Singapore (asia-southeast1) | Taiwan (asia-east1) |
|---|---|---|---|---|---|---|
| Anthropic's Anthropic's Claude Haiku 5.5 on Google Cloud | Yes | Yes |   |   |   |   |
| Anthropic's Claude Opus 5.6 on Google Cloud | Yes | Yes |   |   | Yes (batch predictions only) |   |
| Anthropic's Anthropic's Claude Opus 5.5 on Google Cloud | Yes | Yes |   |   | Yes (batch predictions only) |   |
| Anthropic's Claude Sonnet 5.6 on Google Cloud | Yes | Yes |   |   | Yes (batch predictions only) |   |
| Anthropic's Anthropic's Claude Sonnet 5.5 on Google Cloud | Yes | Yes |   |   | Yes (batch predictions only) |   |
| Anthropic's Anthropic's Claude Sonnet 5 on Google Cloud | Yes | Yes |   |   | Yes (ML processing; no regional endpoint listed) |   |
| Anthropic's Anthropic's Claude Opus 5 on Google Cloud | Yes | Yes |   |   | Yes (ML processing; no regional endpoint listed) |   |
| Anthropic's Claude Fable 5.2 on Google Cloud | Yes | Yes |   |   |   |   |
| Anthropic's Anthropic's Claude Fable 5.1 on Google Cloud | Yes | Yes |   |   | Yes (ML processing; no regional endpoint listed) |   |
| Anthropic's Anthropic's Claude Fable 5 on Google Cloud | Yes | Yes |   |   | Yes (ML processing; no regional endpoint listed) |   |
| Anthropic's Anthropic's Claude Haiku 4.5 on Google Cloud | Yes (single regions only) | Yes (single regions only) | Yes |   |   |   |
| Anthropic's Claude Opus 4.5 on Google Cloud (deprecated) | Yes (single regions only) | Yes (single regions only) | Yes |   | Yes |   |
| Anthropic's Anthropic's Claude Opus 4.8 on Google Cloud | Yes | Yes |   |   |   |   |
| Anthropic's Anthropic's Claude Opus 4.7 on Google Cloud | Yes | Yes |   |   |   |   |
| Anthropic's Anthropic's Claude Opus 4.6 on Google Cloud | Yes (single regions only) | Yes (single regions only) | Yes |   | Yes |   |
| Anthropic's Anthropic's Claude Sonnet 4.6 on Google Cloud | Yes (single regions only) | Yes (single regions only) | Yes |   |   |   |
| Anthropic's Claude 3.5 Haiku on Google Cloud (deprecated; past shutdown date) | Yes (single regions only) | Yes (single regions only) | Yes |   |   |   |
| Anthropic's Claude 3 Haiku on Google Cloud (deprecated; past shutdown date) | Yes (single regions only) | Yes (single regions only) | Yes |   | Yes |   |
| Anthropic's Claude 3.7 Sonnet on Google Cloud (deprecated; past shutdown date) | Yes (single regions only) | Yes (single regions only) | Yes |   |   |   |
| Codestral 2 | Yes (single regions only) | Yes (single regions only) |   | Yes |   |   |
| Mistral Medium 3 | Yes (single regions only) | Yes (single regions only) |   | Yes |   |   |
| Mistral OCR (25.05) | Yes (single regions only) | Yes (single regions only) |   | Yes |   |   |
| Mistral Small 3.1 (25.03) | Yes (single regions only) | Yes (single regions only) |   | Yes |   |   |

### Google Cloud open model support

| Model | US multi-region (processing boundary, not endpoint support) | EU multi-region (processing boundary, not endpoint support) | Singapore (asia-southeast1) |
|---|---|---|---|
| DeepSeek-V4.1-Flash |   |   |   |
| DeepSeek-V4.1-Flash-1017 |   |   |   |
| Gemma 4 26B A4B IT | Unconfirmed (source: Yes; only a global endpoint is listed) |   |   |
| GLM 5.2 |   |   |   |
| gpt-oss 120B | Unconfirmed (source: Yes; only a global endpoint is listed) |   |   |
| Llama 4 Maverick 17B-128E (Preview) | Yes (single regions only) |   |   |
| Llama 4 Scout 17B-16E (Preview) | Yes (single regions only) |   |   |

## Notes

- Endpoint types and ML processing:
  - Jurisdictional multi-region endpoints (`us`, `eu`): Stays within that geographical region (such as the United States or the European Union)
  - Locational endpoints (like `us-central1`, `europe-west1`): Stays within the broader multi-regional or country jurisdiction associated with that region (for example, requests to us-central1 are processed within the United States); in Europe, in-country processing varies by model type
  - Global endpoints (like `https://aiplatform.googleapis.com`): Anywhere globally; no regional isolation or data residency guarantees
- Data at rest (such as custom model weights or metadata) stays in the specific Google Cloud location you chose, independent of the endpoint called. Not in the official docs: this covers resources you create in a location; caches and logs follow their own notes in [zero-data-retention.md](./zero-data-retention.md) (with the global endpoint, durable cached data can be served from any region; for OpenAI flagship model safety logs the ZDR page says the `us` multi-region and the abuse monitoring page's general rule says the customer-selected region; confirm the location for your contract). "ML processing" means processing that produces model weights (tuning and training) or applies the model to data for inference.
- The European Union multi-region (`eu`) endpoint strictly covers data residency within EU member states; geographies outside the European Union political boundary, including the United Kingdom and Switzerland, are excluded from this endpoint.
- Multi-region endpoints remove regional resource silos: instead of separate Provisioned Throughput allocations for individual regions (such as `us-central1` and `us-east4`) you can deploy a single Provisioned Throughput commitment covering the whole jurisdictional boundary (such as the United States). Purchasing Provisioned Throughput is a commitment.
- Multi-region endpoints are a foundational technical capability toward DoD Impact Level 5 (IL5) or ITAR requirements, but full compliance also needs customer-managed architecture, identity and access controls. Important: "Models not explicitly listed as supporting US multi-regions don't meet DoD IL5 commitments." IL5 customers must restrict access to those models on Global endpoints through organizational policies that block global endpoint traffic. The source says "locational endpoints meet standard enterprise data governance and sovereign requirements (such as GDPR and HIPAA)". Not in the official docs: an endpoint only sets where ML processing of supported models happens; whether a workload meets a regulation also depends on the model, features, storage and logging, so check it separately. Workloads needing DoD IL5 or ITAR isolation should use jurisdictional endpoints as part of a broader compliant architecture.
- European locational endpoints: local in-country processing varies by model type (specific models may have local processing in France or Germany, while others are processed within the broader EU multi-region boundary).
- "Checkmarks in the following tables indicate the geographic boundary where ML processing occurs, not which endpoint types a model supports. A checkmark under **US multi-region** or **EU multi-region** applies when you call a supported `us` or `eu` multi-region endpoint or a supported US or EU single-region endpoint." The source's example is `gemini-embedding-001`: no `us` or `eu` endpoint, but requests to `us-central1` or `europe-west4` are processed within that multi-region.
- Not in the official docs: "single regions only", "Unconfirmed" and "Blank in source" cells compare the source's `Yes` with the endpoints that the locations page lists for the model (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-25); it has one row for all Embeddings for Text models. The source's Taiwan cell for Claude Haiku 4.5 is blank (retrieved 2026-12-24).
- Model names in the partner table are copied as the source writes them (including the repeated "Anthropic's Anthropic's" wording and the "(deprecated)" markers), apart from the past-date marks below; the column notes and the cell notes are from the bullets above. Claude model configuration itself belongs to the `anthropic-*` skills.
- Adapted from the official docs: the source table doesn't mark retired models; rows marked "past retirement date" are for models whose retirement date on the model versions page has passed (as of 2026-12-24; date; replacement listed there), so don't choose them for new work: Gemini 2.5 Pro (October 20, 2026; `gemini-3.8-flash` or `gemini-3.5-flash`), Gemini 2.5 Flash (October 20, 2026; `gemini-3.8-flash` or `gemini-3.5-flash-lite`) and Gemini 2.5 Flash-Lite (October 20, 2026; `gemini-3.8-flash`, `gemini-3.5-flash-lite` or Gemma 4). Gemini 3.6 Flash and Gemini 3.7 Flash retire January 28, 2027 (`gemini-4-hydrogen`), and `gemini-live-2.5-flash-native-audio` March 31, 2027 (`gemini-3.8-live`) (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-12-24). Likewise for partner models: Claude 3.5 Haiku was to be shut down July 5, 2026, Claude 3 Haiku August 23, 2026 and Claude 3.7 Sonnet May 11, 2026; Claude Sonnet 4.5 was shut down December 8, 2026, and the source no longer lists it; Claude Opus 4.5 will be shut down January 22, 2027 (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deprecations/partner-models, retrieved 2026-12-24). "Batch predictions only" is from the Claude Opus 5.6, Claude Sonnet 5.6, Claude Opus 5.5 and Claude Sonnet 5.5 model pages, which list `asia-southeast1` only under batch predictions and ML processing; the Claude Sonnet 5, Claude Opus 5, Claude Fable 5 and Claude Fable 5.1 model pages list it only under ML processing (retrieved 2026-12-24).
- Gemini Helium, Gemini Helium for cyber and Gemini Nano Banana 3 have no row in the source table (retrieved 2026-12-24), so a missing row doesn't mean "not supported"; check the model page. The Gemini Helium page lists `us` for ML processing data residency and says "`eu` and data residency at rest aren't supported".
- Blank cells mean no checkmark in the source. Supported endpoints for each model are on the Deployments and endpoints page; supported capabilities per model are on the Supported capabilities page.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models (multi-region endpoints section). Claude request formats belong to the `anthropic-*` skills; the block is shown only for the multi-region endpoint and location.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/data-residency (retrieved 2026-11-21; tables rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Adapted from the official docs: the source exports `ENDPOINT` and `LOCATION` separately; here the host follows from `LOCATION`, so the token goes only to `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth application-default print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.

## Related

- [security-controls.md](./security-controls.md)
- [zero-data-retention.md](./zero-data-retention.md)
- [cmek.md](./cmek.md)

---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models
---

# Use Partner Models (MaaS)

Agent Platform supports a curated list of models developed by Google partners, offered as a managed, serverless API (model as a service, MaaS). Requests still go to Agent Platform endpoints; no infrastructure is provisioned. Only third-party models that perform as a MaaS are documented here; other partner models are described on their Model Garden model cards.

## Signature / Usage

### Global endpoint

Set the region to `global`. The curl request URL format is:

`https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/PUBLISHER_NAME/models/MODEL_NAME`

The source shows no method here; its Claude example below sends `POST` to `.../models/MODEL_ID:rawPredict`.

### Multi-region endpoint request

US: endpoint `aiplatform.us.rep.googleapis.com`, location `us`. EU: endpoint `aiplatform.eu.rep.googleapis.com`, location `eu`.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero). Added `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). A `case` check allows only the two documented `LOCATION` and `ENDPOINT` pairs.

```bash
export PROJECT_ID="YOUR_PROJECT_ID"
# Example using claude-opus-4-7

# Option 1: US Region
export LOCATION="us"
export ENDPOINT="aiplatform.us.rep.googleapis.com"

# Option 2: EU Region
# export LOCATION="eu"
# export ENDPOINT="aiplatform.eu.rep.googleapis.com"

export MODEL_ID="claude-opus-4-7"

( set +x; set +a; unset TOKEN
case "${LOCATION}:${ENDPOINT}" in
  us:aiplatform.us.rep.googleapis.com|eu:aiplatform.eu.rep.googleapis.com) ;;
  *) echo "unsupported LOCATION or ENDPOINT" >&2; exit 1 ;;
esac
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth application-default print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  "https://${ENDPOINT}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/anthropic/models/${MODEL_ID}:rawPredict" \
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

### Grant access (gcloud)

Adapted (not in the official docs): added `--condition=None` (Notes).

```bash
gcloud projects add-iam-policy-binding  PROJECT_ID \
--member=PRINCIPAL --role=roles/consumerprocurement.entitlementManager --condition=None
```

Adapted (not in the official docs): added `--condition=None` (Notes).

```bash
gcloud projects add-iam-policy-binding  PROJECT_ID \
--member=PRINCIPAL --role=roles/aiplatform.user --condition=None
```

## Options / Props

### Partner models offered as managed APIs (Model Garden MaaS)

| Model name | Modality |
|---|---|
| GPT 6.3 Astra | Language, Vision |
| GPT 6.2 Astra | Language, Vision |
| GPT 6.2 Sol | Language, Vision |
| GPT 6.0 Astra (Preview) | Language, Vision |
| GPT 6.1 Sol (Preview) | Language, Vision |
| GPT 6.1 Terra | Language, Vision |
| GPT 6.0 Luna | Language, Vision |
| Muse Wonder 1.0 from Meta (Preview) | Language, Vision |
| Muse Spark 1.3 from Meta (Preview) | Language, Vision |
| Muse Ember 1.1 from Meta (Preview) | Language, Vision |
| Muse Ember 1.0 from Meta (Preview) | Language, Vision |
| Grok 4.7 | Language |
| Grok 4.6 | Language |
| Grok 4.3 (Preview) | Language |
| Grok 4.20 (Reasoning) (Preview) | Language |
| Grok 4.20 (Non-reasoning) (Preview) | Language |
| Anthropic's Claude Haiku 5.5 on Google Cloud | Language, Vision |
| Anthropic's Claude Sonnet 5.6 on Google Cloud | Language, Vision |
| Anthropic's Claude Sonnet 5.5 on Google Cloud | Language, Vision |
| Anthropic's Claude Sonnet 5 on Google Cloud | Language, Vision |
| Anthropic's Claude Opus 5.6 on Google Cloud | Language, Vision |
| Anthropic's Claude Opus 5.5 on Google Cloud | Language, Vision |
| Anthropic's Claude Opus 5 on Google Cloud | Language, Vision |
| Anthropic's Claude Fable 5.2 on Google Cloud | Language, Vision |
| Anthropic's Claude Fable 5.1 on Google Cloud | Language, Vision |
| Anthropic's Claude Fable 5 on Google Cloud | Language, Vision |
| Anthropic's Claude Opus 4.8 on Google Cloud | Language, Vision |
| Anthropic's Claude Opus 4.7 on Google Cloud | Language, Vision |
| Anthropic's Claude Sonnet 4.6 on Google Cloud | Language, Vision |
| Anthropic's Claude Opus 4.6 on Google Cloud | Language, Vision |
| Anthropic's Claude Opus 4.5 on Google Cloud (deprecated) | Language, Vision |
| Anthropic's Claude Haiku 4.5 on Google Cloud | Language, Vision |
| Anthropic's Claude 3.5 Sonnet v2 on Google Cloud | Language, Vision |
| Anthropic's Claude 3.5 Sonnet on Google Cloud | Language |
| Jamba 1.5 Large (Preview) | Language |
| Jamba 1.5 Mini (Preview) | Language |
| Mistral Medium 3 | Language |
| Mistral OCR (25.05) | Language, Vision |
| Mistral Small 3.1 (25.03) | Language |
| Codestral 2 | Language, Code |

## Notes

- Endpoint types: for regional endpoints, "requests are served from your specified region" (use for data residency or when a model lacks global support); that is the endpoint: only data at rest is kept there, so check the model's ML processing location (Compliance note below). The global endpoint may process requests from any region supported by the model, possibly with higher latency, and improves availability. Multi-region endpoints give high-availability access while keeping data residency within a broader geography such as the US or EU. Price differs by endpoint type.
- The Agent Platform SDK defaults to a regional endpoint; set the region to `global` to use the global endpoint (source: `GLOBAL`; call-open-model-apis.md Notes).
- Source table descriptions: Muse Ember 1.1 and 1.0 from Meta have "a 1M-token context window"; Muse Spark 1.3 from Meta "supports built-in tool calling with Model Context Protocol (MCP) support and a 1M-token context window"; Codestral 2 is built for "fill-in-the-middle (FIM) completion".
- The global endpoint is available for the following models (list retrieved 2026-12-24): Anthropic's Claude Sonnet 5.6 on Google Cloud, Anthropic's Claude Sonnet 5.5 on Google Cloud, Anthropic's Claude Fable 5.2 on Google Cloud, Anthropic's Claude Fable 5.1 on Google Cloud, Anthropic's Claude Sonnet 5 on Google Cloud, Anthropic's Claude Opus 5.6 on Google Cloud, Anthropic's Claude Opus 5.5 on Google Cloud, Anthropic's Claude Opus 5 on Google Cloud, Anthropic's Claude Fable 5 on Google Cloud, Anthropic's Claude Opus 4.8 on Google Cloud, Anthropic's Claude Opus 4.7 on Google Cloud, Anthropic's Claude Opus 4.6 on Google Cloud, Anthropic's Claude Sonnet 4.6 on Google Cloud, Anthropic's Claude Opus 4.5 on Google Cloud, Claude 3.7 Sonnet on Google Cloud, Claude 3.5 Sonnet v2 on Google Cloud, Anthropic's Claude Haiku 5.5 on Google Cloud, Anthropic's Claude Haiku 4.5 on Google Cloud, Grok 4.20, Grok 4.3, Grok 4.6, Grok 4.7, Muse Wonder 1.0 from Meta, Muse Spark 1.3 from Meta, Muse Ember 1.1 from Meta, Muse Ember 1.0 from Meta.
- Multi-region quota examples (dedicated multi-region quotas are enforced; view and request increases in the Google Cloud console). US: `UsOnlinePredictionInputTokensPerMinutePerBaseModel`, `UsOnlinePredictionOutputTokensPerMinutePerBaseModel`, `UsOnlinePredictionRequestsPerMinPerProjectPerBaseModel`, `UsOnlinePredictionWebSearchRequestsPerProjectPerPublisher`. EU: `EuOnlinePredictionInputTokensPerMinutePerBaseModel`, `EuOnlinePredictionOutputTokensPerMinutePerBaseModel`, `EuOnlinePredictionRequestsPerMinPerProjectPerBaseModel`, `EuOnlinePredictionWebSearchRequestsPerProjectPerPublisher`.
- Required access: the Consumer Procurement Entitlement Manager role (`roles/consumerprocurement.entitlementManager`) lets anyone granted it enable partner models in Model Garden; the `aiplatform.endpoints.predict` permission is included in the Agent Platform User role (`roles/aiplatform.user`), which is all a caller of an enabled model needs (grant-access-open-models.md). The organization policy must allow the Cloud Commerce Consumer Procurement API (`cloudcommerceconsumerprocurement.googleapis.com`) if service usage is restricted, and must allow partner models if model usage in Model Garden is restricted.
- Global endpoint: Prompt Caching is supported; Provisioned Throughput isn't supported. Multi-region endpoint: dedicated multi-region quotas are enforced (view and request increases in the console), Prompt Caching is supported, Provisioned Throughput isn't supported.
- Use the `constraints/gcp.restrictEndpointUsage` organization policy constraint to block requests to the global endpoint.
- Meta Muse models use the OpenAI-compatible Responses API at `https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/meta/v1/responses` rather than `publishers/PUBLISHER_NAME/models/MODEL_NAME`; pass the bare model ID `muse-wonder-1.0`, `muse-spark-1.3`, `muse-ember-1.1`, or `muse-ember-1.0` in the `model` field. The API is stateless: stateful response storage (`store: true`) isn't supported, and neither are chat completions. It takes text and image inputs only, and accepts only `auto` for `tool_choice`; `reasoning.effort` is `minimal`, `low`, `medium`, `high`, or `xhigh`, and Muse Ember 1.1 and 1.0 also support `max` (the default for Muse Ember 1.1) (https://docs.cloud.google.com/gemini/platform/models/partner-models/meta, retrieved 2026-12-24).
- Multi-region endpoints support all Claude models with versions 4.7 and later (for example `claude-opus-4-7`, `claude-opus-4-8`, and `claude-fable-5`); use the full Model ID including the version date where applicable. Grok 4.6 (`grok-4.6`) and Grok 4.7 (`grok-4.7`) are available on the US multi-region endpoint and use the OpenAI-compatible chat completions and Responses APIs, so the path uses `endpoints/openapi`, for example `https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/endpoints/openapi/responses`.
- Claude Opus 5.6 (`claude-opus-5-6`) and Claude Sonnet 5.6 (`claude-sonnet-5-6`), both GA since December 21, 2026: 1,000,000 input and 128,000 output tokens; online requests on the `us`, `eu`, and `global` endpoints only (batch predictions use single regions). They support adaptive thinking only: `thinking.type: "enabled"` with a budget returns a `400` `invalid_request_error`. Claude Opus 5.6 also supports fast mode (`"speed": "fast"`, 2x the standard token rates, no Provisioned Throughput). Before you enable Claude Opus 5.6, consent to the Advanced AI Safety Addendum once per project, and enable prompt-response sharing with Anthropic for each model location (https://docs.cloud.google.com/gemini/platform/models/partner-models/claude/opus-5-6 and https://docs.cloud.google.com/gemini/platform/models/partner-models/claude/sonnet-5-6, retrieved 2026-12-24).
- Deprecated Claude models: Claude Opus 4.5 shuts down on January 22, 2027 (existing customers only), and Claude Sonnet 4.5 was shut down on December 8, 2026 (replacement: Claude Sonnet 4.6). Source inconsistency: this page still lists Claude 3.5 Sonnet, Claude 3.5 Sonnet v2 and Claude 3.7 Sonnet, whose shutdown dates (February 19, 2026, and May 11, 2026 for 3.7) have passed on the deprecations page; don't choose them for new work. It also lists Jamba 1.5 Large and Jamba 1.5 Mini, whose shutdown date there is February 27, 2026 (https://docs.cloud.google.com/gemini/platform/models/deprecations/partner-models, retrieved 2026-12-24).
- Provisioned Throughput is offered for some partner models: it reserves capacity for a fixed fee, you choose capacity and regions, and its requests are prioritized over Standard pay-as-you-go requests. It is a commitment; subscribe through sales.
- Anthropic enforces policies that prohibit certain resellers from reselling its products. If your billing account is managed by a prohibited reseller, you can't accept the Terms of Service or enable Claude models; contact your reseller.
- Gen AI evaluation service supports evaluating partner models such as Anthropic and Llama models; the model must be enabled in Model Garden first.
- The source's sample gcloud output shows `roles/roles/consumerprocurement.entitlementManager`; the role in the command, `roles/consumerprocurement.entitlementManager`, is the correct one. `PRINCIPAL` takes the form `user|group|serviceAccount:email` or `domain:domain`.
- Compliance: Agent Platform generative AI certifications continue to apply. Data is stored at rest within the selected region or multi-region, but the regionalization of processing may vary (see "Data residency for partner models"). Prompts and responses are not shared with third parties (except for the Google-managed Anthropic models designated as Advanced AI, which require sharing with Anthropic: Claude Mythos, Claude Fable, Claude Opus 5.6, and other eligible Claude models used with `advancedAiEnabled` for the Cyber Verification Program; see abuse-monitoring.md in safety-responsible-ai).
- Claude on Model Garden: this page covers the Google Cloud side (enablement, IAM, authentication, and the `rawPredict` endpoint example); Claude-specific API behavior is in the `anthropic-*` skills (Claude Code via `anthropic-claude-code-deploy`). The Description and Quickstart columns of the source table are not reproduced.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models (retrieved 2026-11-21; model tables and global endpoint list rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth application-default print-access-token)"` puts the token in curl's process arguments; the examples pass `TOKEN` as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style"; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` needs curl 7.76.0 or later (same manual: "Added in 7.76.0."). `-q` comes first (`-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), so a `.curlrc` `trace` line cannot log the headers. The subshell starts with `set +x` (no token tracing), `set +a` (an inherited `set -a` would export `TOKEN` to `curl`) and `unset` (drops an inherited `export TOKEN`). On gcloud 593.0.0, `log_http=false` still logged the token. That measurement used `print-access-token`, not this `application-default` form.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise; a project grant covers all its resources.
- Adapted from the official docs: added `--condition=None` to both grants (an unconditional binding); without it, gcloud 593.0.0 prompts (or fails non-interactively) when the policy has conditional bindings.
- Adapted from the official docs: the source sends the Bearer token to `${ENDPOINT}` with no check. The example fetches the token only when `LOCATION` and `ENDPOINT` are exactly one of the documented pairs (`us` with `aiplatform.us.rep.googleapis.com`, `eu` with `aiplatform.eu.rep.googleapis.com`).

## Related

- [control-model-access.md](./control-model-access.md)
- [deploy-partner-models.md](./deploy-partner-models.md)
- [explore-models.md](./explore-models.md)
- [use-open-models.md](./use-open-models.md)

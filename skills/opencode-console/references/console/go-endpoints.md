---
source: https://opencode.ai/docs/console/go/#endpoints
---

# OpenCode Go endpoints

Go models are served under `https://opencode.ai/inference/go`.

## Signature / Usage

You can also access Go models through the API at `https://opencode.ai/inference/go`. See each model's [ID, path and AI SDK package](https://opencode.ai/console/go#api). Each model is listed with its native API, but every text model also works through the other APIs, which Console translates. See [Base URLs](https://opencode.ai/docs/console/harnesses/#base-urls) for the full set.

These AI SDK packages are for applications calling Go directly. To use Go in OpenCode, connect with `/connect` and set the [model](https://opencode.ai/docs/models/) using the format `opencode-go/<model-id>`:

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "model": "opencode-go/kimi-k3",
}
```

### Models

Fetch the full list of available models and their metadata from the models endpoint:

```bash
curl https://opencode.ai/inference/go/v1/models
```

See the [model list API](https://opencode.ai/docs/console/api/models/) for every field in the response, including Go's monthly usage limits.

### Decision models

Decision models answer typed questions about a `state` instead of generating text. Send the same System One request as on [Console models](https://opencode.ai/docs/console/models/#jev) to `https://opencode.ai/inference/go/systemone/v1/systemone` with your Go key:

```bash
curl https://opencode.ai/inference/go/systemone/v1/systemone \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "jev-1.14",
    "state": "My payments have failed for three days and I am losing sales.",
    "questions": {
      "is_urgent": {
        "type": "noul",
        "instructions": "Does this request require urgent attention?"
      }
    }
  }'
```

| Model | Model ID | Input | Output | Cached Read | Cached Write |
| --- | --- | --- | --- | --- | --- |
| Jev 1.16 (50% off) | jev-1.16 | ~~$0.042~~ $0.021 | Free | - | - |
| Jev 1.14 | jev-1.14 | $0.042 | Free | - | - |
| Gemini Decision 1 | gemini-decision-1 | $0.10 | Free | - | - |
| GPT 6 Luna Decision (≤ 272K tokens) | gpt-6-luna-decision | $0.10 | Free | $0.01 | $0.125 |
| GPT 6 Luna Decision (> 272K tokens) | gpt-6-luna-decision | $0.20 | Free | $0.02 | $0.25 |

**Jev 1.16:** The 50% discount applies through December 31, 2026.

- Prices are per 1M tokens.
- Requests in OpenAI's Decisions format work at `https://opencode.ai/inference/go/openai/v1/decisions`.
- See [Jev](https://opencode.ai/docs/console/models/#jev) for question types, and [GPT 6 Luna Decision and Gemini Decision 1](https://opencode.ai/docs/console/models/#gpt-6-luna-decision-and-gemini-decision-1) for images, audio, video, and PDFs in `state`.

### Embedding models

Embedding models turn text into vectors. Call them on OpenAI's Embeddings API at `https://opencode.ai/inference/go/openai/v1/embeddings` with your Go key:

```bash
curl https://opencode.ai/inference/go/openai/v1/embeddings \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "text-embedding-3-small",
    "input": ["hello world", "goodbye"]
  }'
```

| Model | Model ID | Input |
| --- | --- | --- |
| text-embedding-3-small | text-embedding-3-small | $0.02 |
| Qwen3 Embedding 8B | qwen3-embedding-8b | $0.01 |
| Gemini Embedding 2 | gemini-embedding-2 | $0.20 |

- Prices are per 1M input tokens.
- The request also takes `dimensions` and `encoding_format`. See [Embedding models](https://opencode.ai/docs/console/models/#embedding-models).

### Usage

Check how much of your [usage limits](./go-usage-limits.md) you've used, for example to show them in your own client:

```bash
curl https://opencode.ai/inference/go/v1/usage \
  -H "Authorization: Bearer <token>"
```

Use the same key you use for Go. On Go and Go Plus, that is the subscriber's [personal API key](https://opencode.ai/docs/console/api/#personal-api-keys) or a [service account key](https://opencode.ai/docs/console/api/#service-accounts). On Go Teams, it is any member's personal API key.

The response has one meter for each limit: `rolling` for the 5-hour limit, `weekly`, and `monthly`.

```json
{
  "usage": {
    "rolling": { "status": "ok", "percent": 30, "resetsAt": "2026-11-21T15:00:00.000Z" },
    "weekly": { "status": "rate-limited", "percent": 100, "resetsAt": "2026-11-23T00:00:00.000Z" },
    "monthly": { "status": "ok", "percent": 50, "resetsAt": "2026-12-01T00:00:00.000Z" }
  }
}
```

| Field | Meaning |
| --- | --- |
| `status` | `ok`, or `rate-limited` once the limit is used up. |
| `percent` | How much of the limit is used, as a whole number from `0` to `100`. |
| `resetsAt` | When the limit resets, in ISO 8601. Before the 5-hour window starts, `rolling` resets five hours from now. |

Requests without a valid key return HTTP `401`. Keys Go doesn't cover return HTTP `403` with a message that explains why, for example when the workspace has no active Go subscription.

```json
{ "type": "error", "error": { "type": "EntitlementError", "message": "OpenCode Go subscription required." } }
```

## Notes

- Source: https://opencode.ai/docs/console/go/#endpoints (anomalyco/opencode tag v2.6.7, commit e78283a, retrieved 2026-12-23)
- OpenCode Go is a Console subscription name, not the Go programming language (go-echo covers the Go web framework).
- Go endpoints live under `/inference/go/...`; pay-as-you-go endpoints are under `/inference/...` (see [Model endpoints](./models-endpoints.md)).
- Since v2.5.1 the docs no longer include the per-model table of Go model IDs, endpoints and AI SDK packages (it was in this section up to v2.3.0). Use `curl https://opencode.ai/inference/go/v1/models` or the live Console Go page (https://opencode.ai/console/go#api); each model's `api` entry carries its `base_url` and AI SDK package. See [Model list API](../api/models.md).

## Related

- [OpenCode Go](./go-overview.md)
- [Go usage limits](./go-usage-limits.md)
- [Model endpoints](./models-endpoints.md)
- [Inference API](../api/inference.md)

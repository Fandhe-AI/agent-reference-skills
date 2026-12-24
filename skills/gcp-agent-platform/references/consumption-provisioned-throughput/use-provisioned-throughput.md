---
source: https://docs.cloud.google.com/gemini/platform/models/consumption-options/provisioned-throughput/use-provisioned-throughput
---

# Use and monitor Provisioned Throughput

How Provisioned Throughput quota is checked and enforced, how to control overages or bypass Provisioned Throughput per request with an HTTP header, how to use it with an API key, how to get order email notifications, and how to monitor usage with Cloud Monitoring metrics, dashboards and alerts.

## Signature / Usage

After an order is Active, the default behavior applies automatically (no code change) as long as you consume it in the provisioned region: a request that exceeds the remaining quota is processed entirely as on-demand, billed at the pay-as-you-go rate, and appears as `spillover` on the dashboards.

### Choose Provisioned Throughput or pay-as-you-go per request (Python)

Set `GOOGLE_CLOUD_LOCATION` to the location where you bought Provisioned Throughput; use `global` only for a global order (not in the official docs).

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

Adapted (not in the official docs): the header is `dedicated`, not the source's `shared`, so requests use the purchased capacity; `shared` switches to pay-as-you-go. `"gemini-3.8-flash"` is written `"MODEL_ID"`: use the model and version of your order (Notes).

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(
    http_options=HttpOptions(
        api_version="v1",
        headers={
            # Options:
            # - "dedicated": Use Provisioned Throughput
            # - "shared": Use pay-as-you-go
            # https://cloud.google.com/vertex-ai/generative-ai/docs/use-provisioned-throughput
            "X-Vertex-AI-LLM-Request-Type": "dedicated"
        },
    )
)
response = client.models.generate_content(
    model="MODEL_ID",
    contents="How does AI work?",
)
print(response.text)
```

### Use only Provisioned Throughput (REST)

Host and path (not in the official docs): the REST URLs on this page use the regional host `LOCATION-aiplatform.googleapis.com` with the same region in the path (`locations/LOCATION`); use the region of your order for both. For `global`, use the host with no prefix (see the locations page quote below); for `us` or `eu` the multi-region host with `locations/us` or `locations/eu` (the Priority PayGo page: "For REST requests, you must also replace the `aiplatform.googleapis.com` hostname with `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`"). The locations page says "When using the global endpoint, use `https://aiplatform.googleapis.com/v1/projects/${GOOGLE_CLOUD_PROJECT}/locations/global/publishers/google/models/${MODEL_ID}:generateContent` instead of a service endpoint prepended with `https://${GOOGLE_CLOUD_LOCATION}-aiplatform.googleapis.com`." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations).

Adapted (not in the official docs): the trailing `# Options: dedicated, shared` comment after the `\` continuation broke the command, and the undefined `$URL` is replaced by the path of the API-key example on this page with the regional host (`https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent`; for `global`, see the line above), so the token goes only to that Google Cloud API host; replace `PROJECT_ID`, `LOCATION` and `MODEL_ID`. Also added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  -H "X-Vertex-AI-LLM-Request-Type: dedicated" \
  "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent" \
  -d '{"contents": [{"role": "user", "parts": [{"text": "Hello."}]}]}' )
```

### Use Provisioned Throughput with an API key (REST)

Include the project ID, model, location and API key in the request.

This request sends no `X-Vertex-AI-LLM-Request-Type` header, so the default behavior applies: "If a request exceeds the remaining Provisioned Throughput quota, the entire request is processed as an on-demand request by default and is billed at the pay-as-you-go rate." To use only Provisioned Throughput, add `-H "X-Vertex-AI-LLM-Request-Type: dedicated"` as in the previous example (not in the official docs).

Adapted (not in the official docs): the host is the regional `LOCATION-aiplatform.googleapis.com` instead of the source's `aiplatform.googleapis.com` (for `global`, see the host and path line above), and the API key is sent in the `x-goog-api-key` header instead of the `key` query parameter, so it is not in the URL or in curl's arguments. It is read with `read -rs` (not echoed; if `read` fails, for example at end of input, the subshell exits before sending anything) into `API_KEY` inside a subshell that starts with `set +x` and `set +a`, and passed with `-H @<(printf ...)`; `-q` comes first so that curl does not read `.curlrc`. Also added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero (Notes).

```bash
( set +x; set +a; unset API_KEY; printf 'API key: ' >&2; IFS= read -rs API_KEY || { echo >&2; exit 1; }; echo >&2; [ -n "$API_KEY" ] &&
curl -q --fail-with-body \
-X POST \
-H @<(printf 'x-goog-api-key: %s\n' "$API_KEY") \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent" \
-d $'{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "Explain how AI works in a few words"
        }
      ]
    }
  ]
}' )
```

## Options / Props

### Overage control

| Mode | Header | Behavior |
|---|---|---|
| Default | none | Requests beyond the remaining quota are processed on-demand at the pay-as-you-go rate (shown as spillover) |
| Only Provisioned Throughput | `X-Vertex-AI-LLM-Request-Type: dedicated` | Requests that exceed the order amount return error `429` (avoids on-demand charges) |
| Only pay-as-you-go (on-demand) | `X-Vertex-AI-LLM-Request-Type: shared` | Requests bypass the order and go to pay-as-you-go; useful for experiments or applications in development |

### Monitoring dimensions (resource `aiplatform.googleapis.com/PublisherModel`, Preview)

| Dimension | Values |
|---|---|
| `type` | `input` `output` |
| `request_type` | `dedicated`: Traffic is processed using Provisioned Throughput. `spillover` : Traffic is processed as pay-as-you-go quota after you exceed your Provisioned Throughput quota. Note that the `spillover` metric isn't supported for Provisioned Throughput for Gemini 2.0 models if explicit caching is enabled, because these models don't support explicit caching. In this case, the traffic appears as `shared`. **Not settled (not in the official docs):** the context cache overview says Gemini 2.0 models support explicit caching, so whether their over-quota traffic appears as `spillover` or `shared` is not settled (Notes). `shared` : If Provisioned Throughput is active, then traffic is processed as pay-as-you-go quota using the shared HTTP header. If Provisioned Throughput isn't active, then traffic is processed as pay-as-you-go, by default. |

### Metrics (path prefix `aiplatform.googleapis.com/publisher/online_serving`)

| Metric | Display name | Description |
|---|---|---|
| `/dedicated_gsu_limit` | Limit (GSU) | Dedicated limit in GSUs. Use this metric to understand your Provisioned Throughput maximum quota in GSUs. |
| `/tokens` | Tokens | Input and output token count distribution. |
| `/token_count` | Token count | Accumulated input and output token count. |
| `/consumed_token_throughput` | Token throughput | Throughput usage, which accounts for the burndown rate in tokens and incorporates quota reconciliation. See Provisioned Throughput quota checking. Use this metric to understand how your Provisioned Throughput quota was used. For Gemini Embeddings models it includes the 256-token minimum charge and burndown rates, while `/token_count` is raw input tokens. |
| `/dedicated_token_limit` | Limit (tokens per second) | Dedicated limit in tokens per second. Use this metric to understand your Provisioned Throughput maximum quota for token-based models. |
| `/characters` | Characters | Input and output character count distribution. |
| `/character_count` | Character count | Accumulated input and output character count. |
| `/consumed_throughput` | Character throughput | Throughput usage, which accounts for the burndown rate in characters and incorporates quota reconciliation Provisioned Throughput quota checking. Use this metric to understand how your Provisioned Throughput quota was used. For token-based models, this metric is equivalent to the throughput consumed in tokens multiplied by 4. |
| `/dedicated_character_limit` | Limit (characters per second) | Dedicated limit in characters per second. Use this metric to understand your Provisioned Throughput maximum quota for character-based models. |
| `/model_invocation_count` | Model invocation count | Number of model invocations (prediction requests). |
| `/model_invocation_latencies` | Model invocation latencies | Model invocation latencies (prediction latencies). |
| `/first_token_latencies` | First token latencies | Duration from request received to first token returned. |

### Email notification events (Essential Contacts API)

| Event | When the contact is notified |
|---|---|
| Order submitted | Within minutes |
| Order activated | Within minutes |
| Order update submitted | Within minutes |
| Order update activated | Within minutes |
| 1 month, 3 month, or 1 year order expiration | 2 weeks prior to expiration date |
| 1 week order expiration. | 3 days prior to expiration date |
| 1 month, 3 month, or 1 year auto-renewal | 2 weeks prior to auto-renewal date |

### Recommended alerts

| Alert |
|---|
| `Provisioned Throughput Usage Reached Limit` |
| `Provisioned Throughput Utilization Exceeded 80%` |
| `Provisioned Throughput Utilization Exceeded 90%` |

## Notes

- Quota checking: maximum quota = GSUs purchased x throughput per GSU, checked on each request within the quota enforcement period. The true response size is unknown on arrival, so output tokens are estimated; if the initial estimate exceeds the available maximum quota the request is processed as pay-as-you-go, otherwise as Provisioned Throughput (that is the default, with no `X-Vertex-AI-LLM-Request-Type` header; for `dedicated`, see the Overage control table). After the response, the difference between estimate and actual usage is added back to the available quota.
- Quota enforcement windows (subject to change to optimize for performance and reliability): small GSU allocations (3 GSUs or less) use a window of 40 to 120 seconds; standard (medium-sized) GSU allocations (more than 3 GSUs, for example fewer than 50 GSUs) use 5 to 30 seconds; high-precision (large-scale) GSU allocations (for example 50 GSUs or more) use 1 to 5 seconds. The GSU thresholds and context windows vary based on the model.
- Source examples for `gemini-2.5-flash` (2,690 tokens per second per GSU): with 1 GSU, total usage over any 120-second window can't exceed 322,800 tokens, so a 70,000-token per second burst still counts as Provisioned Throughput if the 120-second total stays below that; with 25 GSUs (67,250 tokens per second), total usage over any 30-second window can't exceed 2,017,500 tokens; with 250 GSUs (672,500 tokens per second), total usage over any 5-second window can't exceed 3,362,500 tokens, so a request that uses 5,000,000 tokens per second won't be processed as Provisioned Throughput, while one that uses 1,000,000 tokens per second can be if the 5-second average doesn't exceed 672,500 tokens per second.
- The enforcement window is dynamic (model type and provisioned GSUs); per-second bursts above quota can be prioritized, but you must not exceed quota over the window. Windows follow the Agent Platform internal clock, independent of request times.
- Preview (Pre-GA Offerings Terms): Provisioned Throughput traffic monitoring is a public Preview feature. Anthropic models have a Provisioned Throughput filter only for `tokens` and `token_count`. Monitoring isn't available on Veo models.
- Dashboards (Provisioned Throughput page, **Utilization summary** tab) show total GSUs, peak GSU throughput, average GSU utilization and the number of times the limit was reached. They report after quota reconciliation, aggregated at 1-minute or longer alignment periods and on a different clock, so spillover can appear while average utilization looks low; spillover confirms quota was fully used when those requests were made. To troubleshoot unexpected spillover or `429`s: set the time range to 12 hours or less, and chart total token throughput for the model and region without filters to see dedicated, spillover and shared together.
- Detailed metrics compute dashboards from per-request inference logs (second-level resolution; adds throughput, cache hit rate and cached token use charts). Turning them on turns on inference request metadata logging for the whole project: every Gemini and Claude model, on Provisioned Throughput and every pay-as-you-go option the logs support.
- Corrected from the official docs: the source's API-key request passes the key in the URL (`...:generateContent?key=YOUR_API_KEY`), which puts it in curl's arguments and in the request URL. Google Cloud's API key page says "To include an API key with a REST API call, use the `x-goog-api-key` HTTP header" and that the `key` query parameter "includes your API key in the URL, exposing your key to theft through URL scans" (https://docs.cloud.google.com/docs/authentication/api-keys-use); the system parameters page maps the `key` parameter to the HTTP header `X-Goog-Api-Key` (https://docs.cloud.google.com/apis/docs/system-parameters). The example reads the key with `read -rs` and sends that header through a header file (`-H @file`, curl 7.55.0 or later; `--fail-with-body` needs 7.76.0), so it needs Bash or Zsh. API keys must be bound to a service account (see the Google Cloud API key page). Keep keys out of code and logs.
- Email notifications need the Essential Contacts API enabled (`serviceusage.services.enable`, for example through `roles/serviceusage.serviceUsageAdmin`); then Notifications, Essential contacts, Add contact, select Product updates.
- The source also shows the Go, Node.js and Java samples, Console steps and figures. The Python sample is cut after `print(response.text)` (trailing example-response comments omitted).
- Source: https://docs.cloud.google.com/gemini/platform/models/consumption-options/provisioned-throughput/use-provisioned-throughput (retrieved 2026-11-21; metrics and Gemini Embedding rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the original REST sample was `-H "X-Vertex-AI-LLM-Request-Type: dedicated" \ # Options: dedicated, shared` followed by `$URL \`; a comment after a line continuation breaks the shell command, and `$URL` is not defined in the source, so the example uses the `generateContent` path of the source's API-key example on the same page instead; the source's API-key example uses `https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent`; the examples use that path with the regional host, `https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent`, and the prose gives the `global` URL.
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`, and its Python example sends `shared`, which bypasses Provisioned Throughput, with the model fixed to `gemini-3.8-flash`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.
- Source inconsistency, kept as written: the `request_type` dimension says the `spillover` metric isn't supported for Gemini 2.0 models with explicit caching "because these models don't support explicit caching", while the context cache overview says "on Gemini 2.0 models, this discount is 75%" for explicit caching (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview); check the `spillover` / `shared` condition in the monitoring docs before you rely on it.
- Units kept as in the source: the 250-GSU example compares the 3,362,500-token window limit with requests "that uses 5,000,000 tokens per second"; compare a request's total tokens with the window's remaining capacity instead (not in the official docs).
- Gemini Embedding models: send `embedContent` or `batchEmbedContents` requests to the `us` or `eu` multi-region endpoint for `gemini-embedding-2`, or to the `us-central1`, `us-east1`, `us-east4`, `europe-west1` or `europe-west4` regional endpoint for `gemini-embedding-001`. The SLA covers only `embedContent`. The `predict` API and the `global` endpoint don't support Provisioned Throughput for embedding models, "typically resulting in an HTTP 400 or 429 error"; Single Zone Provisioned Throughput and offline batch prediction jobs aren't supported either (2026-12-11 release note). Without the `X-Vertex-AI-LLM-Request-Type` header, `predict` calls for `gemini-embedding-001` silently go to pay-as-you-go even with an active order. Older SDK versions use `predict` for `gemini-embedding-001`, so use the latest version (source, retrieved 2026-12-24).

## Related

- [provisioned-throughput.md](./provisioned-throughput.md)
- [purchase-provisioned-throughput.md](./purchase-provisioned-throughput.md)
- [error-code-429.md](./error-code-429.md)
- [priority-paygo.md](./priority-paygo.md)

---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-observability
---

# Model Observability Dashboard

Prebuilt Agent Platform dashboard (Google Cloud Observability) for the behavior, health and performance of fully-managed models (Model as a Service, MaaS: Gemini models and partner models with managed endpoints), plus how to monitor endpoint traffic in Metrics Explorer.

## Signature / Usage

The page has no code; it is a Console / Metrics Explorer procedure. In Metrics Explorer, search `Gemini Enterprise Agent Platform Endpoint`, pick the **Agent Platform Endpoint \> Prediction** category and select a metric. To filter for a model such as `gemini-2.0-flash-001`, use `endpoint_id = gemini-2p0-flash-001` (the `.` in the model version is replaced with a `p`).

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring (an API call to a model endpoint, the traffic this dashboard measures):

Adapted (not in the official docs): the fixed request body from the abuse-monitoring page, without its `labels`, goes to `curl` on stdin (`-d @-`), so no request file is written or read (Notes). Added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @- \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent" << 'EOF'
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "Summarize the key responsibilities of an API gateway."
        }
      ]
    }
  ]
}
EOF
)
```

## Options / Props

### Endpoint metrics selectable in Metrics Explorer

| Metric | Category |
|---|---|
| `prediction/online/error_count` | Agent Platform Endpoint > Prediction |
| `prediction/online/prediction_count` | Agent Platform Endpoint > Prediction |
| `prediction/online/prediction_latencies` | Agent Platform Endpoint > Prediction |
| `prediction/online/response_count` | Agent Platform Endpoint > Prediction |

### Charts with a 1-second resolution option

| Chart |
|---|
| Model requests per second (QPS) |
| Token count by model |
| Model invocations by response code |
| Model invocations error rate (%) |
| The charts in the Tokens section |

## Notes

- Metrics from self-hosted models aren't included. The dashboard shows a subset of Cloud Monitoring metrics (for example requests per second (QPS), token throughput, first token latencies, API error rates); metric descriptions are in the "`aiplatform`" section of the Google Cloud metrics page.
- Limitation: metrics are captured only for API calls to a model's endpoint; Google Cloud console usage such as Agent Studio is not added. The observability section appears only if you or another user has made API calls to a MaaS model in the project.
- 1-second resolution requires inference request metadata logging on the project and a `_Default` log bucket upgraded to Observability Analytics. Logging covers Gemini and Claude models, on Provisioned Throughput and every pay-as-you-go option that the logs support; Cloud Logging charges apply. Each chart drop-down defaults to "1-minute resolution from metrics" and adds "1-second resolution from logs"; set the time range to 200 seconds or less to see one point per second (longer ranges show the per-second average of each bucket). Until logging is on, the legend shows "No inference request logs in this window. Turn on logging to see 1-second data."
- Aggregation example: **Sum** of `response_code`. Optional alerts: see Manage alerting policies in Cloud Monitoring. Logs and metrics are the domain of `gcp-observability`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-observability (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: this page has no request body. The body is the abuse-monitoring page's example without `labels`, so the traffic is not tagged with that page's sample `safety_identifier`. The here-document goes to `curl` directly (`man curl` 8.7.1, `-d`: "the rest should be a file name to read the data from, or - if you want curl to read the data from stdin"), so no file is created and an existing file is neither sent nor changed.
- Adapted from the official docs: this page has no command; the `curl` command on the abuse-monitoring page, where the snippet comes from, has no `--fail-with-body`.
- Corrected from the official docs: the abuse-monitoring page's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.

## Related

- [abuse-monitoring.md](./abuse-monitoring.md)

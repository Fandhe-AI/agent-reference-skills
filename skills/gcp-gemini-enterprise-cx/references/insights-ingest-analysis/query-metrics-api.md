---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/query-metrics-api
---

# Query metrics with the API

Query metrics about the conversation data in CX Insights, for example total conversation count, average silence percentage and average conversation duration. This feature is in Preview and must be enabled for your project by your Google representative.

## Signature / Usage

### Request

Pick one of the JSON examples below, replace its time-range placeholders (`MIN_TIMESTAMP`, `MAX_TIMESTAMP`), and save it as `query-metrics-request.json`.

Adapted (not in the official docs): the command reads `query-metrics-request.json` instead of the source's `request.json`. The source sends `-X GET` with a request body (`-d @request.json`); the `contactcenterinsights.v1` Discovery document defines `projects.locations.queryMetrics` as `POST`, so the command uses `-X POST`. Also, the access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0, a 2xx status and a non-empty operation `name` in the response (needs `jq`, checked first); otherwise it prints the status and exits non-zero. Curl exit 5, 6, 7 or 26 reports not sent; any other curl failure or 5xx (not 3xx/4xx), possibly accepted. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; command -v jq >/dev/null || { echo "jq is required; nothing sent" >&2; exit 1; }
unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @query-metrics-request.json \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1:queryMetrics") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0].name | strings | length > 0)' >/dev/null 2>&1 ;; *) false ;; esac || { echo "no operation returned (HTTP $S)" >&2; case "$rc:$S" in [567]:*|26:*) echo "request not sent (curl exit $rc)" >&2 ;; *:[34]??) ;; *) echo "may have been accepted; check before retrying (a retry can duplicate work)" >&2 ;; esac; exit 1; } )
```

### All metrics

```json
{
  "filter": "create_time>='MIN_TIMESTAMP' create_time<'MAX_TIMESTAMP'"
}
```

### All metrics grouped by topics

```json
{
  "filter": "create_time>='MIN_TIMESTAMP' create_time<'MAX_TIMESTAMP'",
  "dimensions": [{ "dimensionKey": "ISSUE" }]
}
```

### All metrics over a daily time series

```json
{
  "filter": "create_time>='MIN_TIMESTAMP' create_time<'MAX_TIMESTAMP'",
  "timeGranularity": "DAILY"
}
```

### All metrics grouped by topics over a daily time series

```json
{
  "filter": "create_time>='MIN_TIMESTAMP' create_time<'MAX_TIMESTAMP'",
  "dimensions": [{ "dimensionKey": "ISSUE" }],
  "timeGranularity": "DAILY"
}
```

### Read the result

Replace the `OPERATION_NAME` value in the command with the `name` printed by the request above, then run this again until `done` is `true`.

Adapted (not in the official docs): the source does not show how to read the result. This single `operations.get` (Discovery) uses the request's host and token handling. Nothing is sent unless `OPERATION_NAME` matches a narrowed form of the Discovery path. It prints `done`, any `error`, and `response` only when done without an `error`; a failed request, invalid JSON, an `error` or a done operation without `response` exits non-zero.

```bash
( set +x; set +a; command -v jq >/dev/null || { echo "jq is required; nothing sent" >&2; exit 1; }
HOST=contactcenterinsights.googleapis.com; OPERATION_NAME=projects/PROJECT_ID/locations/us-central1/operations/OPERATION_ID
jq -en --arg n "$OPERATION_NAME" '$n | test("\\Aprojects/[a-z0-9][a-z0-9.:-]*/locations/[a-z0-9-]+/operations/[A-Za-z0-9][A-Za-z0-9._-]*\\z")' >/dev/null || { echo "OPERATION_NAME must be projects/PROJECT/locations/LOCATION/operations/ID; nothing sent" >&2; exit 1; }
unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://${HOST}/v1/${OPERATION_NAME}") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}
case "$rc:$S" in 0:2??) ;; *) printf '%s\n' "$R"; echo "request failed (HTTP $S)" >&2; exit 1 ;; esac
printf '%s' "$R" | jq -es 'length == 1 and (.[0] | type == "object")' >/dev/null 2>&1 || { echo "invalid JSON" >&2; exit 1; }
printf '%s' "$R" | jq '{done: (.done == true)}, (select(.error) | {error}), (select(.done == true and .error == null) | {response})'
printf '%s' "$R" | jq -e '.error == null and (.done == true and .response == null | not)' >/dev/null )
```

## Notes

- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Adapted from the official docs: the result example reads the operation with `projects.locations.operations.get` (Discovery: `GET v1/{+name}`); a missing `done` is treated as not done.
- Adapted from the official docs: `locations.queryMetrics` returns `GoogleLongrunningOperation` (Discovery), so the example reports success only for curl exit 0, a 2xx status and a non-empty `name` (needs `jq`); curl exit 5, 6, 7 or 26 reports not sent, other curl failures or 5xx (not 3xx/4xx) possibly accepted.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Corrected from the official docs: source `YYYY-MM-DDT00:00:00+00` (not RFC 3339).
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/query-metrics-api (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (Discovery document `contactcenterinsights.v1`, revision 20261104)
- Adapted from the official docs: the command reads `query-metrics-request.json` instead of the source's `request.json`.
- Corrected from the official docs: the source shows `GET https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1:queryMetrics` and `curl -X GET ... -d @request.json`; the Discovery document uses `POST` for this method.
- Preview: "This feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support."
- Prerequisite: contact your Google representative to enable this feature in your project.
- A conversation create time filter is always required (see list conversations for the filter). `MIN_TIMESTAMP` and `MAX_TIMESTAMP` are minimum and maximum timestamp filters, for example `YYYY-MM-DDT00:00:00Z`. Each data point of the daily time series represents one day's worth of metrics. Topics refer to topic modeling.
- The response is a long-running operation (`projects/PROJECT_ID/locations/us-central1/operations/OPERATION_ID`, metadata `type.googleapis.com/google.cloud.contactcenterinsights.v1.QueryMetricsMetadata`). The examples use the `us-central1` location of the global instance; see the regionalization page for regional instances.
- The source also shows PowerShell.

## Related

- [topic-modeling.md](./topic-modeling.md)
- [create-analyze-conversation-api.md](./create-analyze-conversation-api.md)

---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/bulk-analyze-api
---

# Bulk analyze conversations with the API

Analyze a random subset of conversations, a filtered subset, or a combination in a single `conversations:bulkAnalyze` request. The request returns a long-running operation that you can poll or cancel.

## Signature / Usage

### Analyze a percentage of conversations

`ANALYSIS_PERCENTAGE` is the percentage of the conversations to randomly analyze, and `FILTER` filters the conversations (the filters are listed on the Conversation filtering page). The body is a template with an unquoted placeholder. Not in the official docs: the percentage applies to the conversations that match the filter (`contactcenterinsights.v1` Discovery document: `analysisPercentage` is the "Percentage of selected conversation to analyze, between [0, 100]", and `filter` is the "Filter used to select the subset of conversations to analyze"); the official docs do not say whether an empty filter is accepted.

Adapted (not in the official docs): `"filter": "FILTER"` is added, because the Discovery document marks `filter` as required; the source's first body has only `analysisPercentage`. The source's separate filter body (with the malformed `'FILTER''` replaced by `"FILTER"`) is the same as this one, so it is not repeated. The block remains a template, so it is tagged `text`.

```text
{
  "analysisPercentage": ANALYSIS_PERCENTAGE,
  "filter": "FILTER"
}
```

Save the body in `bulk-analyze-request.json` and run:

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0, a 2xx status and a non-empty operation `name` in the response (needs `jq`, checked first); otherwise it prints the status and exits non-zero. Curl exit 5, 6, 7 or 26 reports not sent; any other curl failure or 5xx (not 3xx/4xx), possibly accepted. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers. The command reads `bulk-analyze-request.json` instead of the source's `request.json`.

```bash
( set +x; set +a; command -v jq >/dev/null || { echo "jq is required; nothing sent" >&2; exit 1; }
unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @bulk-analyze-request.json \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/conversations:bulkAnalyze") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0].name | strings | length > 0)' >/dev/null 2>&1 ;; *) false ;; esac || { echo "no operation returned (HTTP $S)" >&2; case "$rc:$S" in [567]:*|26:*) echo "request not sent (curl exit $rc)" >&2 ;; *:[34]??) ;; *) echo "may have been accepted; check before retrying (a retry can duplicate work)" >&2 ;; esac; exit 1; } )
```

### Configure the analysis

Adapted (not in the official docs): added the missing commas after `ANALYSIS_PERCENTAGE` and after `"run_issue_model_annotator": {true/false}`, and added the required `"filter": "FILTER"` (as above); `PHRASE_MATCHER(s)` and `ISSUE_MODEL(s)` are JSON string arrays (as on the create-analysis page); the block remains a template (replace `{true/false}` and the placeholders), so it is tagged `text`.

```text
{
  "analysisPercentage": ANALYSIS_PERCENTAGE,
  "filter": "FILTER",
  "annotatorSelector": {
    "run_interruption_annotator": {true/false},
    "run_silence_annotator": {true/false},
    "run_phrase_matcher_annotator": {true/false},
    "phrase_matchers": ["projects/PROJECT_ID/locations/us-central1/phraseMatchers/PHRASE_MATCHER_ID"],
    "run_sentiment_annotator": {true/false},
    "run_entity_annotator": {true/false},
    "run_intent_annotator": {true/false},
    "run_issue_model_annotator": {true/false},
    "issue_models": ["projects/PROJECT_ID/locations/us-central1/issueModels/ISSUE_MODEL_ID"]
  }
}
```

### Cancel the operation

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0 and a 2xx status (a 3xx exits 0 in curl); otherwise it prints the status and exits non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/operations/OPERATION_ID:cancel") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) ;; *) echo "request failed (HTTP $S)" >&2; exit 1 ;; esac )
```

A 2xx only means the cancel request was accepted (Discovery, `operations.cancel`: "The server makes a best effort to cancel the operation, but success is not guaranteed."). Read the same operation with the [Read the result](./query-metrics-api.md#read-the-result) fence until `done` is `true`. Then `error.code` 1 (`CANCELLED`) means it was cancelled, and a `response` means it completed before the cancel took effect.

## Notes

- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Adapted from the official docs: `conversations.bulkAnalyze` returns `GoogleLongrunningOperation` (Discovery), so its example reports success only for curl exit 0, a 2xx status and a non-empty `name` (needs `jq`); curl exit 5, 6, 7 or 26 reports not sent, other curl failures or 5xx (not 3xx/4xx) possibly accepted. `operations.cancel` returns `Empty`, so its example needs curl exit 0 and a 2xx status. The body file is `bulk-analyze-request.json`, not the source's `request.json`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/bulk-analyze-api (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (Discovery document `contactcenterinsights.v1`, revision 20261104)
- Adapted from the official docs: the source's percentage body and configure-analysis body have no `filter`, its filter body reads `"filter": 'FILTER''`, and the configure-analysis body omits the commas after `ANALYSIS_PERCENTAGE` and after `"run_issue_model_annotator": {true/false}`; both bodies on the page include `"filter": "FILTER"`, and the separate filter body is merged into the first one. The source's unquoted `PHRASE_MATCHER(s)` and `ISSUE_MODEL(s)` are shown as one-element string arrays (`AnnotatorSelector.phraseMatchers` / `issueModels` are arrays of strings).
- Limits: a maximum of 10k conversations can be analyzed per API request, and only one concurrent bulk analysis operation is allowed.
- Prerequisites: the Cloud Storage, Speech-to-Text and Insights APIs are enabled and your conversation data is uploaded into CX Insights.
- Permission for analyzing: `contactcenterinsights.analyses.create`. The source lists `contactcenteraiplatform.operations.cancel` (a CCAI Platform permission) as the permission for cancelling the operation; the IAM roles and permissions reference also has `contactcenterinsights.operations.cancel` (in `roles/contactcenterinsights.admin` and `roles/ces.admin`, among others); which one this request checks is not confirmed in the official docs (https://docs.cloud.google.com/iam/docs/roles-permissions/contactcenterinsights, retrieved 2026-11-21).
- Filters are listed on the Conversation filtering page; `PHRASE_MATCHER(s)` and `ISSUE_MODEL(s)` behave as on the create-analysis page (empty phrase matchers run all active ones; empty issue models run all deployed ones, currently limited to 1 deployed model).
- Per the `contactcenterinsights.v1` Discovery document, `analysisPercentage` (between 0 and 100) and `filter` are required in the request body.
- Source inconsistency: the source titles its filter section "(Optional) Analyze conversations using a filter", while the Discovery document marks `filter` as "Required"; the page includes `filter` in both bodies.
- The examples use the `us-central1` location of the global instance; see the regionalization page for regional instances. Poll the returned operation until it completes.
- The cancel example posts to `operations/OPERATION_ID:cancel` with the operation ID returned when the operation was created; try bulk analysis and cancel in a disposable project first.
- `operations.cancel` (Discovery, revision 20261109): "Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`." `Operation.done`: "If `true`, the operation is completed, and either `error` or `response` is available." `Operation.error`: "The error result of the operation in case of failure or cancellation."
- The source also shows PowerShell and the JSON response of each request.

## Related

- [create-analyze-conversation-api.md](./create-analyze-conversation-api.md)
- [analysis-rule.md](./analysis-rule.md)
- [ingest-conversations-api.md](./ingest-conversations-api.md)

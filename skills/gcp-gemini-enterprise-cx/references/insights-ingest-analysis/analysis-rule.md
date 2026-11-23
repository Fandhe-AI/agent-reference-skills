---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/analysis-rule
---

# Analysis rules

Analysis rules provide flexible automatic analysis of contact center conversations: use filters to choose which conversations to analyze, set the percentage of the dataset to analyze, and designate the analysis types per portion of the dataset. CX Insights applies the rules automatically to conversations uploaded with the console, the `UploadConversation` API and the Dialogflow runtime ingestion `AnalyzeContent` API, and an explicit `CreateAnalysis` request starts an analysis on demand (see On-demand analysis in Notes); the source lists the `IngestConversations` API (bulk upload) and Dialogflow `DetectIntent` as not supported for automatic analysis, but the ingest page says "With analysis rules only" for `IngestConversations`, so check for an analysis before running `BulkAnalyzeConversations` (see Automatic analysis in Notes). Analysis rules replace the analysis configuration settings.

## Signature / Usage

### Create a rule with `CreateAnalysisRule`

Not in the official docs: the REST examples on this page use the `contactcenterinsights.googleapis.com` host, which serves the resource location `us-central1` (regionalization page: "For historical reasons, Customer Experience Insights uses the resource location ID `us-central1` for the global endpoint, instead of `global` which is used by newer APIs."). For another region, change both the host to `LOCATION_ID-contactcenterinsights.googleapis.com` and the `LOCATION_ID` in the path ("You need to change both the host of the URL and the resource location to use the regional instance."); see regionalization.md in insights-quality-export-access.

Adapted (not in the official docs): the source passes an unquoted-key body inside double quotes with unescaped inner quotes; the body is now valid JSON in single quotes. Also, the access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0 and a 2xx status (a 3xx exits 0 in curl); otherwise it prints the status and exits non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json; charset=utf-8" \
  -d '{"display_name": "runtime", "conversation_filter": "data_source.gcs_source: \"*\"", "annotator_selector": {"run_silence_annotator": true, "run_sentiment_annotator": true}, "analysis_percentage": 0.4, "active": true}' \
  "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/analysisRules") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) ;; *) echo "request failed (HTTP $S)" >&2; exit 1 ;; esac )
```

### JSON representation of a rule

```text
{
"display_name": string ,
"conversation_filter": string,
"annotator_selector": object (AnnotatorSelector),
"analysis_percentage": number,
"active": boolean
}
```

### Get, list, edit and delete rules

Find a rule with `GetAnalysisRule`:

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. The body prints only on curl exit 0 and a 2xx (curl exits 0 on a 3xx). `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X GET \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
"https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/analysisRules/ANALYSIS_RULE_ID") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}
case "$rc:$S" in 0:2??) printf '%s\n' "$R" ;; *) printf '%s\nrequest failed (HTTP %s)\n' "$R" "$S" >&2; exit 1 ;; esac )
```

List rules with `ListAnalysisRules` (the source: "List all of your rules with `ListAnalysisRules`."). Not in the official docs: this request returns the first page only. If the response has `nextPageToken`, repeat the request with the query parameter `pageToken` set to that value (for example add `-G --data-urlencode "pageToken=NEXT_PAGE_TOKEN"`) until the response has no `nextPageToken` (on any failure, the list is incomplete); the `contactcenterinsights.v1` Discovery document says of `nextPageToken`: "If this field is omitted, there are no subsequent pages."

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. The body prints only on curl exit 0, a 2xx (curl exits 0 on a 3xx) and one JSON object (needs `jq`). `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X GET \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
"https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/analysisRules") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0] | type == "object")' >/dev/null 2>&1 ;; *) false ;; esac || { printf '%s\nno valid page (HTTP %s; needs jq); list incomplete\n' "$R" "$S" >&2; exit 1; }
printf '%s\n' "$R" )
```

Edit a rule with `UpdateAnalysisRule`. Not in the official docs: the official docs do not say whether a message field named in `updateMask` (here `annotatorSelector`) is merged into the stored value or replaces it. The protobuf `field_mask.proto` default says "new value will be merged into the existing sub-message" and "If a repeated field is specified for an update operation, new values will be appended to the existing repeated field in the target resource.", so resending a list can duplicate it. The example below reads the rule with `GetAnalysisRule` and stops with `not updated` if the returned selector holds a non-empty list at any depth (in the Discovery document, `issueModels`, `phraseMatchers` and `qaConfig.scorecardList.qaScorecardRevisions`). Otherwise it sets `runEntityAnnotator` to `true` and sends the selector back. The result is the same under a merge or a replace only when the selector has no list values and writes to this rule are serialized. Change a rule with list values in the CX Insights console (settings > **Analysis rules**); the official docs describe only creating a rule there. Turning an annotator off is not covered (see Notes). Check the rule again with `GetAnalysisRule` afterwards.

Adapted (not in the official docs): run this only while no one else is updating this rule, because `AnalysisRule` has no `etag` and a concurrent change between the `GET` and the `PATCH` is overwritten. The source's fixed body (unquoted keys, which is not valid JSON, and only `run_silence_annotator: true`) becomes a read-modify-write: a `GET` of the rule, a `jq` step that refuses a selector with a non-empty list at any depth and otherwise adds `runEntityAnnotator: true` to the returned `annotatorSelector`, and a `PATCH` of that selector. If the token, the `GET` or the `jq` step fails, or the rule has no `annotatorSelector` object or has a list value in it, no `PATCH` is sent. The `GET` counts as failed unless curl exits 0 with a 2xx status. The `updateMask` query value is written in lowerCamelCase, `annotatorSelector` (see Notes). Also, the access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0 and a 2xx status (a 3xx exits 0 in curl); otherwise it prints the status and exits non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
URL="https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/analysisRules/ANALYSIS_RULE_ID"
RULE=$(curl -q -sS --fail-with-body -w '\n%{http_code}' -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") "$URL") && rc=0 || rc=$?
S=${RULE##*$'\n'}; RULE=${RULE%$'\n'*}
case "$rc:$S" in 0:2??) ;; *) printf '%s\n' "$RULE" >&2; echo "GET failed (HTTP $S); no update sent" >&2; exit 1 ;; esac
BODY=$(printf '%s' "$RULE" | jq -ce '.annotatorSelector | objects | select([.. | arrays | select(length > 0)] | length == 0) | {annotatorSelector: (. + {runEntityAnnotator: true})}') || { echo "no annotatorSelector, or it has list values (use the console); not updated" >&2; exit 1; }
R=$(printf '%s' "$BODY" | curl -q --fail-with-body -sS -w '\n%{http_code}' -X PATCH \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json; charset=utf-8" \
--data-binary @- \
"$URL?updateMask=annotatorSelector") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) ;; *) echo "request failed (HTTP $S)" >&2; exit 1 ;; esac )
```

Remove a rule with `DeleteAnalysisRule`:

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0 and a 2xx status (a 3xx exits 0 in curl); otherwise it prints the status and exits non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X DELETE \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
"https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/analysisRules/ANALYSIS_RULE_ID") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) ;; *) echo "request failed (HTTP $S)" >&2; exit 1 ;; esac )
```

## Notes

- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Adapted from the official docs: each curl example reports success only for curl exit 0 and a 2xx status, because `--fail-with-body` does not fail on a 3xx; the update's `GET` needs the same before any `PATCH`. These methods do not return a long-running operation (Discovery: `analysisRules.create` and `patch` return `AnalysisRule`, `delete` returns `Empty`).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/analysis-rule (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (Discovery document `contactcenterinsights.v1`, revision 20261104; `AnnotatorSelector` list fields)
- Source: https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto (tag v33.1; "Field Masks in Update Operations")
- Adapted from the official docs: the source create command passes `{ display_name: 'runtime' , conversation_filter: 'data_source.gcs_source: "*"', ...}` inside double quotes, and the update command passes `{annotator_selector: {run_silence_annotator: true}}` (unquoted JSON keys); the page quotes the create keys, and the update reads the rule and, only if its `annotatorSelector` has no non-empty list at any depth, sends that selector back with `runEntityAnnotator: true`. A list is refused because `field_mask.proto` (v33.1) says new values of a specified repeated field "will be appended", and the official docs do not say how this method treats a list inside the selector. With no list values and serialized writes, the result is the same under a merge or a replace. The mask stays `annotatorSelector` because neither the official docs nor the Discovery document (which has no `etag` field on `AnalysisRule`) says this method accepts a subfield path such as `annotatorSelector.runEntityAnnotator`.
- Not in the official docs: turning an annotator off with `updateMask=annotatorSelector` is not covered, because the official docs do not say whether a `false` overrides a stored `true` under the merge default.
- The source tags the JSON representation block `sh`; it is not valid JSON (type names in place of values), so it is tagged `text` here.
- CX Insights denies updates to the old analysis configuration settings and disregards that configuration in favor of analysis rules.
- On-demand analysis: `CreateAnalysis` always analyzes the conversation and disregards the percentage in matching rules. `BulkAnalyzeConversations` uses the percentage in the request over the one in the rules.
- Not in the official docs: the source makes two separate statements about `CreateAnalysis`, and this page does not choose between them. (a) An explicit `CreateAnalysis` request starts an analysis regardless of the rule percentage: "`CreateAnalysis` API always analyzes the conversation when requested and disregards the percentage specified in the matching analysis rules." (b) Whether and how a rule's annotator selector applies to a `CreateAnalysis` request is not settled: the source lists the `CreateAnalysis` API among the methods for which "CX Insights supports automatic analysis", and also says "CX Insights uses analysis rules to determine which analyses to perform on the conversation, unless the user explicitly specifies the analysis types to use."
- Automatic analysis: CX Insights matches conversations against all active rules; a conversation matching no rule is not analyzed automatically. Rule matching applies to automatic analysis of conversations uploaded with the console, the `UploadConversation` API and the Dialogflow runtime ingestion `AnalyzeContent` API; the source also lists the `CreateAnalysis` API there, but an explicit `CreateAnalysis` request always starts an analysis, and the source does not say how rules affect its choice of annotators (see the `CreateAnalysis` line above). The source lists the `IngestConversations` API (bulk upload) and Dialogflow runtime ingestion `DetectIntent` (no notion of conversation completion) under "CX Insights does not support automatic analysis for conversations uploaded with the following methods:" and says "To analyze these conversations, you can use the `BulkAnalyzeConversations` API." Source inconsistency: for `IngestConversations` the ingest page's table says "With analysis rules only", so check for an analysis first (filter and limits in the Source inconsistency line on [ingest-conversations-api.md](./ingest-conversations-api.md)).
- Corrected from the official docs: the source's update command passes `?updateMask=annotator_selector`; in a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions." The page sends `updateMask=annotatorSelector`.
- Corrected from the official docs: the source writes the single-upload method as `UploadConversations` (plural); the method is `UploadConversation` (`projects.locations.conversations.upload` in the `contactcenterinsights.v1` Discovery document, and `UploadConversation` on the ingest page), so the page uses the singular.
- Filters (`conversation_filter`): the source says "The value must be an alphanumeric string. If the value is empty, the rule applies to all your conversations." Corrected from the official docs: the value is a conversation filter expression, as in the create example above (`data_source.gcs_source: \"*\"`, with a period, a colon, quotes and a wildcard), not an alphanumeric-only string. The source states two constraints separately: an empty value applies the rule to all conversations, and "the filtering criteria cannot depend on the analysis result. For example, a single conversation with a specific custom highlight cannot be a conversation filter." (follow-up analyses based on a previous rule's results are configured separately, as the source describes).
- `analysis_percentage` must be a number between 0 and 1, where 1 means 100%. It only configures automatic analysis and does not apply to `CreateAnalysis` or `BulkAnalyzeConversations`.
- `annotator_selector` must be an `AnnotatorSelector` object; a valid active rule must contain at least one enabled annotator.
- Rule name: the source says `display_name` is a non-empty string of less than 64 characters (API), and **Rule Name** may contain a maximum of 100 characters (console).
- If a conversation matches multiple rules, CX Insights applies a combination of all requirements in all matching rules; if it matches conflicting rules, it does not analyze that conversation.
- Analysis types: custom and smart highlights, entity extraction, intent extraction, interruptions, sentiment, silence, Quality AI, summarization, topic modeling.
- Follow-up analysis: a console rule type (**Rule type** > **Follow-up analysis**) whose filter uses previous analysis results; its conversation percentage is automatically 100%.
- Try `DeleteAnalysisRule` in a disposable project first.
- The source also shows Console steps for creating a rule and a follow-up analysis.

## Related

- [bulk-analyze-api.md](./bulk-analyze-api.md)
- [create-analyze-conversation-api.md](./create-analyze-conversation-api.md)
- [ingest-conversations-api.md](./ingest-conversations-api.md)
- [summarization.md](./summarization.md)
- [topic-modeling.md](./topic-modeling.md)

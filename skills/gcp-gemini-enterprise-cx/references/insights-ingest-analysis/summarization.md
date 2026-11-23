---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/summarization
---

# Summarization

The summarization annotator returns summaries of your CX Insights conversations. Summarization is an Agent Assist feature that can be used with CX Insights only or together with existing Agent Assist conversation profiles. Unlike other annotators it is disabled by default: enable it with `AnnotatorSelector.run_summarization_annotator` set to `true`. Not in the official docs: the sources do not settle whether summarization runs, and may be billed, when `annotatorSelector` is omitted: the summarization page says "Unlike other analysis annotators, the summarization annotator is disabled by default. Enable it by setting `AnnotatorSelector.run_summarization_annotator` to `true`.", while the `contactcenterinsights.v1` Discovery document says of `annotatorSelector` "If not specified, all annotators will be run." To be sure, set `annotatorSelector` explicitly, with `run_summarization_annotator` set to the value you want.

## Signature / Usage

### Use a generator summarization model

Follow the Agent Assist instructions to create a summarization generator, set `run_summarization_annotator` to `true` and set `summarization_config` to `generator`.

Not in the official docs: the REST examples on this page use the `contactcenterinsights.googleapis.com` host, which serves the resource location `us-central1` (regionalization page: "For historical reasons, Customer Experience Insights uses the resource location ID `us-central1` for the global endpoint, instead of `global` which is used by newer APIs."). For another region, change both the host to `LOCATION_ID-contactcenterinsights.googleapis.com` and the `LOCATION_ID` in the path ("You need to change both the host of the URL and the resource location to use the regional instance."); see regionalization.md in insights-quality-export-access.

Adapted (not in the official docs): the source command ends the URL at `.../conversations/CONVERSATION_ID/` without `analyses`, and its `-d` body has unquoted keys and an unquoted generator value (`generator: '"projects/PROJECT_ID/locations/global/generators/generator_id"}`), which is not valid JSON. The URL now targets `conversations/CONVERSATION_ID/analyses` (the CreateAnalysis endpoint), and the body is valid JSON. Also, the access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0, a 2xx status and a non-empty operation `name` in the response (needs `jq`, checked first); otherwise it prints the status and exits non-zero. Curl exit 5, 6 or 7 reports not sent; any other curl failure or 5xx (not 3xx/4xx), possibly accepted. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; command -v jq >/dev/null || { echo "jq is required; nothing sent" >&2; exit 1; }
unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X POST \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json; charset=utf-8" \
    -d '{"annotator_selector": {"run_summarization_annotator": true, "summarization_config": {"generator": "projects/PROJECT_ID/locations/global/generators/generator_id"}}}' \
    "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID/analyses") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0].name | strings | length > 0)' >/dev/null 2>&1 ;; *) false ;; esac || { echo "no operation returned (HTTP $S)" >&2; case "$rc:$S" in [567]:*) echo "request not sent (curl exit $rc)" >&2 ;; *:[34]??) ;; *) echo "may have been accepted; check before retrying (a retry can duplicate work)" >&2 ;; esac; exit 1; } )
```

### View summarization results

Not in the official docs: read the operation returned by the create call until `done` is `true` with no `error`, using the [Read the result](./query-metrics-api.md#read-the-result) command with that operation's `name` and the host of the create call, and query the conversation only after that. The source says a later analysis overwrites the latest summary but not what a failed analysis does to `latestSummary`, so an older summary may remain. In a copy of that command, append `?fields=done%2Cerror` to the URL (not to `OPERATION_NAME`), which keeps `response` out of the reply, and change the last `jq -e` filter to `.error == null`, because the masked reply has no `response`; the printed `"response": null` is expected.

Poll the operation returned by the analysis, then query the conversation:

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. The body prints only on curl exit 0 and a 2xx (curl exits 0 on a 3xx). `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers. `fields=latestSummary` keeps the transcript and the rest of the conversation out of the output. For past summaries, use `fields=runtimeAnnotations%28createTime%2CconversationSummarizationSuggestion%28text%2CtextSections%29%29`, the URL-encoded `runtimeAnnotations(createTime,conversationSummarizationSuggestion(text,textSections))`; `createTime` orders them, and entries with no suggestion are other annotation types.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X GET \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID?fields=latestSummary") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}
case "$rc:$S" in 0:2??) printf '%s\n' "$R" ;; *) printf '%s\nrequest failed (HTTP %s)\n' "$R" "$S" >&2; exit 1 ;; esac )
```

The summary is stored as a `runtimeAnnotation` with the `conversationSummarizationSuggestion` field populated, and the conversation `latestSummary` field is populated. Subsequent analyses add new runtime annotations, and the latest summary is overwritten. Source response to its GET without `fields` (the `...` elisions and the missing commas after the `text` lines are in the source, so it is not valid JSON; see Notes):

```text
{
  "name": "projects/694347961123/locations/us-east1/conversations/14849016801257151776",
  "createTime": "2023-03-07T23:00:00.243902Z",
  "updateTime": "2023-03-07T23:00:01.167050Z",
  ...
  "runtimeAnnotations": [
    {
      "annotationId": "14849016801257150641",
      "createTime": "2023-03-07T23:00:01.167050Z",
      "conversationSummarizationSuggestion": {
        "text": "A summary of your conversation."
        "textSections": {
          "DEFAULT_SECTION": "A summary of your conversation."
        }
      }
    }
  ],
  "latestSummary": {
    "text": "A summary of your conversation."
    "textSections": {
      "DEFAULT_SECTION": "A summary of your conversation."
    }
  }
}
```

### Summarize conversations by default

The source says to set a default annotator selector in project settings instead of specifying it in every analysis, which then applies to every analysis unless that analysis has its own annotator selector.

Not in the official docs: the source does this with a `Settings.analysisConfig` update (see Notes), but the analysis rules page says "CX Insights denies any updates to the old analysis configuration settings, and that configuration is disregarded in favor of the analysis rules.", so this page gives no settings request. To summarize conversations by default, create an analysis rule in the form shown on [analysis-rule.md](./analysis-rule.md), with `"run_summarization_annotator": true` in its `annotator_selector` (`runSummarizationAnnotator` in the Discovery document) and `"active": true` (Discovery: "If true, apply this rule to conversations. Otherwise, this rule is inactive and saved as a draft."). To keep the current scope, set `runSummarizationAnnotator` to `true` in the `annotatorSelector` that `GetAnalysisRule` returns for the existing rules that match the conversations you want summarized (keep its camelCase keys and add no snake_case duplicates), and keep their `conversation_filter` and `analysis_percentage`; because the official docs do not say whether an update with `updateMask=annotatorSelector` merges or replaces the stored selector, get each rule first and check it again afterwards (see [analysis-rule.md](./analysis-rule.md)). Send the selector back, including any existing `summarization_config`, with only the new field changed, only if it holds no non-empty list at any depth (resending a list can duplicate it, for the `field_mask.proto` reason given on that page) and writes to the rule are serialized, because `AnalysisRule` has no `etag` and a change made between the read and the update is overwritten. Change any other rule in the CX Insights console. A rule with an empty `conversation_filter` and `"analysis_percentage": 1` instead analyzes every conversation that CX Insights analyzes automatically (the analysis rules page: "If the value is empty, the rule applies to all your conversations." and "The value must be a number between 0 and 1, where 1 means 100%."), which can widen automatic analysis, and its billing, to conversations that no rule matched before ("If a conversation does not fit any rules, then CX Insights does not automatically analyze the conversation."). Rules apply to the conversations that CX Insights analyzes automatically; the analysis rules page says that the `CreateAnalysis` API "always analyzes the conversation when requested and disregards the percentage specified in the matching analysis rules", and the official docs do not say whether such a request without its own selector uses a rule's selector. In the `contactcenterinsights.v1` Discovery document, a rule's `analysisPercentage` is between 0 and 1 ("between [0, 1]. For example, 0.1 means 10%."), unlike bulk analysis (0 to 100), and if its `annotatorSelector` is "not specified, NO annotators will be run".

Adapted (not in the official docs): to summarize with a generator, the rule's selector also sets `summarizationConfig.generator`, as in the generator step above; it is written in the camelCase of a `GetAnalysisRule` response, so use one naming style per body:

```json
{
  "annotatorSelector": {
    "runSummarizationAnnotator": true,
    "summarizationConfig": {
      "generator": "projects/PROJECT_ID/locations/global/generators/generator_id"
    }
  }
}
```

### View summaries in BigQuery

The latest summary of each conversation is in the `latestSummary` column of a v19 BigQuery export, with the text in `latestSummary.text`, as the query below uses (this assumes a table exported with `EXPORT_V19`; see Notes for `latest_summary`):

Adapted (not in the official docs): the query keeps only the newest row per `conversationName` (by `conversationExportTime`, "Conversation export time." in bigquery-v19-schema.md), so appended exports do not return old summaries; the table is named as `` `DESTINATION_PROJECT_ID.DATASET.TABLE_V19` `` (the export destination project) instead of the source's `DATASET.TABLE`, so the query does not depend on the active gcloud project, and `--project_id=JOB_PROJECT` is added. `JOB_PROJECT` (in `--project_id=JOB_PROJECT`, the bq global flag "Default project to use for requests.") is the project that runs and is billed for the query job.

```bash
bq --project_id=JOB_PROJECT query --use_legacy_sql=false 'SELECT conversationName, latestSummary.text FROM `DESTINATION_PROJECT_ID.DATASET.TABLE_V19` WHERE TRUE QUALIFY ROW_NUMBER() OVER (PARTITION BY conversationName ORDER BY conversationExportTime DESC) = 1'
```

This example reads the summaries recorded as sentence-level annotations: it queries only `sentences.annotations` (bigquery-v19-schema.md: "The list of annotations from Dialogflow Runtime Integration") and returns the summaries in those annotations from each conversation's newest export row (see Notes).

Adapted (not in the official docs): a subquery keeps the newest row per `conversationName` before `UNNEST`, so a conversation exported again with `WRITE_APPEND` does not repeat its summaries, and the result adds `conversationExportTime`; the heredoc delimiter is quoted (`<<'EOF'`) so the shell does not run the backticked `sentences` and `sen.annotations` as command substitutions, the table is named as `` `DESTINATION_PROJECT_ID.DATASET.TABLE_V19` `` with `--project_id=JOB_PROJECT` (as above), and `UNNEST(`sen.annotations`)` becomes `UNNEST(sen.annotations)` (see Notes), and the source's `JSON_QUERY(JSON_VALUE(ant.annotationRecord), '$.text')` is replaced with a `COALESCE` of two expressions: `JSON_VALUE(ant.annotationRecord, '$.text')` reads `text` when the record's root is a JSON object, and `JSON_VALUE(SAFE.PARSE_JSON(JSON_VALUE(ant.annotationRecord)), '$.text')` reads it when the root is a JSON-encoded string, the form the source's query assumes (see Notes).

```bash
bq --project_id=JOB_PROJECT query --use_legacy_sql=false <<'EOF'
SELECT
  conversationName,
  conversationExportTime,
  sen.sentence,
  COALESCE(
    JSON_VALUE(ant.annotationRecord, '$.text'),
    JSON_VALUE(SAFE.PARSE_JSON(JSON_VALUE(ant.annotationRecord)), '$.text')
  ) AS summary_text
FROM
  (
    SELECT conversationName, conversationExportTime, `sentences`
    FROM `DESTINATION_PROJECT_ID.DATASET.TABLE_V19`
    WHERE TRUE
    QUALIFY ROW_NUMBER() OVER (PARTITION BY conversationName ORDER BY conversationExportTime DESC) = 1
  ),
  UNNEST(`sentences`) AS sen,
  UNNEST(sen.annotations) AS ant
WHERE ant.type = 'CONVERSATION_SUMMARIZATION_SUGGESTION'
EOF
```

## Notes

- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Adapted from the official docs: `conversations.analyses.create` returns `GoogleLongrunningOperation` (Discovery), so the example reports success only for curl exit 0, a 2xx status and a non-empty `name` (needs `jq`); curl exit 5, 6 or 7 reports not sent, other curl failures or 5xx (not 3xx/4xx) possibly accepted. The read example needs exit 0 and a 2xx.
- The source says "Each conversation's latest summary is available in the `latest_summary` field:" before its BigQuery query; the v19 export column is `latestSummary` (bigquery-v19-schema.md), and the source uses `latest_summary` in the conversation list filters below.
- Summary content filters when listing conversations: with a summary `latest_summary:"*"`; no summary `-latest_summary:"*"`; with a summary that has a phrase `latest_summary.text:"match this text"`; with a summary with no phrase `-latest_summary.text:"must not match this text"`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Adapted from the official docs: the source's GET has no `fields`; the check adds it (system parameters page: "used for response filtering"; partial-response guide: "the `fields` parameter value must be URL encoded"). Field names are from Discovery revision 20261109 (retrieved 2026-11-23): `Conversation.latestSummary`, `RuntimeAnnotation.createTime` and `conversationSummarizationSuggestion`, and its `text` and `textSections`. Tested against a local stub, not the live API.
- Source: https://docs.cloud.google.com/apis/docs/system-parameters (retrieved 2026-11-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/compute/docs/api/how-tos/performance (partial response; retrieved 2026-11-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/summarization (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (Discovery document `contactcenterinsights.v1`, revision 20261104)
- Adapted from the official docs: the source summarization command uses `-d '{annotator_selector: {run_summarization_annotator: true, summarization_config: {generator: '"projects/PROJECT_ID/locations/global/generators/generator_id"}}}'` and a URL ending in `CONVERSATION_ID/`; the settings command is `curl -X PATCH ... -d '{analysis_config: {annotator_selector: {run_summarization_annotator: true}}}' "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/settings?updateMask=analysis_config"` (with `contactcenterinsights.settings.update`), which the page replaces with analysis rules (see the analysis rules Adapted line below); the BigQuery sentence query uses an unquoted `<<EOF` heredoc around backticked identifiers. In the summarization command, only quoting and the `analyses` path segment were changed; the settings command is not shown on the page, and the sentence query is adapted as described below.
- Adapted from the official docs: the source's sentence query selects `JSON_QUERY(JSON_VALUE(ant.annotationRecord), '$.text') AS summary_text`. The v19 schema gives `sentences.annotations. annotationRecord` the type `JSON`, and the official docs show no sample value, so the page handles both shapes in one expression. The BigQuery `JSON_VALUE` reference says that without a `json_path` "the JSONPath `$` symbol is applied", that it "Removes the outermost quotes and unescapes the values" and that it "Returns a SQL `NULL` if a non-scalar value is selected.": for an object root the first branch reads `$.text` and the inner `JSON_VALUE` of the second branch is `NULL`; for a JSON-encoded string root the first branch is `NULL` and the second unwraps the string, parses it with `PARSE_JSON` ("Converts a JSON-formatted `STRING` value to a `JSON` value") and reads `$.text`. With the `SAFE.` prefix, `PARSE_JSON` "will return `NULL` instead of an error" for a string that is not JSON. This query was not run.
- Adapted from the official docs: the BigQuery queries name the table in full as `DESTINATION_PROJECT_ID.DATASET.TABLE_V19` instead of the source's `DATASET.TABLE` and add `--project_id=JOB_PROJECT`, and the sentence query quotes its heredoc delimiter (`<<'EOF'`). The latest-summary query adds `QUALIFY ROW_NUMBER() OVER (PARTITION BY conversationName ORDER BY conversationExportTime DESC) = 1` and `WHERE TRUE`, which keeps every row. The BigQuery query syntax page states no need for `WHERE`, `GROUP BY` or `HAVING` with `QUALIFY`, and the lexical page lists `QUALIFY` as reserved; the GoogleSQL parser test `qualify.test` has the error "QUALIFY clause must be used in conjunction with WHERE or GROUP BY or HAVING clause" under `[default no_qualify_reserved]`, that is, when `QUALIFY` is not reserved. These queries were not run against BigQuery, so the page keeps `WHERE TRUE` as a no-op and does not say whether BigQuery needs it. The sentence query applies the same filter in a subquery before `UNNEST` and also returns `conversationExportTime`, so it does not read older export rows; to compare exports, remove the subquery and keep `conversationExportTime`.
- Corrected from the official docs: the source's query writes ``UNNEST(`sen.annotations`) AS ant``; with backticks around the whole `sen.annotations`, GoogleSQL reads it as one quoted identifier instead of the field `annotations` of the alias `sen`, so the page writes `UNNEST(sen.annotations)`. This query was not run.
- Source: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/functions-reference (`SAFE.` prefix; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/json_functions (`JSON_VALUE`, `PARSE_JSON`; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/query-syntax (`QUALIFY` clause; retrieved 2026-11-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/lexical (reserved keywords; retrieved 2026-11-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://github.com/google/googlesql/blob/762ca7a16f2b555c85b6f9250c713a82bd1052d6/googlesql/parser/testdata/qualify.test (commit `762ca7a`)
- The source says "All summaries, including the latest and any past summaries, are available as sentence-level annotations". Not in the official docs: that every summary, such as the one in `latestSummary.text`, is also in those annotations is not verified.
- Billing: CX Insights uses Agent Assist to generate summaries; when you implement summarization, you see an additional line item for Agent Assist API usage (see the Agent Assist pricing page). For a default annotator selector in project settings, the source says "Be aware that each analysis incurs an additional charge." Whether summarization runs when `annotatorSelector` is omitted is not settled (see the top of the page).
- If `AnnotatorSelector` is specified in a request, CX Insights runs only the explicitly enabled annotators; to run annotators other than summarization, enable them in the same request.
- Prerequisites: enable the Dialogflow API and the CX Insights API. See the Agent Assist language support documentation for supported languages per summarization model. Agent Assist also offers LLM-powered summarization with custom sections through the generator model (predefined or custom sections).
- Permissions: `contactcenterinsights.analyses.create` (analysis), `contactcenterinsights.conversations.get` (view results). The source lists `contactcenterinsights.settings.update` for the project default; a new analysis rule needs `contactcenterinsights.analysisRules.create` instead, and changing an existing one (GetAnalysisRule, UpdateAnalysisRule) needs `contactcenterinsights.analysisRules.get` and `contactcenterinsights.analysisRules.update` (IAM roles and permissions reference).
- With Dialogflow runtime integration enabled, summaries created by Agent Assist are also visible in CX Insights as a runtime annotation and in the latest summary field (the source shows a response with `dialogflowSource`, not reproduced here).
- A BigQuery export (see the export page) also includes summary data.
- The `generator` value in the source is `projects/PROJECT_ID/locations/global/generators/generator_id`.
- Adapted from the official docs: the analysis-rule selector example (camelCase, as `GetAnalysisRule` returns it) adds `summarizationConfig.generator` (Discovery `AnnotatorSelector.summarizationConfig.generator`: "The resource name of the existing created generator."), as the generator step does; an update keeps the rule's existing `summarization_config`.
- The `analyses` segment follows the `contactcenterinsights.v1` Discovery document: `projects.locations.conversations.analyses.create` is `POST v1/projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/analyses` with an `Analysis` body, whose `annotatorSelector` holds `runSummarizationAnnotator` and `summarizationConfig.generator`; the source also says a summary is generated by creating an analysis for the conversation.
- The response example is shown as in the source: besides the `...` elision, the `text` lines have no trailing comma, so it is not valid JSON and is tagged `text`.
- Adapted from the official docs: the analysis rules page says CX Insights denies updates to the old analysis configuration settings (`Settings.analysisConfig`) and disregards that configuration in favor of analysis rules, while this page's source still sets the default with `Settings.analysisConfig`; the page points to analysis rules ([analysis-rule.md](./analysis-rule.md)) instead of giving that request.

## Related

- [create-analyze-conversation-api.md](./create-analyze-conversation-api.md)
- [analysis-rule.md](./analysis-rule.md)

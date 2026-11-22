---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/summarization
---

# Summarization

The summarization annotator returns summaries of your CX Insights conversations. Summarization is an Agent Assist feature that can be used with CX Insights only or together with existing Agent Assist conversation profiles. Unlike other annotators it is disabled by default: enable it with `AnnotatorSelector.run_summarization_annotator` set to `true`.

## Signature / Usage

### Use a generator summarization model

Follow the Agent Assist instructions to create a summarization generator, set `run_summarization_annotator` to `true` and set `summarization_config` to `generator`.

Adapted (not in the official docs): the source command ends the URL at `.../conversations/CONVERSATION_ID/` without `analyses`, and its `-d` body has unquoted keys and an unquoted generator value (`generator: '"projects/PROJECT_ID/locations/global/generators/generator_id"}`), which is not valid JSON. The URL now targets `conversations/CONVERSATION_ID/analyses` (the CreateAnalysis endpoint), and the body is valid JSON. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json; charset=utf-8" \
    -d '{"annotator_selector": {"run_summarization_annotator": true, "summarization_config": {"generator": "projects/PROJECT_ID/locations/global/generators/generator_id"}}}' \
    "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID/analyses" )
```

### View summarization results

Poll the operation returned by the analysis, then query the conversation:

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID" )
```

The summary is stored as a `runtimeAnnotation` with the `conversationSummarizationSuggestion` field populated, and the conversation `latestSummary` field is populated. Subsequent analyses add new runtime annotations, and the latest summary is overwritten. Source response (the `...` is in the source):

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

Set a default annotator selector in project settings instead of specifying it in every analysis. It applies to every analysis unless that analysis has its own annotator selector.

Adapted (not in the official docs): the source body `{analysis_config: {annotator_selector: {run_summarization_annotator: true}}}` has unquoted keys, which is not valid JSON. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X PATCH \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json; charset=utf-8" \
  -d '{"analysis_config": {"annotator_selector": {"run_summarization_annotator": true}}}' \
  "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/settings?updateMask=analysis_config" )
```

### View summaries in BigQuery

The latest summary of each conversation is in the `latest_summary` field of a BigQuery export:

```bash
bq query --use_legacy_sql=false 'SELECT conversationName, latestSummary.text FROM DATASET.TABLE'
```

All summaries (latest and past) are available as sentence-level annotations.

Adapted (not in the official docs): the heredoc delimiter is quoted (`<<'EOF'`) so the shell does not run the backticked `sentences` and `sen.annotations` as command substitutions.

```bash
bq query --use_legacy_sql=false <<'EOF'
SELECT
  conversationName,
  sen.sentence,
  JSON_QUERY(JSON_VALUE(ant.annotationRecord), '$.text') AS summary_text
FROM
  DATASET.TABLE,
  UNNEST(`sentences`) AS sen,
  UNNEST(`sen.annotations`) AS ant
WHERE ant.type = 'CONVERSATION_SUMMARIZATION_SUGGESTION'
EOF
```

## Notes

- Summary content filters when listing conversations: with a summary `latest_summary:"*"`; no summary `-latest_summary:"*"`; with a summary that has a phrase `latest_summary.text:"match this text"`; with a summary with no phrase `-latest_summary.text:"must not match this text"`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/summarization (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (Discovery document `contactcenterinsights.v1`, revision 20261104)
- Adapted from the official docs: the source summarization command uses `-d '{annotator_selector: {run_summarization_annotator: true, summarization_config: {generator: '"projects/PROJECT_ID/locations/global/generators/generator_id"}}}'` and a URL ending in `CONVERSATION_ID/`; the settings command uses unquoted keys; the BigQuery sentence query uses an unquoted `<<EOF` heredoc around backticked identifiers. Only quoting and the `analyses` path segment were changed.
- Billing: CX Insights uses Agent Assist to generate summaries, so you see an additional line item for Agent Assist API usage (see the Agent Assist pricing page). Each analysis with the default annotator selector incurs an additional charge.
- If `AnnotatorSelector` is specified in a request, CX Insights runs only the explicitly enabled annotators; to run annotators other than summarization, enable them in the same request.
- Prerequisites: enable the Dialogflow API and the CX Insights API. See the Agent Assist language support documentation for supported languages per summarization model. Agent Assist also offers LLM-powered summarization with custom sections through the generator model (predefined or custom sections).
- Permissions: `contactcenterinsights.analyses.create` (analysis), `contactcenterinsights.conversations.get` (view results), `contactcenterinsights.settings.update` (project default).
- With Dialogflow runtime integration enabled, summaries created by Agent Assist are also visible in CX Insights as a runtime annotation and in the latest summary field (the source shows a response with `dialogflowSource`, not reproduced here).
- A BigQuery export (see the export page) also includes summary data.
- The `generator` value in the source is `projects/PROJECT_ID/locations/global/generators/generator_id`.
- The `analyses` segment follows the `contactcenterinsights.v1` Discovery document: `projects.locations.conversations.analyses.create` is `POST v1/projects/{projectsId}/locations/{locationsId}/conversations/{conversationsId}/analyses` with an `Analysis` body, whose `annotatorSelector` holds `runSummarizationAnnotator` and `summarizationConfig.generator`; the source also says a summary is generated by creating an analysis for the conversation.
- The response example is shown as in the source: besides the `...` elision, the `text` lines have no trailing comma, so it is not valid JSON and is tagged `text`.
- The analysis rules page says CX Insights denies updates to the old analysis configuration settings (`Settings.analysisConfig`) and disregards that configuration in favor of analysis rules; the two pages are not reconciled in the official docs, so the settings request above may be rejected. Analysis rules are the documented replacement ([analysis-rule.md](./analysis-rule.md)).

## Related

- [create-analyze-conversation-api.md](./create-analyze-conversation-api.md)
- [analysis-rule.md](./analysis-rule.md)

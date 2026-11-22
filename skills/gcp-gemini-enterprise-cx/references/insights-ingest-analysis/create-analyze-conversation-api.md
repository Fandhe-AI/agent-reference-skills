---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/create-analyze-conversation-api
---

# Create and analyze a conversation with the API

Once a `Conversation` object exists in CX Insights it must be analyzed to produce useful results. A single conversation can be analyzed many times; each analysis creates a new `Analysis` object. An analysis is a long-running operation: `CreateAnalysis` returns an `Operation` that you poll.

## Signature / Usage

### Create an analysis (REST)

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/conversations/CONVERSATION_ID/analyses" )
```

### Create an analysis (Python)

```python
from google.cloud import contact_center_insights_v1


def create_analysis(conversation_name: str) -> contact_center_insights_v1.Analysis:
    """Creates an analysis.

    Args:
        conversation_name:
            The parent resource of the analysis.
            Format is 'projects/{project_id}/locations/{location_id}/conversations/{conversation_id}'.
            For example, 'projects/my-project/locations/us-central1/conversations/123456789'.

    Returns:
        An analysis.
    """
    # Construct an analysis.
    analysis = contact_center_insights_v1.Analysis()

    # Call the Insights client to create an analysis.
    insights_client = contact_center_insights_v1.ContactCenterInsightsClient()
    analysis_operation = insights_client.create_analysis(
        parent=conversation_name, analysis=analysis
    )
    analysis = analysis_operation.result(timeout=86400)
    print(f"Created {analysis.name}")
    return analysis
```

### Configure an analysis (annotatorSelector body)

Include the annotators to run in `annotatorSelector` and set them to `true`; annotators not included default to `false`. If you specify no annotators, all annotators run. Not in the official docs: (1) If you omit `annotatorSelector`, all annotators run (the `contactcenterinsights.v1` Discovery document: "If not specified, all annotators will be run."). (2) If you send a selector that sets some annotators to `true`, only those run (the source: "Any annotators not included will default to `false`."), so summarization stays off unless you set `run_summarization_annotator` to `true` (as on [summarization.md](./summarization.md)); for a selector with no annotators the source says "If you don't specify any annotators in the `annotatorSelector` object all annotators will be run." (3) Whether the selectors of existing analysis rules apply when you omit `annotatorSelector` is not settled in the official docs (see Notes on [analysis-rule.md](./analysis-rule.md)). Not in the official docs: the sources do not settle whether summarization runs, and may be billed, when `annotatorSelector` is omitted: the summarization page says "Unlike other analysis annotators, the summarization annotator is disabled by default. Enable it by setting `AnnotatorSelector.run_summarization_annotator` to `true`.", while the `contactcenterinsights.v1` Discovery document says of `annotatorSelector` "If not specified, all annotators will be run." To be sure, set `annotatorSelector` explicitly, with `run_summarization_annotator` set to the value you want.

Adapted (not in the official docs): added the missing comma after `"run_issue_model_annotator": {true/false}`; the block remains a template (replace `{true/false}` and the placeholders), so it is tagged `text`.

```text
{
  "annotatorSelector": {
    "run_interruption_annotator": {true/false},
    "run_silence_annotator": {true/false},
    "run_phrase_matcher_annotator": {true/false},
    "phrase_matchers": PHRASE_MATCHER(s),
    "run_sentiment_annotator": {true/false},
    "run_entity_annotator": {true/false},
    "run_intent_annotator": {true/false},
    "run_issue_model_annotator": {true/false},
    "issue_models": ISSUE_MODEL(s)
  }
}
```

Save the body in `request.json` and run:

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/conversations/CONVERSATION_ID/analyses" )
```

## Notes

- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/create-analyze-conversation-api (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Placeholders: `CONVERSATION_ID` is the ID of the conversation you want to analyze. `PHRASE_MATCHER(s)` are the fully qualified phrase matcher resource names for the phrase matcher annotator; if left empty, all active phrase matchers run. `ISSUE_MODEL(s)` are the fully qualified issue model resource names; only works if `run_issue_model_annotator` is true, if left empty all deployed issue models run, currently limited to 1 deployed model.
- Adapted from the official docs: the source template reads `"run_issue_model_annotator": {true/false}` followed directly by `"issue_models": ISSUE_MODEL(s)` without a comma.
- Prerequisites: enable the Cloud Storage and Insights APIs and import your conversation data first.
- Chat conversation: import the chat transcript as a Cloud Storage object (`gs://<bucket>/<object>`) in the CCAI conversation data format. Voice conversation: audio and transcript files must be imported as objects in the bucket; the transcript must be the returned result of a Cloud Speech-to-Text transcription (the `recognize` response, identical for synchronous and asynchronous recognition across API versions). Other transcription formats are unsupported and cause an error during analysis. Only audio with two channels is supported.
- By default the analysis runs all available annotators. Not in the official docs: whether a matching analysis rule's selector applies when `annotatorSelector` is omitted is not settled (see Notes on [analysis-rule.md](./analysis-rule.md)), so set the annotators you need explicitly in the request. If the `languageCode` field is not set, CX Insights infers it. Only English (all dialects) is supported for analyses.
- Required permission for both the default and the configured analysis: `contactcenterinsights.analyses.create`.
- The example uses the `us-central1` location of the global instance; see the regionalization page for regional instances. Poll the returned operation (`projects/PROJECT_ID/locations/us-central1/operations/OPERATION_ID`) until it completes.
- The source also shows PowerShell, Java and Node.js; the Python sample waits for the operation with `result(timeout=86400)`.

## Related

- [ingest-conversations-api.md](./ingest-conversations-api.md)
- [bulk-analyze-api.md](./bulk-analyze-api.md)
- [analysis-rule.md](./analysis-rule.md)
- [summarization.md](./summarization.md)

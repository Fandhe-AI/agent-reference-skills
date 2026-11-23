---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/create-analyze-conversation-api
---

# Create and analyze a conversation with the API

Once a `Conversation` object exists in CX Insights it must be analyzed to produce useful results. A single conversation can be analyzed many times; each analysis creates a new `Analysis` object. An analysis is a long-running operation: `CreateAnalysis` returns an `Operation` that you poll.

## Signature / Usage

### Create an analysis (REST)

Not in the official docs: this example omits `annotatorSelector`, so which annotators run, and what is billed, is not settled (see Configure an analysis below); to limit cost, specify the selector as shown there.

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0, a 2xx status and a non-empty operation `name` in the response (needs `jq`, checked first); otherwise it prints the status and exits non-zero. Curl exit 5, 6 or 7 reports not sent; any other curl failure or 5xx (not 3xx/4xx), possibly accepted. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; command -v jq >/dev/null || { echo "jq is required; nothing sent" >&2; exit 1; }
unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/conversations/CONVERSATION_ID/analyses") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0].name | strings | length > 0)' >/dev/null 2>&1 ;; *) false ;; esac || { echo "no operation returned (HTTP $S)" >&2; case "$rc:$S" in [567]:*) echo "request not sent (curl exit $rc)" >&2 ;; *:[34]??) ;; *) echo "may have been accepted; check before retrying (a retry can duplicate work)" >&2 ;; esac; exit 1; } )
```

### Create an analysis (Python)

Not in the official docs: as with the REST example, `annotatorSelector` is omitted; to limit cost, specify it (see Configure an analysis below).

Not in the official docs: this client uses ADC. With `CLOUDSDK_CONFIG` set as it was for the setup login (before-you-begin.md), run it as `GOOGLE_APPLICATION_CREDENTIALS="${CLOUDSDK_CONFIG:-$HOME/.config/gcloud}/application_default_credentials.json" python3 your_script.py`, so it uses the same file as the setup check; otherwise an existing `GOOGLE_APPLICATION_CREDENTIALS` wins and it can run as another principal. `your_script.py` must import or contain the function below and call it with real arguments.

Adapted (not in the official docs): the docstring of `conversation_name` also says that the example uses the client's default host (the global endpoint, location `us-central1`) and that a regional location needs the host as well, in the `ClientOptions(api_endpoint=...)` form of the regionalization page (regionalization.md in insights-quality-export-access). The operation name (`analysis_operation.operation.name`) is printed before `result()` is called. Not in the official docs: if the wait times out, the analysis may still be running, so check the operation by that name with the operations get method (`GET v1/projects/{projectsId}/locations/{locationsId}/operations/{operationsId}` in the `contactcenterinsights.v1` Discovery document) before running this again, or a duplicate analysis may be requested.

```python
from google.cloud import contact_center_insights_v1


def create_analysis(conversation_name: str) -> contact_center_insights_v1.Analysis:
    """Creates an analysis.

    Args:
        conversation_name:
            The parent resource of the analysis.
            Format is 'projects/{project_id}/locations/{location_id}/conversations/{conversation_id}'.
            For example, 'projects/my-project/locations/us-central1/conversations/123456789'.
            This example uses the default host of ContactCenterInsightsClient(),
            the global endpoint (location us-central1). For a regional location,
            also set the host, for example
            ContactCenterInsightsClient(client_options=ClientOptions(
                api_endpoint="LOCATION-contactcenterinsights.googleapis.com"))
            with ClientOptions from google.api_core.client_options.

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
    print(f"Analysis operation: {analysis_operation.operation.name}")
    analysis = analysis_operation.result(timeout=86400)
    print(f"Created {analysis.name}")
    return analysis
```

### Configure an analysis (annotatorSelector body)

The source says: "Include any annotators that you want to run in the `annotatorSelector` object and set them to `true`. Any annotators not included will default to `false`. If you don't specify any annotators in the `annotatorSelector` object all annotators will be run." For an omitted `annotatorSelector`, the `contactcenterinsights.v1` Discovery document says "If not specified, all annotators will be run." Not in the official docs: whether the selectors of existing analysis rules apply when you omit `annotatorSelector` is not settled (see Notes on [analysis-rule.md](./analysis-rule.md)); with a selector that sets some annotators to `true`, summarization runs only if `run_summarization_annotator` is `true` (as on [summarization.md](./summarization.md)). Not in the official docs: the sources do not settle whether summarization runs, and may be billed, when `annotatorSelector` is omitted: the summarization page says "Unlike other analysis annotators, the summarization annotator is disabled by default. Enable it by setting `AnnotatorSelector.run_summarization_annotator` to `true`.", while the `contactcenterinsights.v1` Discovery document says of `annotatorSelector` "If not specified, all annotators will be run." To be sure, set `annotatorSelector` explicitly, with `run_summarization_annotator` set to the value you want.

Adapted (not in the official docs): added the missing comma after `"run_issue_model_annotator": {true/false}`; added `"run_summarization_annotator": {true/false}` so the value is explicit (to enable it, add `summarization_config` as on summarization.md); `PHRASE_MATCHER(s)` and `ISSUE_MODEL(s)` are shown as JSON string arrays of resource names (Discovery: both are `array` of `string`); the block remains a template (replace `{true/false}` and the placeholders), so it is tagged `text`.

```text
{
  "annotatorSelector": {
    "run_interruption_annotator": {true/false},
    "run_silence_annotator": {true/false},
    "run_phrase_matcher_annotator": {true/false},
    "phrase_matchers": ["projects/PROJECT_ID/locations/us-central1/phraseMatchers/PHRASE_MATCHER_ID"],
    "run_sentiment_annotator": {true/false},
    "run_entity_annotator": {true/false},
    "run_intent_annotator": {true/false},
    "run_summarization_annotator": {true/false},
    "run_issue_model_annotator": {true/false},
    "issue_models": ["projects/PROJECT_ID/locations/us-central1/issueModels/ISSUE_MODEL_ID"]
  }
}
```

Save the body in `create-analysis-request.json` and run:

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0, a 2xx status and a non-empty operation `name` in the response (needs `jq`, checked first); otherwise it prints the status and exits non-zero. Curl exit 5, 6, 7 or 26 reports not sent; any other curl failure or 5xx (not 3xx/4xx), possibly accepted. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers. The command reads `create-analysis-request.json` instead of the source's `request.json`.

```bash
( set +x; set +a; command -v jq >/dev/null || { echo "jq is required; nothing sent" >&2; exit 1; }
unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @create-analysis-request.json \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/conversations/CONVERSATION_ID/analyses") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0].name | strings | length > 0)' >/dev/null 2>&1 ;; *) false ;; esac || { echo "no operation returned (HTTP $S)" >&2; case "$rc:$S" in [567]:*|26:*) echo "request not sent (curl exit $rc)" >&2 ;; *:[34]??) ;; *) echo "may have been accepted; check before retrying (a retry can duplicate work)" >&2 ;; esac; exit 1; } )
```

## Notes

- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Adapted from the official docs: `conversations.analyses.create` returns `GoogleLongrunningOperation` (Discovery), so both examples report success only for curl exit 0, a 2xx status and a non-empty `name` (needs `jq`); curl exit 5, 6 or 7 (or 26 with a body file) reports not sent, other curl failures or 5xx (not 3xx/4xx) possibly accepted. The body file is `create-analysis-request.json`, not the source's `request.json`.
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (Discovery document `contactcenterinsights.v1`, revision 20261104)
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Adapted from the official docs: the Python sample's docstring adds the default-host note for `conversation_name`; `ContactCenterInsightsClient` in `google-cloud-contact-center-insights` 1.29.0 takes `client_options: Optional[Union[client_options_lib.ClientOptions, dict]]`, and the regionalization page sets the regional host with `ClientOptions(api_endpoint="us-east1-contactcenterinsights.googleapis.com")`. It also prints the operation name before waiting: `create_analysis` returns `operation.Operation`, whose `operation` property is "The current long-running operation." (`google-api-core` 2.44.0); the operations get path is in Discovery revision 20261109.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/create-analyze-conversation-api (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://pypi.org/project/google-api-core/2.44.0/ (`operation.py`; retrieved 2026-11-23)
- Source: https://pypi.org/project/google-cloud-contact-center-insights/1.29.0/ (`create_analysis`; retrieved 2026-11-23)
- Placeholders: `CONVERSATION_ID` is the ID of the conversation you want to analyze. `PHRASE_MATCHER(s)` are the fully qualified phrase matcher resource names for the phrase matcher annotator; if left empty, all active phrase matchers run. `ISSUE_MODEL(s)` are the fully qualified issue model resource names; only works if `run_issue_model_annotator` is true, if left empty all deployed issue models run, currently limited to 1 deployed model.
- Adapted from the official docs: the source template reads `"run_issue_model_annotator": {true/false}` followed directly by `"issue_models": ISSUE_MODEL(s)` without a comma, and gives `PHRASE_MATCHER(s)` and `ISSUE_MODEL(s)` unquoted, and it has no `run_summarization_annotator` (the page adds it; Discovery `AnnotatorSelector.runSummarizationAnnotator`); `AnnotatorSelector.phraseMatchers` and `issueModels` are arrays of strings, so the page shows one-element arrays (add more names as needed).
- Prerequisites: enable the Cloud Storage and Insights APIs and import your conversation data first.
- Chat conversation: import the chat transcript as a Cloud Storage object (`gs://<bucket>/<object>`) in the CCAI conversation data format. Voice conversation: audio and transcript files must be imported as objects in the bucket; the create-analysis page says "The transcript files must be the returned result of a Cloud Speech-to-Text API transcription" (the `recognize` response, identical for synchronous and asynchronous recognition across API versions) and "Other transcription formats are unsupported and will result in an error during conversation analysis." Not in the official docs: which import or analysis path this covers is not confirmed (see the Source inconsistency below); if you will analyze voice transcripts, supply Speech-to-Text results. Only audio with two channels is supported.
- Source inconsistency: for voice transcripts, the create-analysis page (Before you begin, Voice conversation) says "The transcript files must be the returned result of a Cloud Speech-to-Text API transcription. ... Other transcription formats are unsupported and will result in an error during conversation analysis.", while the ingest page (https://docs.cloud.google.com/gemini-enterprise-cx/insights/ingest-conversations-api) says "Voice transcripts can be supplied in the conversation data format or as the returned speech recognition result of a Speech-to-Text API transcription." Neither page says which import method (`UploadConversation`, `IngestConversations`) or analysis path the restriction applies to, so this page does not settle it; see [ingest-conversations-api.md](./ingest-conversations-api.md).
- The source says: "By default, the analysis will run all available annotators." Not in the official docs: whether a matching analysis rule's selector applies when `annotatorSelector` is omitted, and whether summarization runs and is billed, is not settled (see Configure an analysis above and Notes on [analysis-rule.md](./analysis-rule.md)), so set the annotators you need explicitly in the request. If the `languageCode` field is not set, CX Insights infers it. Only English (all dialects) is supported for analyses.
- Required permission for both the default and the configured analysis: `contactcenterinsights.analyses.create`.
- The example uses the `us-central1` location of the global instance; see the regionalization page for regional instances. Poll the returned operation (`projects/PROJECT_ID/locations/us-central1/operations/OPERATION_ID`) until it completes.
- The source also shows PowerShell, Java and Node.js; the Python sample waits for the operation with `result(timeout=86400)`.

## Related

- [ingest-conversations-api.md](./ingest-conversations-api.md)
- [bulk-analyze-api.md](./bulk-analyze-api.md)
- [analysis-rule.md](./analysis-rule.md)
- [summarization.md](./summarization.md)

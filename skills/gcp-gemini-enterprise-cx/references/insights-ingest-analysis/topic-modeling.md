---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/topic-modeling
---

# Topic modeling

Create, fine-tune, deploy, undeploy and delete a topic model (the `issueModels` resource) in CX Insights, and use a deployed model to infer topics in conversations. The create call needs the model type `TYPE_V2`.

## Signature / Usage

### Create a topic model (REST)

Call `create` on the `issueModel` resource with a display name, a training data configuration and `modelType` `TYPE_V2`; optionally set `languageCode` to train a model for a specific language. `MODEL_NAME` is a human-readable name for the new issue model.

Adapted (not in the official docs): the source's `customTaxonomy`, `industry` and `issueGranularity` are left out of `inputDataConfig`, because the public `contactcenterinsights.v1` Discovery document does not define them (see Notes); set an industry template and custom topics in the console steps in Notes instead.

```json
{
  "displayName": "MODEL_NAME",
  "inputDataConfig": {
    "filter": "medium=\"CHAT\""
  },
  "modelType": "TYPE_V2",
  "languageCode": "en-US"
}
```

Save the body in `topic-model-request.json` and run:

Adapted (not in the official docs): The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0, a 2xx status and a non-empty operation `name` in the response (needs `jq`, checked first); otherwise it prints the status and exits non-zero. Curl exit 5, 6, 7 or 26 reports not sent; any other curl failure or 5xx (not 3xx/4xx), possibly accepted. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers. The command reads `topic-model-request.json` instead of the source's `request.json`.

```bash
( set +x; set +a; command -v jq >/dev/null || { echo "jq is required; nothing sent" >&2; exit 1; }
unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @topic-model-request.json \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/issueModels") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0].name | strings | length > 0)' >/dev/null 2>&1 ;; *) false ;; esac || { echo "no operation returned (HTTP $S)" >&2; case "$rc:$S" in [567]:*|26:*) echo "request not sent (curl exit $rc)" >&2 ;; *:[34]??) ;; *) echo "may have been accepted; check before retrying (a retry can duplicate work)" >&2 ;; esac; exit 1; } )
```

### Other operations

- Deploy: use the console (**Topic Models** > the model > **Deploy**) so the model can analyze future conversations.
- Undeploy: call `undeploy` on the `issueModel` resource (long-running operation).
- Delete: call `delete` on the `issueModel` resource (long-running operation).
- Infer topics in real time: call `create` on the `analyses` resource; the source says "To run all annotators, call the `create` method without specifying an annotator selector." The result is in `analysisResult`. Not in the official docs: `analyses.create` returns a long-running `Operation` (the `contactcenterinsights.v1` Discovery document: "The long running operation is done when the analysis has completed."), not the analysis itself; wait until the operation is done, and then read `analysisResult` from the `Analysis` that the completed operation returns in its `response` (in Python, `analysis_operation.result()`, as on [create-analyze-conversation-api.md](./create-analyze-conversation-api.md)). Not in the official docs: to be sure that topic inference runs, set `annotatorSelector` with `runIssueModelAnnotator: true` (Discovery: "A model should have already been deployed for this to take effect."); `issueModels` is optional ("If not provided, the most recently deployed topic model will be used."). Whether a matching analysis rule's selector applies when `annotatorSelector` is omitted is not settled (see Notes on [analysis-rule.md](./analysis-rule.md)).

## Notes

- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Adapted from the official docs: `issueModels.create` returns `GoogleLongrunningOperation` (Discovery), so the example reports success only for curl exit 0, a 2xx status and a non-empty `name` (needs `jq`); curl exit 5, 6, 7 or 26 reports not sent, other curl failures or 5xx (not 3xx/4xx) possibly accepted. The body file is `topic-model-request.json`, not the source's `request.json`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/topic-modeling (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (Discovery document `contactcenterinsights.v1`, revision 20261104)
- The `contactcenterinsights.v1` Discovery document defines `IssueModelInputDataConfig` with `filter`, `medium` (deprecated) and `trainingConversationsCount` only; it has no `customTaxonomy`, `industry` or `issueGranularity` field. A search of all the Discovery documents checked found no `customTaxonomy`, `taxonomyEntries` or `issueGranularity` in any of them, and no `industry` property anywhere in the `contactcenterinsights.v1` document (including the `V1alpha1` and `V1main` schemas embedded in it). The request body above leaves those three fields out (see the Adapted line); the Discovery document checked is revision `20261104`.
- Adapted from the official docs: the source's request body also sets, inside `inputDataConfig`, `"customTaxonomy": { "taxonomyEntries": [ { "displayName": "reschedule car service" }, { "displayName": "problem with windshield wipers" } ] }`, `"industry": "auto"` and `"issueGranularity": "STANDARD"`. They are not in the public v1 schema; whether the API accepts them is not stated in the official docs.
- Data recommendations: V2 models can work with small datasets with a minimum of 100 conversations, each with at least 5 back-and-forth turns between an agent and a customer; 1,000 to 10,000 conversations are recommended. Import data as audio files or JSON-formatted text files (see the conversation data format page).
- Console create: **Topic models** > **Create New**, enter **Model display name**, select **Model size**; optional language (French, German, Italian, Spanish and Portuguese are supported for non-English models); choose all or filtered conversations; optional **Industry template**; enter or upload custom topics; **Start Training**.
- Permissions: `contactcenterinsights.issueModels.create` (create; the console also needs `resourcemanager.projects.get`), `contactcenterinsights.analyses.create` (infer), `contactcenterinsights.issueModels.undeploy`, `contactcenterinsights.issueModels.delete`.
- Before you begin: the service account roles must allow write access to the project and read access to the Cloud Storage API. The source names Project > Owner and Project > Editor (`roles/owner`, `roles/editor`) as the roles that provide write access; both are broad primitive roles that grant far more than topic modeling needs, so prefer narrower roles with the permissions above.
- Creating a topic model is a long-running operation: you cannot create one during a conversation with an end user at runtime, and, as a duration example, the source says "A job containing the minimum number of 1,000 conversations can take up to an hour or more to complete." For the minimum needed to train, the source says for V2 models "Use a minimum of 100 conversations, each with at least 5 back-and-forth turns between an agent and a customer." (see Data recommendations above); the two figures conflict in the source, and it does not settle the minimum for other model types. Poll the operation to see if it has completed (the response is `projects/PROJECT_ID/locations/us-central1/operations/OPERATION_ID`). The example uses the `us-central1` location of the global instance.
- Fine-tuning (console): add a topic with **Topic Name** and **Topic Description**, edit a topic name or description, or remove a topic from the final topic list and the inference results. After removing a topic, re-analyze previously labeled conversations to overwrite the previous result. Re-analyze from **Conversation Hub** (single conversation: **Re-analyze**; bulk: filter **Analysis Status = Has been analyzed**, then **Analyze**).
- Undeploying is needed to change a deployed topic model before using it on new conversations. Try undeploy and delete in a disposable project first.
- The source also shows PowerShell.

## Related

- [analysis-rule.md](./analysis-rule.md)
- [create-analyze-conversation-api.md](./create-analyze-conversation-api.md)
- [query-metrics-api.md](./query-metrics-api.md)

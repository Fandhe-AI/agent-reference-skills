---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use
---

# Manage supervised tuning jobs and tuned models

List, get and cancel a supervised fine-tuning job, evaluate the tuned model, copy it to the `global` region and serve it there, delete it, and read the tuning and validation metrics. This is the second half of the source page; creating a job is in [use.md](./use.md).

## Signature / Usage

### List, get and cancel a tuning job

Not in the official docs for this page: `genai.Client()` reads the environment variables set in [use.md](./use.md) (`GOOGLE_GENAI_USE_ENTERPRISE`, `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION`) and uses Application Default Credentials (gcp-auth.md in overview-setup-sdk).

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))

responses = client.tunings.list()
for response in responses:
    print(response.name)
    # Example response:
    # projects/123456789012/locations/us-central1/tuningJobs/123456789012345
```

The get, cancel and delete REST examples on this page use the source's host for Gemini 3 and later, where the job or model is in the `us` or `eu` multi-region (`aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`). A job from the Python example in [use.md](./use.md) (`GOOGLE_CLOUD_LOCATION=us`) is in `us`: set `LOCATION` to `us` (the source's `TUNING_JOB_REGION`, and `REGION` for the model). For a Gemini 2.5 and earlier job in a single region such as `us-central1`, the source's other REST variant uses `https://TUNING_JOB_REGION-aiplatform.googleapis.com` (`https://REGION-aiplatform.googleapis.com` for the model) with the same path; it is not shown here. Not in the official docs: get, list and cancel a job in the location it was created in.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). A `case` check picks the API host and stops unless `LOCATION` is `us` or `eu` (Notes).

```bash
PROJECT_ID=PROJECT_ID
LOCATION=us
( set +x; set +a; unset TOKEN API_HOST
case "${LOCATION}" in
  us) API_HOST="aiplatform.us.rep.googleapis.com" ;;
  eu) API_HOST="aiplatform.eu.rep.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://${API_HOST}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/tuningJobs/TUNING_JOB_ID" )
```

```python
from google import genai
from google.genai.types import HttpOptions


def cancel_tuning_job(tuning_job_name: str) -> None:
    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    # Cancel the tuning job.
    # Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
    client.tunings.cancel(name=tuning_job_name)
```

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). A `case` check picks the API host and stops unless `LOCATION` is `us` or `eu` (Notes).

```bash
PROJECT_ID=PROJECT_ID
LOCATION=us
( set +x; set +a; unset TOKEN API_HOST
case "${LOCATION}" in
  us) API_HOST="aiplatform.us.rep.googleapis.com" ;;
  eu) API_HOST="aiplatform.eu.rep.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://${API_HOST}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/tuningJobs/TUNING_JOB_ID:cancel" )
```

### Evaluate the tuned model

`tuning_job_name` is the resource name of an existing tuning job; the official sample does not assign it and only shows its format in a comment (`projects/.../locations/.../tuningJobs/...`), so set it before running.

Adapted (not in the official docs): after `client.tunings.get`, the example stops unless the job state is `JOB_STATE_SUCCEEDED` and `tuned_model.endpoint` is set, and before `print(response.text)` it stops if the prompt was blocked, the first candidate has no `content` or a `finish_reason` other than `STOP`, or `response.text` is empty (Notes).

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Get the tuning job and the tuned model.
# Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
tuning_job = client.tunings.get(name=tuning_job_name)
if (
    tuning_job.state != "JOB_STATE_SUCCEEDED"
    or not tuning_job.tuned_model
    or not tuning_job.tuned_model.endpoint
):
    raise SystemExit(f"{tuning_job_name}: {tuning_job.state}, no tuned model endpoint")

contents = "Why is the sky blue?"

# Predicts with the tuned endpoint.
response = client.models.generate_content(
    model=tuning_job.tuned_model.endpoint,
    contents=contents,
)
if response.prompt_feedback and response.prompt_feedback.block_reason:
    raise SystemExit(f"prompt blocked: {response.prompt_feedback.block_reason}")
candidate = response.candidates[0] if response.candidates else None
if not candidate or not candidate.content or candidate.finish_reason != "STOP":
    raise SystemExit(f"no complete answer: {candidate.finish_reason if candidate else None}")
if not response.text:
    raise SystemExit("no answer text")
print(response.text)
# Example response:
# The sky is blue because ...
```

### Copy a tuned model and serve it on a global endpoint

Before copying, the source's note: "The global region does not support Customer-Managed Encryption Keys (CMEK) and does not support Data Residency Zones (DRZ). Tuned model artifacts (adapters) for global models are stored in the US region because Cloud Storage does not offer a global bucket location."

Adapted (not in the official docs): `sourceModel` uses `PROJECT_ID`, the project in the URL, instead of `SRC_PROJECT_ID`, and `MODEL_ID@VERSION_ID`, the last segment of the tuning job's `tunedModel.model` (for example `1234567890@1` in [use.md](./use.md)), so the tuned version is copied (Notes). Also added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d '{
        "sourceModel": "projects/PROJECT_ID/locations/SRC_LOCATION/models/MODEL_ID@VERSION_ID"
      }' \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/models:copy" )
```

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json" \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints" \
     -d '{
       "displayName": "tuned_global_endpoint"
     }' )
```

Not in the official docs: copy, endpoint creation and the `deployModel` call below return long-running operations (Discovery `aiplatform.v1`). Poll each operation's `name` with `operations.get` until `done` is true, and stop if `error` is set; wait for the `deployModel` operation before sending requests to the endpoint. Right after each create request in this run, write its operation `name` to `copy-operation-name.txt` or `endpoint-operation-name.txt` (overwrite; never reuse an earlier run's file); the deploy reads their `response.model` and `response.modelVersionId` / `response.name` (for a standard Create, "the response should be the resource"). Use a new endpoint only for this, with no other deploy or traffic change until `deployModel` is done: the empty check and `deployModel` are separate requests, and `trafficSplit` overwrites the split.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). Added `"trafficSplit": {"0": 100}`, so the new endpoint sends its traffic to this model (Notes). It deploys the copy's `response.model` at its `response.modelVersionId` (`@` and decimal digits) and the endpoint operation's `response.name` (not the source `MODEL_ID` / `ENDPOINT_ID`), and stops unless both are `done` without `error`, all names are under `PROJECT_ID` or `PROJECT_NUMBER` in `global` and the endpoint has no `deployedModels`; with `pipefail` a failed GET stops it even if `jq` accepts the body (Notes).

```bash
( set +x; set +a; set -o pipefail; unset TOKEN OP EP_OP MODEL_NAME ENDPOINT_NAME BODY
OP=$(cat copy-operation-name.txt) && EP_OP=$(cat endpoint-operation-name.txt) || { echo "operation name file missing" >&2; exit 1; }
for o in "$OP" "$EP_OP"; do case "$o" in *[!/_.[:alnum:]-]*|*..*) echo "bad operation name" >&2; exit 1 ;; projects/PROJECT_ID/locations/global/operations/?*|projects/PROJECT_NUMBER/locations/global/operations/?*|projects/PROJECT_ID/locations/global/models/*/operations/?*|projects/PROJECT_NUMBER/locations/global/models/*/operations/?*|projects/PROJECT_ID/locations/global/endpoints/*/operations/?*|projects/PROJECT_NUMBER/locations/global/endpoints/*/operations/?*) ;; *) echo "operation of another project or location" >&2; exit 1 ;; esac; done
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no token" >&2; exit 1; }
get() { curl -q --globoff --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://aiplatform.googleapis.com/v1/$1"; }
DONE='select(.done == true and .error == null) | .response'
MODEL_NAME=$(get "$OP" | jq -er "$DONE"' | "\(.model | strings)@\(.modelVersionId | strings)"') || { echo "copy operation not done" >&2; exit 1; }
case "$MODEL_NAME" in *@*@*|*[!/_.@[:alnum:]-]*|*@*[!0123456789]*) echo "bad model name" >&2; exit 1 ;; projects/PROJECT_ID/locations/global/models/?*@?*|projects/PROJECT_NUMBER/locations/global/models/?*@?*) ;; *) echo "model of another project or location" >&2; exit 1 ;; esac
ENDPOINT_NAME=$(get "$EP_OP" | jq -er "$DONE.name | strings") || { echo "endpoint operation not done" >&2; exit 1; }
case "$ENDPOINT_NAME" in *[!/_.[:alnum:]-]*|*..*|*/endpoints/*/*) echo "bad endpoint name" >&2; exit 1 ;; projects/PROJECT_ID/locations/global/endpoints/?*|projects/PROJECT_NUMBER/locations/global/endpoints/?*) ;; *) echo "endpoint of another project or location" >&2; exit 1 ;; esac
get "$ENDPOINT_NAME" | jq -e --arg n "$ENDPOINT_NAME" '.name == $n and ((.deployedModels // []) | length == 0)' >/dev/null || { echo "endpoint not readable or not empty" >&2; exit 1; }
BODY=$(jq -n --arg model "$MODEL_NAME" '{
       "deployedModel": {
         "model": $model,
         "displayName": "tuned_deploy_model",
         "automaticResources": {"minReplicaCount": 1, "maxReplicaCount": 1}
       },
       "trafficSplit": {"0": 100}
     }') || { echo "body not built" >&2; exit 1; }
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json" \
     --data-binary @- \
     "https://aiplatform.googleapis.com/v1/$ENDPOINT_NAME:deployModel" )
```

### Delete a tuned model

This is the source's `models.delete` request, which deletes the whole model with every version. Not in the official docs: run it after the `endpoints.undeployModel` operation is `done` (call it on each `endpoint` in the model's `deployedModels`, with its `deployedModelId`, Discovery `aiplatform.v1`); the fence deletes the model that the tuning job `TUNING_JOB_ID` itself names, and stops unless that model has exactly one version. Pause other updates to the model (uploads, copies or tuning jobs that add versions to it) until the delete operation is done: the version check and the `DELETE` are separate requests (Notes). If the model has more versions, or for the copy in `global`, this page gives no command: see `models.deleteVersion` in the REST reference and https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/versioning.

Adapted (not in the official docs): the source's typed `MODEL_ID` is replaced by the job's `tunedModel.model`; the `DELETE` is sent only if that name is a versioned model of `PROJECT_ID` or `PROJECT_NUMBER` in `LOCATION`, `models.get` of it returns the same model and `versionId` and no `deployedModels`, and `models.listVersions` lists that version only (Notes). Added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). A `case` check picks the API host and stops unless `LOCATION` is `us` or `eu` (Notes).

```bash
PROJECT_ID=PROJECT_ID
PROJECT_NUMBER=PROJECT_NUMBER
LOCATION=us
( set +x; set +a; set -o pipefail; unset TOKEN API_HOST MODEL_NAME MODEL VERSIONS
case "${LOCATION}" in
  us) API_HOST="aiplatform.us.rep.googleapis.com" ;;
  eu) API_HOST="aiplatform.eu.rep.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
get() { curl -q --globoff --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://${API_HOST}/v1/$1"; }
MODEL_NAME=$(get "projects/${PROJECT_ID}/locations/${LOCATION}/tuningJobs/TUNING_JOB_ID" | jq -er '.tunedModel.model | strings') || { echo "tuningJobs.get failed or the job has no tuned model" >&2; exit 1; }
case "$MODEL_NAME" in
  *@*@*|*[!/_.@[:alnum:]-]*|*..*|*@*[!0123456789]*|*/models/*/*) MODEL_NAME= ;;
  "projects/${PROJECT_ID}/locations/${LOCATION}/models/"?*@?*|"projects/${PROJECT_NUMBER}/locations/${LOCATION}/models/"?*@?*) ;;
  *) MODEL_NAME= ;;
esac
[ -n "$MODEL_NAME" ] || { echo "not a versioned model of this project and region" >&2; exit 1; }
MODEL=$(get "$MODEL_NAME") || { echo "models.get failed" >&2; exit 1; }
printf '%s' "$MODEL" | jq -e --arg n "$MODEL_NAME" --arg p "$PROJECT_ID" --arg pn "$PROJECT_NUMBER" '($n | split("@")) as [$m, $v] | .versionId == $v and (.name | strings | split("@") | length <= 2 and (.[1] // $v) == $v and (.[0] | split("/") | .[0] == "projects" and (.[1] == $p or .[1] == $pn) and .[2:] == ($m | split("/"))[2:]))' >/dev/null || { echo "not the expected model version" >&2; exit 1; }
printf '%s' "$MODEL" | jq -e '(.deployedModels // []) | length == 0' >/dev/null || { echo "model version still deployed" >&2; exit 1; }
VERSIONS=$(get "${MODEL_NAME%@*}:listVersions") || { echo "models.listVersions failed" >&2; exit 1; }
printf '%s' "$VERSIONS" | jq -e --arg v "${MODEL_NAME#*@}" '(.nextPageToken // "") == "" and (.models | type == "array") and ([.models[].versionId] == [$v])' >/dev/null || { echo "the model has other versions (for example, BASE_MODEL was a tuned model); nothing deleted" >&2; exit 1; }
curl -q --globoff --fail-with-body -X DELETE \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://${API_HOST}/v1/${MODEL_NAME%@*}" )
```

Not in the official docs: the delete returns an operation; the model is deleted only when that operation is `done` without `error`.

## Notes

- Adapted from the official docs: the evaluation sample reads `tuning_job.tuned_model.endpoint` without checking the job. google-genai 3.6.1 types `TuningJob.tuned_model` as `Optional[TunedModel]`, so the example stops unless the state is `JOB_STATE_SUCCEEDED` and an endpoint is set (the same state check as in [use.md](./use.md)). Not in the official docs: the example checks `prompt_feedback.block_reason`, then that the first candidate has `content` and `finish_reason` `STOP`, before `print(response.text)` (google-genai 3.6.1 types these fields as optional; `FinishReason` is a string enum), and that `response.text` is not empty (it skips parts with `thought` set and is `None` if no other part has text, `types.py`).
- Cancel: "If you configured the Gen AI evaluation service to run automatically during tuning, any evaluations that are in progress still run to completion even if you cancel the tuning job."
- Copy and serve: "To serve a tuned model on a global endpoint, copy an existing tuned model from a source region (such as `us` or `eu`) to the `global` region, create a global endpoint, and deploy the model to the endpoint."
- Corrected from the official docs: `sourceModel` was `projects/SRC_PROJECT_ID/locations/SRC_LOCATION/models/MODEL_ID`; Discovery `aiplatform.v1` `CopyModelRequest.sourceModel` says "That Model must be in the same Project.", so the example uses `PROJECT_ID`. `SRC_LOCATION` is the region of the tuned model (for example `us` or `eu`). The copy-model page shows `"sourceModel": "projects/PROJECT_ID/locations/SOURCE_LOCATION/models/MODEL_ID[@VERSION_ID]"` and copies the default version without it (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/copy-model, retrieved 2026-11-21), so the example copies the versioned `TunedModel.model`.
- Adapted from the official docs: the source's `deployModel` request has no `trafficSplit`. Discovery `aiplatform.v1` `DeployModelRequest.trafficSplit`: "If this field is non-empty, then the Endpoint's traffic_split will be overwritten with it. To refer to the ID of the just being deployed Model, a "0" should be used" ... "If this field is empty, then the Endpoint's traffic_split is not updated."; `Endpoint.trafficSplit`: "If a DeployedModel's ID is not listed in this map, then it receives no traffic."
- Adapted from the official docs: the source deploys the source `MODEL_ID`, but `CopyModelRequest.modelId` is "Optional" (Discovery `aiplatform.v1`), so the example deploys `CopyModelResponse.model`, read with `operations.get` (`GET v1/{+name}`); the endpoint is the one its create operation returned, empty per `endpoints.get`. The deployed `model` is `response.model` + `@` + `response.modelVersionId` ("The version ID of the model that is copied."): `DeployedModel.model` "may contain version id" and "if no version is specified, the default version will be deployed", and `Model.versionId` "is an auto-incrementing decimal number in string representation" (Discovery `aiplatform.v1`). Not in the official docs: `set -o pipefail` makes `get ... | jq` fail when `curl` fails (stub-tested on bash 3.2, bash 5 and zsh). Returned names may use the project number (`projects/PROJECT_NUMBER/...` in an `endpoints.list` response, https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api).
- Adapted from the official docs: the source deletes a typed `MODEL_ID` with `models.delete` ("`projects/{project}/locations/{location}/models/{model}`", Discovery `aiplatform.v1`). The example takes the name from `tunedModel.model` ("`projects/{project}/locations/{location}/models/{model}@{version_id}`"), checks it, reads `models.get` of that versioned name ("In order to retrieve a specific version of the model, also provide the version ID or version alias") and deletes the same name without `@{version_id}`. Discovery does not say whether the `name` that `models.get` returns has the version, or the project ID or number; the check accepts each, and stops on any other project, region, model or version, or if `deployedModels` ("The pointers to DeployedModels created from this Model") is not empty.
- Not in the official docs: `models.delete` would remove every version, and a job whose base model is a tuned model can add a version to that model (`TunedModel.model`, Discovery `aiplatform.v1`: "Otherwise the version id will be incremented by 1 from the last version ID in the parent model."), so the example reads `models.listVersions` (`GET v1/{+name}:listVersions`, "Lists versions of the specified model."; `models`, "List of Model versions in the requested page."; `nextPageToken`, "A token to retrieve the next page of results.") and stops unless it holds exactly the job's version and there is no `nextPageToken`. A version added after that list would still be deleted, so pause other updates to the model first. `models.deleteVersion` deletes one version, but "Deleting the only version in the Model is not allowed."
- Global endpoint serving: use `https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/ENDPOINT_ID:generateContent` instead of the `.rep.googleapis.com` multi-region host. The source's note on CMEK, Data Residency Zones and where adapters are stored is quoted before the copy command (moved there from these Notes).
- Clean up (Discovery `aiplatform.v1`): `endpoints.undeployModel` "Undeploys a Model from an Endpoint, removing a DeployedModel from it, and freeing all resources it's using.", then `endpoints.delete` deletes the endpoint; for `models.delete`, "A model cannot be deleted if any Endpoint resource has a DeployedModel based on the model in its deployed_models field." Not in the official docs: all three return an operation; run `endpoints.delete` and `models.delete` only after the undeploy operation is `done` without `error`. Destructive: `models.delete` removes every version of the model; try it in a disposable project first. For `models.copy` the same document says "The source Model must exist in the same Project."
- Model tuning metrics (collected automatically): `/train_total_loss` (loss for the tuning dataset at a training step), `/train_fraction_of_correct_next_step_preds` (the token accuracy at a training step), `/train_num_predictions` (number of predicted tokens at a training step).
- Model validation metrics (when a validation dataset is configured): `/eval_total_loss` (loss for the validation dataset at a validation step), `/eval_fraction_of_correct_next_step_preds` (the token accuracy at a validation step), `/eval_num_predictions` (number of predicted tokens at a validation step). "If you don't specify a validation dataset when you create the tuning job, only the visualizations for the tuning metrics are available." Viewing tuning metrics in the console is only available for Gemini 2.5 and earlier models.
- The source also shows Console steps, PowerShell, and the Gemini 2.5-and-earlier REST list / get / cancel / generateContent / delete variants (regional host `https://REGION-aiplatform.googleapis.com`); they are not repeated as examples here, and the host switch is described before the first REST example.
- Agent Platform was formerly Vertex AI.
- Adapted from the official docs: the get, cancel and delete examples build the host from `LOCATION` and send the token only to `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com` (exactly `us` or `eu`; https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24); any other value stops them before the token is read, as in [use.md](./use.md).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.

## Related

- [use.md](./use.md)
- [supervised-tuning.md](./supervised-tuning.md)
- [tuning.md](./tuning.md)

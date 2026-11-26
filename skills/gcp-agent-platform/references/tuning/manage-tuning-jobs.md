---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use
---

# Manage supervised tuning jobs and tuned models

List, get and cancel a supervised fine-tuning job, send a test prompt to the tuned model, copy it to the `global` region and serve it there, and the names of the tuning and validation metrics a job collects (the source shows them in the console for Gemini 2.5 and earlier only, and gives no other place to read them). This is the second half of the source page; creating a job is in [use.md](./use.md).

## Signature / Usage

### List, get and cancel a tuning job

Not in the official docs for this page: `genai.Client()` reads the environment variables set in [use.md](./use.md) (`GOOGLE_GENAI_USE_ENTERPRISE`, `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION`) and uses Application Default Credentials ([gcp-auth.md](../overview-setup-sdk/gcp-auth.md)) after `GOOGLE_API_KEY` and `GEMINI_API_KEY` are unset, as in use.md. For every SDK example on this page (list, cancel, test prompt), set `GOOGLE_CLOUD_LOCATION` to the location the job was created in (`us` in use.md; `eu` for an `eu` job): `tunings.list()` lists only that location's jobs (google-genai 3.6.1 requests `projects/PROJECT/locations/LOCATION/tuningJobs`, `_api_client.py`). The `# Example response:` and `# Eg.` comments are the source's, for a `us-central1` job; for a `us` job, expect `locations/us` in the resource names.

Adapted (not in the official docs): each job's `tuned_model_display_name` and `create_time` are printed after `response.name`, to tell the jobs apart by display name and creation time; either can be `None` (Notes).

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))

responses = client.tunings.list()
for response in responses:
    print(response.name, response.tuned_model_display_name, response.create_time)
    # Example response:
    # projects/123456789012/locations/us-central1/tuningJobs/123456789012345
```

Not in the official docs: the REST examples on this page send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.

The get and cancel REST examples on this page use the source's host for Gemini 3 and later, where the job or model is in the `us` or `eu` multi-region (`aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`). A job from the Python example in [use.md](./use.md) (`GOOGLE_CLOUD_LOCATION=us`) is in `us`, which the examples use (the source's `TUNING_JOB_REGION`). For a Gemini 2.5 and earlier job in a single region such as `us-central1`, the source's other REST variant uses `https://TUNING_JOB_REGION-aiplatform.googleapis.com` with the same path; it is not shown here.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). `TUNING_JOB_REGION` is written as `us` in the host and the path (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/tuningJobs/TUNING_JOB_ID" )
```

Adapted (not in the official docs): the source only defines `cancel_tuning_job`; the example also calls it with `tuning_job_name`, the full resource name of the job you checked (for example with the get example above), assigned the placeholder `projects/PROJECT_ID/locations/us/tuningJobs/TUNING_JOB_ID` (replace `PROJECT_ID` and `TUNING_JOB_ID`; `eu` for an `eu` job) (Notes).

```python
from google import genai
from google.genai.types import HttpOptions


def cancel_tuning_job(tuning_job_name: str) -> None:
    client = genai.Client(http_options=HttpOptions(api_version="v1"))

    # Cancel the tuning job.
    # Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
    client.tunings.cancel(name=tuning_job_name)


tuning_job_name = "projects/PROJECT_ID/locations/us/tuningJobs/TUNING_JOB_ID"
cancel_tuning_job(tuning_job_name)
```

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). `TUNING_JOB_REGION` is written as `us` in the host and the path (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/tuningJobs/TUNING_JOB_ID:cancel" )
```

### Send a test prompt to the tuned model

This sends one prompt and checks that a complete answer comes back; to evaluate quality, see the evaluation category ([evaluation-overview.md](../evaluation/evaluation-overview.md)). The official sample does not assign `tuning_job_name`; the example assigns a placeholder to replace. The source recommends "the thinking level to `MINIMAL` (for Gemini 3 and later models) on tuned tasks" (thinking budget `0` for Gemini 2.5 and earlier; supervised-tuning.md); this sample, like the source's, sets no `thinking_config`, so it does not test the tuned model with that setting.

Adapted (not in the official docs): `tuning_job_name`, which the source shows only in a comment, is assigned the placeholder `projects/PROJECT_ID/locations/us/tuningJobs/TUNING_JOB_ID` (replace `PROJECT_ID` and `TUNING_JOB_ID`; `eu` for an `eu` job). After `client.tunings.get`, the example stops unless the job state is `JOB_STATE_SUCCEEDED` and `tuned_model.endpoint` is set, and before `print(response.text)` it stops if the prompt was blocked, the first candidate has no `content` or a `finish_reason` other than `STOP`, or `response.text` is empty (Notes).

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Get the tuning job and the tuned model.
# Eg. tuning_job_name = "projects/123456789012/locations/us-central1/tuningJobs/123456789012345"
tuning_job_name = "projects/PROJECT_ID/locations/us/tuningJobs/TUNING_JOB_ID"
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

Adapted (not in the official docs): `sourceModel` uses `PROJECT_ID`, the project in the URL, instead of `SRC_PROJECT_ID`, and `MODEL_ID@VERSION_ID`, the last segment of the tuning job's `tunedModel.model` (for example `1234567890@1` in [use.md](./use.md)), so the tuned version is copied (Notes). Also added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes).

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

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes).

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

Not in the official docs: copy, endpoint creation and the `deployModel` call below return long-running operations (Discovery `aiplatform.v1`). Poll each operation's `name` with `operations.get` until `done` is true, and stop if `error` is set: `GET https://aiplatform.googleapis.com/v1/OPERATION_NAME`, `OPERATION_NAME` being the operation's whole `name`, on the host of these requests (the source's host for `locations/global`, and the `rootUrl` of Discovery `aiplatform.v1`, where `operations.get` is `GET v1/{+name}` for `projects.locations.operations`, `projects.locations.models.operations` and `projects.locations.endpoints.operations`); wait for the `deployModel` operation before sending requests to the endpoint. Before deploying, show what this run created and check it by eye: the copied version with `GET https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/models/COPIED_MODEL_ID@COPIED_VERSION_ID` (`models.get` takes `@` and a version ID), `COPIED_MODEL_ID` being the last segment of the copy operation's `response.model` and `COPIED_VERSION_ID` its `response.modelVersionId`; the copy request sets no `modelId`, so the copy gets a new ID, and the deploy uses that ID from `response.model`, not the source `MODEL_ID`; and the endpoint with `GET https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/ENDPOINT_ID`, `ENDPOINT_ID` being the last segment of the endpoint creation operation's `response.name`. Deploy only if both are the ones this run created (display name and create time) and the endpoint has no `deployedModels`, then put those IDs in the request below. Use a new endpoint only for this, with no other deploy or traffic change until `deployModel` is done: `trafficSplit` overwrites the split.

Not in the official docs: if the copy or the endpoint creation gives no response (so its operation name is not known), do not resend it at once: first list the models and the endpoints of the same project in `global` (`GET https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/models` and `.../endpoints`; `models.list` and `endpoints.list` are `GET v1/{+parent}/models` and `GET v1/{+parent}/endpoints` in Discovery `aiplatform.v1`) and check by create time whether this run created one; an endpoint `displayName` changed for each run, instead of `tuned_global_endpoint`, makes it easier to find.

Adapted (not in the official docs): `MODEL_ID` is written as `COPIED_MODEL_ID@COPIED_VERSION_ID`, the copied version checked above, and `"trafficSplit": {"0": 100}` is added, so the new endpoint sends its traffic to this model (Notes). Also added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json" \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/ENDPOINT_ID:deployModel" \
     -d '{
       "deployedModel": {
         "model": "projects/PROJECT_ID/locations/global/models/COPIED_MODEL_ID@COPIED_VERSION_ID",
         "displayName": "tuned_deploy_model",
         "automaticResources": {"minReplicaCount": 1, "maxReplicaCount": 1}
       },
       "trafficSplit": {"0": 100}
     }' )
```

### Delete a tuned model

The source calls `models.delete` (`DELETE .../models/MODEL_ID`), which deletes the whole model with every version. Not in the official docs: this page shows no command for it, because any check and the delete are separate requests, so a version added between them would be deleted too. `models.deleteVersion` deletes one version, but "Deleting the only version in the Model is not allowed."; for `models.delete`, "A model cannot be deleted if any Endpoint resource has a DeployedModel based on the model in its deployed_models field." (Discovery `aiplatform.v1`).

## Options / Props

| Name | Required | Format | Used by |
|---|---|---|---|
| `GOOGLE_GENAI_USE_ENTERPRISE`, `GOOGLE_CLOUD_PROJECT` | Yes | Environment variables, as in [use.md](./use.md) | SDK examples |
| `GOOGLE_CLOUD_LOCATION` | Yes | Environment variable: the job's location (`us` or `eu`) | SDK examples |
| `tuning_job_name` | Yes | `projects/.../locations/.../tuningJobs/...` | SDK cancel and test prompt |
| `PROJECT_ID` | Yes | Project ID; the same project in copy, endpoint creation and deploy | REST examples, SDK cancel and test prompt |
| `TUNING_JOB_ID` | Yes | Last segment of the job's name | REST get and cancel, SDK cancel and test prompt |
| `SRC_LOCATION` | Yes | Region of the tuned model (for example `us` or `eu`) | REST copy |
| `MODEL_ID@VERSION_ID` | Yes | Last segment of `tunedModel.model` (for example `1234567890@1`) | REST copy |
| `COPIED_MODEL_ID@COPIED_VERSION_ID` | Yes | Last segment of the copy operation's `response.model`, `@`, and its `response.modelVersionId` (not the source `MODEL_ID`) | REST deploy |
| `ENDPOINT_ID` | Yes | Last segment of the endpoint creation operation's `response.name` | REST deploy |

## Notes

- Adapted from the official docs: the test prompt sample ("Evaluate the tuned model" in the source) reads `tuning_job.tuned_model.endpoint` without checking the job. google-genai 3.6.1 types `TuningJob.tuned_model` as `Optional[TunedModel]`, so the example stops unless the state is `JOB_STATE_SUCCEEDED` and an endpoint is set (the same state check as in [use.md](./use.md)). Not in the official docs: the example checks `prompt_feedback.block_reason`, then that the first candidate has `content` and `finish_reason` `STOP`, before `print(response.text)` (google-genai 3.6.1 types these fields as optional; `FinishReason` is a string enum), and that `response.text` is not empty (it skips parts with `thought` set and is `None` if no other part has text, `types.py`).
- Cancel: "If you configured the Gen AI evaluation service to run automatically during tuning, any evaluations that are in progress still run to completion even if you cancel the tuning job."
- Copy and serve: "To serve a tuned model on a global endpoint, copy an existing tuned model from a source region (such as `us` or `eu`) to the `global` region, create a global endpoint, and deploy the model to the endpoint."
- Corrected from the official docs: `sourceModel` was `projects/SRC_PROJECT_ID/locations/SRC_LOCATION/models/MODEL_ID`; Discovery `aiplatform.v1` `CopyModelRequest.sourceModel` says "That Model must be in the same Project.", so the example uses `PROJECT_ID`. The copy-model page shows `"sourceModel": "projects/PROJECT_ID/locations/SOURCE_LOCATION/models/MODEL_ID[@VERSION_ID]"` and copies the default version without it (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/copy-model, retrieved 2026-11-21), so the example copies the versioned `TunedModel.model`.
- Adapted from the official docs: the source's `deployModel` request has no `trafficSplit`. Discovery `aiplatform.v1` `DeployModelRequest.trafficSplit`: "If this field is non-empty, then the Endpoint's traffic_split will be overwritten with it. To refer to the ID of the just being deployed Model, a "0" should be used" ... "If this field is empty, then the Endpoint's traffic_split is not updated."; `Endpoint.trafficSplit`: "If a DeployedModel's ID is not listed in this map, then it receives no traffic."
- Adapted from the official docs: the source deploys `MODEL_ID` with no version. `CopyModelRequest.modelId` is "Optional" (Discovery `aiplatform.v1`), so the copied model's ID comes from the copy operation's `response.model`, and the example deploys it at `response.modelVersionId` ("The version ID of the model that is copied."): `DeployedModel.model` "may contain version id" and "if no version is specified, the default version will be deployed" (Discovery `aiplatform.v1`). Not in the official docs: the IDs are typed in after the GET check above; the example itself does not check them.
- Global endpoint serving: use `https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/endpoints/ENDPOINT_ID:generateContent` instead of the `.rep.googleapis.com` multi-region host. The source's note on CMEK, Data Residency Zones and where adapters are stored is quoted before the copy command (moved there from these Notes).
- Clean up (Discovery `aiplatform.v1`): `endpoints.undeployModel` "Undeploys a Model from an Endpoint, removing a DeployedModel from it, and freeing all resources it's using.", then `endpoints.delete` deletes the endpoint. Not in the official docs: both return an operation; run `endpoints.delete`, and any model delete, only after the undeploy operation is `done` without `error`. For `models.copy` the same document says "The source Model must exist in the same Project."
- Model tuning metrics (collected automatically): `/train_total_loss` (loss for the tuning dataset at a training step), `/train_fraction_of_correct_next_step_preds` (the token accuracy at a training step), `/train_num_predictions` (number of predicted tokens at a training step).
- Model validation metrics (when a validation dataset is configured): `/eval_total_loss` (loss for the validation dataset at a validation step), `/eval_fraction_of_correct_next_step_preds` (the token accuracy at a validation step), `/eval_num_predictions` (number of predicted tokens at a validation step). "If you don't specify a validation dataset when you create the tuning job, only the visualizations for the tuning metrics are available." Viewing tuning metrics in the console is only available for Gemini 2.5 and earlier models (listed as retired, [supervised-tuning.md](./supervised-tuning.md)).
- The source also shows Console steps, PowerShell, and the Gemini 2.5-and-earlier REST list / get / cancel / generateContent / delete variants (regional host `https://REGION-aiplatform.googleapis.com`); they are not repeated as examples here, and the host switch is described before the first REST example.
- Agent Platform was formerly Vertex AI.
- Adapted from the official docs: the get and cancel examples write the source's `TUNING_JOB_REGION` as `us` in the host and the path; for an `eu` job, replace `us` with `eu` in both (`aiplatform.eu.rep.googleapis.com`, https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's cancel sample only defines `cancel_tuning_job`; the example also assigns `tuning_job_name` the placeholder `projects/PROJECT_ID/locations/us/tuningJobs/TUNING_JOB_ID`, as in the test prompt example, and calls it.
- Adapted from the official docs: the list example prints only `response.name` in the source; it also prints `tuned_model_display_name` and `create_time`, both `Optional` fields of `TuningJob` (google-genai 3.6.1 `google/genai/types.py`).
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- The REST examples have literal placeholders (`PROJECT_ID`, `TUNING_JOB_ID` and the IDs in copy, endpoint creation and deploy) in the URL.

## Related

- [use.md](./use.md)
- [supervised-tuning.md](./supervised-tuning.md)
- [tuning.md](./tuning.md)

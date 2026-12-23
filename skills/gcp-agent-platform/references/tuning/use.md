---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use
---

# Tune Gemini models by using supervised fine-tuning

How to create a supervised fine-tuning job for a Gemini model. Jobs can be created with the Google Gen AI SDK, the REST API, or Colab Enterprise, and for Gemini 2.5 and earlier also with the Google Cloud console. Prepare a dataset first (see [prepare-data.md](./prepare-data.md)). Listing, getting and cancelling tuning jobs, and testing and copying tuned models, are in [manage-tuning-jobs.md](./manage-tuning-jobs.md).

## Signature / Usage

### Create a tuning job: environment (Google Gen AI SDK)

"User data, such as the transformed dataset and the tuned model, is stored in the tuning job region. During tuning, computation could be offloaded to other `US` or `EU` regions for available accelerators." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning, retrieved 2026-11-21)

Adapted (not in the official docs): the source's comment `# Use us-central1 for Gemini 2.5 and earlier models` is moved to Notes; for Gemini 3 and later set `GOOGLE_CLOUD_LOCATION` to `us` or `eu`.

```bash
# Replace PROJECT_ID with your project ID, and set GOOGLE_CLOUD_LOCATION to
# the region where the tuning job runs.
export GOOGLE_CLOUD_PROJECT=PROJECT_ID
export GOOGLE_CLOUD_LOCATION=us
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

### Create a tuning job: Python

Requires ADC ([gcp-auth.md](../overview-setup-sdk/gcp-auth.md)). If `GOOGLE_API_KEY` or `GEMINI_API_KEY` is set, unset both and check that an ADC call to your project and location succeeds first, as in [migrate-google-ai.md](../overview-setup-sdk/migrate-google-ai.md).

Adapted (not in the official docs): the version is pinned (Notes).

```bash
pip install google-genai==3.6.1
```

The `# Example response:` comments below are the source's output for a `us-central1` job; for the `us` job above, expect `locations/us` in the resource names (Notes).

Adapted (not in the official docs): the source's `gs://cloud-samples-data/...` URIs are written as `TRAINING_DATASET_URI` and `VALIDATION_DATASET_URI`, the REST request's placeholders; replace them with the `gs://` URIs of the datasets you prepared ([prepare-data.md](./prepare-data.md)), and without a validation dataset delete only the `validation_dataset = TuningValidationDataset(...)` definition and the `validation_dataset=validation_dataset,` line, keeping `tuned_model_display_name` (Notes). The source's display name `"Example tuning job"` is replaced by `tuned_gemini_`, the UTC time to the second and 12 random hexadecimal digits (`uuid.uuid4().hex[:12]`), generated for each run and printed before `client.tunings.tune` (Notes). `tuning_job.name` is printed with `flush=True` as soon as `client.tunings.tune` returns, so the job can be tracked or cancelled with [manage-tuning-jobs.md](./manage-tuning-jobs.md) if polling fails (Notes). Removed `evaluation_config` (with `output_gcs_uri` and the imports only it used), because integrated evaluation does not support `gemini-3.5-flash` (Notes). The wait covers every non-terminal job state and starts no new `get` after `MAX_WAIT_SECONDS`: each `get` gets the time remaining right before it, after the state is printed, as its HTTP timeout (not a limit on the whole call), a state returned after the deadline is used as is (a late success counts), the state is checked before sleeping, and the sleep stops at the deadline; a wait timeout and a final state other than success exit with different messages, a success without `tuned_model.model` or `tuned_model.endpoint` exits too, and a `get` past its own timeout raises (Notes).

```python
import datetime
import time
import uuid

from google import genai
from google.genai.types import (
    CreateTuningJobConfig,
    HttpOptions,
    TuningDataset,
    TuningValidationDataset,
)

client = genai.Client(http_options=HttpOptions(api_version="v1beta1"))

training_dataset = TuningDataset(
    gcs_uri="TRAINING_DATASET_URI",
)
validation_dataset = TuningValidationDataset(
    gcs_uri="VALIDATION_DATASET_URI",
)

tuned_model_display_name = f"tuned_gemini_{datetime.datetime.now(datetime.timezone.utc):%Y%m%dT%H%M%SZ}_{uuid.uuid4().hex[:12]}"
print(tuned_model_display_name, flush=True)
tuning_job = client.tunings.tune(
    base_model="gemini-3.5-flash",
    training_dataset=training_dataset,
    config=CreateTuningJobConfig(
        tuned_model_display_name=tuned_model_display_name,
        validation_dataset=validation_dataset,
    ),
)
print(tuning_job.name, flush=True)

running_states = set(
    [
        "JOB_STATE_QUEUED",
        "JOB_STATE_PENDING",
        "JOB_STATE_RUNNING",
        "JOB_STATE_CANCELLING",
        "JOB_STATE_PAUSED",
        "JOB_STATE_UPDATING",
    ]
)

MAX_WAIT_SECONDS = 24 * 60 * 60
deadline = time.monotonic() + MAX_WAIT_SECONDS
while tuning_job.state in running_states:
    print(tuning_job.state)
    remaining = deadline - time.monotonic()
    if remaining <= 0:
        break
    tuning_job = client.tunings.get(
        name=tuning_job.name,
        config={"http_options": {"timeout": max(1, int(remaining * 1000))}},
    )
    remaining = deadline - time.monotonic()
    if tuning_job.state in running_states and remaining > 0:
        time.sleep(min(60, remaining))

if tuning_job.state in running_states:
    raise SystemExit(f"{tuning_job.name}: still {tuning_job.state} after {MAX_WAIT_SECONDS} s")
if tuning_job.state != "JOB_STATE_SUCCEEDED":
    raise SystemExit(f"{tuning_job.name}: {tuning_job.state}")
if (
    not tuning_job.tuned_model
    or not tuning_job.tuned_model.model
    or not tuning_job.tuned_model.endpoint
):
    raise SystemExit(f"{tuning_job.name}: {tuning_job.state}, no tuned model or endpoint")

print(tuning_job.tuned_model.model)
print(tuning_job.tuned_model.endpoint)
print(tuning_job.experiment)
# Example response:
# projects/123456789012/locations/us-central1/models/1234567890@1
# projects/123456789012/locations/us-central1/endpoints/123456789012345
# projects/123456789012/locations/us-central1/metadataStores/default/contexts/tuning-experiment-2025010112345678

if tuning_job.tuned_model.checkpoints:
    for i, checkpoint in enumerate(tuning_job.tuned_model.checkpoints):
        print(f"Checkpoint {i + 1}: ", checkpoint)
    # Example response:
    # Checkpoint 1:  checkpoint_id='1' epoch=1 step=10 endpoint='projects/123456789012/locations/us-central1/endpoints/123456789000000'
    # Checkpoint 2:  checkpoint_id='2' epoch=2 step=20 endpoint='projects/123456789012/locations/us-central1/endpoints/123456789012345'
```

Not in the official docs: the example prints the display name it generated for this run before creating the job; keep it. If `client.tunings.tune` gives no response (a dropped connection or a timeout, so the job name is not known), do not rerun it at once: first list the tuning jobs of the same project and location as in [manage-tuning-jobs.md](./manage-tuning-jobs.md#list-get-and-cancel-a-tuning-job) and look for that display name (`tuned_model_display_name`), checking the creation time (`create_time`); if this run's job was created, follow it instead of rerunning.

### Create a tuning job: REST (Gemini 3 and later, `us` / `eu` multi-region endpoint)

Not in the official docs: the REST example sends the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.

`POST https://aiplatform.TUNING_JOB_REGION.rep.googleapis.com/v1/projects/PROJECT_ID/locations/TUNING_JOB_REGION/tuningJobs` with this request body:

```text
{
  "baseModel": "BASE_MODEL",
  "supervisedTuningSpec" : {
      "trainingDatasetUri": "TRAINING_DATASET_URI",
      "validationDatasetUri": "VALIDATION_DATASET_URI",
      "hyperParameters": {
          "epochCount": EPOCH_COUNT,
          "adapterSize": "ADAPTER_SIZE",
          "learningRateMultiplier": LEARNING_RATE_MULTIPLIER
      },
      "exportLastCheckpointOnly": EXPORT_LAST_CHECKPOINT_ONLY
  },
  "tunedModelDisplayName": "TUNED_MODEL_DISPLAYNAME",
  "encryptionSpec": {
    "kmsKeyName": "KMS_KEY_NAME"
  },
  "serviceAccount": "SERVICE_ACCOUNT"
}
```

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The source's `PROJECT_ID=PROJECT_ID` and `LOCATION=us` lines are dropped and the URL is written with `PROJECT_ID` and `us` in place of `${PROJECT_ID}` and `${LOCATION}` (Notes). Otherwise the body is the source's example body: `jq` (needed for this example) builds it from a quoted here-document whose line 1 is the training dataset URI (`TRAINING_DATASET_URI`) and optional line 2 the validation dataset URI (`VALIDATION_DATASET_URI`); without a validation dataset delete line 2, and `validationDatasetUri` is left out. The source's display name `"tuned_gemini"` is replaced by `tuned_gemini_`, the UTC time to the second (`date -u +%Y%m%dT%H%M%SZ`) and 12 random hexadecimal digits (6 bytes of `/dev/urandom` through `od` and `tr`; nothing is sent if `date` fails or the value is not 12 characters, which is what an `od` that fails or reads less gives; the exit status of `od` itself is not checked, because the pipeline's status is that of `tr`, so an `od` that printed all 12 digits and then failed would still be used), generated for each run, written to standard error before anything is sent, and passed to `jq` with `--arg`; the only values written into the example are the two URIs. An empty line, an empty line 1 or more than two lines makes `jq` fail, and then neither the token is read nor anything sent (Notes).

```bash
( set +x; set +a; unset TOKEN BODY NAME RND
NAME=$(date -u +%Y%m%dT%H%M%SZ) && RND=$(od -An -N6 -tx1 /dev/urandom | tr -d ' \n') && [ ${#RND} -eq 12 ] && NAME="tuned_gemini_${NAME}_${RND}" && printf 'tunedModelDisplayName: %s\n' "$NAME" >&2 &&
{ BODY=$(jq -n --rawfile v /dev/stdin --arg n "$NAME" '($v | rtrimstr("\n") | split("\n")) as $u | if ($u | length) < 1 or ($u | length) > 2 or any($u[]; . == "") then error("line 1: the training dataset URI; line 2 (optional): the validation dataset URI") else . end |
{
   "baseModel": "gemini-3.5-flash",
   "supervisedTuningSpec" : ({
      "trainingDatasetUri": $u[0]
   } + (if ($u | length) == 2 then {"validationDatasetUri": $u[1]} else {} end)),
   "tunedModelDisplayName": $n
}') && [ -n "$BODY" ]; } <<'EOF' &&
TRAINING_DATASET_URI
VALIDATION_DATASET_URI
EOF
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body \
-X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json; charset=utf-8" \
--data-binary @- \
"https://aiplatform.us.rep.googleapis.com/v1/projects/PROJECT_ID/locations/us/tuningJobs" )
```

Not in the official docs: the example prints the display name it generated for this run before creating the job; keep it. If the create request gives no response (a dropped connection or a timeout, so the job `name` is not known), do not resend it at once: first list the tuning jobs of the same project and location (the Python list in [manage-tuning-jobs.md](./manage-tuning-jobs.md#list-get-and-cancel-a-tuning-job); `tuningJobs.list` is `GET v1/{+parent}/tuningJobs` in Discovery `aiplatform.v1`) and look for that `tunedModelDisplayName`, checking `createTime`; if this run's job was created, follow it instead of resending.

The source also has a Gemini 2.5 and earlier variant of this request (regional host `https://TUNING_JOB_REGION-aiplatform.googleapis.com`). It is not shown: the model versions page lists October 20, 2026 as the retirement date of `gemini-2.5-pro`, `gemini-2.5-flash` and `gemini-2.5-flash-lite` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21).

## Options / Props

| Name | Description |
|---|---|
| `PROJECT_ID` | Your [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifiers). |
| `TUNING_JOB_REGION` | The [region](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations) where the tuning job runs. This is also the default region for where the tuned model is uploaded. |
| `BASE_MODEL` | Name of the foundation model to tune. |
| `TRAINING_DATASET_URI` | Cloud Storage URI of your training dataset. The dataset must be formatted as a JSONL file. Not in the official docs: that is the requirement for the `gs://` file; the API field `trainingDatasetUri` also takes the resource name of a Multimodal Dataset (Discovery `aiplatform.v1`), and the examples on this page are written for a `gs://` URI. For best results, provide at least 100 to 500 examples. For more information, see [About supervised tuning datasets](./prepare-data.md). |
| `VALIDATION_DATASET_URI` | Optional: The Cloud Storage URI of your validation dataset file. Not in the official docs: as for `TRAINING_DATASET_URI`, the API field also takes a Multimodal Dataset resource name; the examples are written for `gs://`. |
| `EPOCH_COUNT` | Optional: The number of complete passes the model makes over the entire training dataset during training. Leave it unset to use the [pre-populated recommended value](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning#supervisedtuningspec). |
| `ADAPTER_SIZE` | Optional: The [Adapter size](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning#adaptersize) to use for the tuning job. For example, `ADAPTER_SIZE_FOUR` (Discovery `aiplatform.v1`). The adapter size influences the number of trainable parameters for the tuning job. A larger adapter size implies that the model can learn more complex tasks, but it requires a larger training dataset and longer training times. |
| `LEARNING_RATE_MULTIPLIER` | Optional: A multiplier to apply to the recommended learning rate. Leave it unset to use the [recommended value](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning#supervisedtuningspec). |
| `EXPORT_LAST_CHECKPOINT_ONLY` | Optional: Set to `true` to use only the latest checkpoint. |
| `TUNED_MODEL_DISPLAYNAME` | Optional: A display name for the tuned model. If not set, a random name is generated. Not in the official docs: the two create examples generate it for each run (Notes). |
| `KMS_KEY_NAME` | Optional: The Cloud Key Management Service resource identifier of the customer-managed encryption key used to protect a resource. The key has the format: `projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key`. The key needs to be in the same region as where the compute resource is created. For more information, see [Customer-managed encryption keys (CMEK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek). |
| `SERVICE_ACCOUNT` | Optional: The service account that the tuningJob workload runs as. If not specified, the Agent Platform Secure Fine-Tuning Service Agent in the project is used. See [Tuning Service Agent](https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-account). If you plan to use a customer-managed Service Account, grant the [Tuning Service Agent](https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-account) `roles/iam.serviceAccountTokenCreator` role to the customer-managed Service Account (not in the official docs: on that service account only, with the Tuning Service Agent as the member; Notes). Not in the official docs: the official pages do not state the permissions a customer-managed service account needs (Notes); until you confirm them, leave `serviceAccount` unset so that the default Tuning Service Agent is used. |

## Notes

- Adapted from the official docs: the source's environment example ends `GOOGLE_CLOUD_LOCATION=us` with the comment "Use us-central1 for Gemini 2.5 and earlier models"; it is kept here, for existing Gemini 2.5 jobs and models (listed as retired), not in the example.
- `TUNING_JOB_REGION` depends on the model: "For Gemini 3 and later models, use the `us` or `eu` multi-region endpoint." and "Multi-region endpoints aren't supported for Gemini 2.5 and earlier models. Use a regional endpoint, such as `us-central1`." The other request-data placeholders of the REST request are under Options / Props, from the source's list (the same for its Gemini 2.5 variant, apart from this sentence and the `METRIC_SPEC` group of the omitted `evaluationConfig` request).
- The request-body template under "Create a tuning job: REST (Gemini 3 and later, `us` / `eu` multi-region endpoint)" uses unquoted placeholders (`EPOCH_COUNT`, `LEARNING_RATE_MULTIPLIER`, `EXPORT_LAST_CHECKPOINT_ONLY`), so it is shown as `text`; it is not valid JSON until they are replaced.
- Integrated evaluation (REST, Gemini 2.5 and earlier): `METRIC_SPEC` is one or more of `pointwiseMetricSpec`, `pairwiseMetricSpec`, `exactMatchSpec`, `bleuSpec`, and `rougeSpec`; `CLOUD_STORAGE_BUCKET` stores the evaluation results. The request with `evaluationConfig` is omitted here.
- Console (Gemini 2.5 and earlier only): the tuned model name can be up to 128 characters.
- Hyperparameters: submit the first job without changing them; defaults are the recommended values from benchmarking. Epochs are adjusted automatically to the dataset size. Raise the learning rate multiplier to converge faster, lower it to avoid overfitting.
- For `serviceAccount`, the Discovery document (`aiplatform.v1`, `TuningJob`) says "Users starting the pipeline must have the `iam.serviceAccounts.actAs` permission on this service account."
- Corrected from the official docs: the Python sample tunes `gemini-3.5-flash` with `evaluation_config` (a `FLUENCY` `Metric`, results under `output_gcs_uri`, a line the source leaves commented out), but the source offers `evaluationConfig` "For Gemini 2.5 and earlier models" in `us-central1`, and the supervised tuning page lists its supported models as `gemini-2.5-pro`, `gemini-2.5-flash`, and `gemini-2.5-flash-lite`; the example omits it. The model versions page lists those models' retirement date as October 20, 2026 (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21), so this page shows no job with integrated evaluation.
- As written in the source, the Python sample loops while `tuning_job.state` is `JOB_STATE_PENDING` or `JOB_STATE_RUNNING` and then reads `tuning_job.tuned_model`; it does not branch on the final state. Adapted from the official docs: the loop stops after `MAX_WAIT_SECONDS` (24 hours, not from the docs; the job keeps running), and the sample exits unless the state is `JOB_STATE_SUCCEEDED` and `tuned_model`, `tuned_model.model` and `tuned_model.endpoint` are set (all `Optional` in google-genai 3.6.1). The loop also waits on `JOB_STATE_QUEUED` ("The job has been just created or resumed and processing has not yet begun."), `JOB_STATE_CANCELLING`, `JOB_STATE_PAUSED` and `JOB_STATE_UPDATING`, the non-terminal values of `TuningJob.state` in Discovery `aiplatform.v1`; a timeout exits with "still ...". No `get` starts after the deadline; its `http_options.timeout` is the time remaining right before the call (after the state is printed), in milliseconds (google-genai 3.6.1 `HttpOptions.timeout`: "Timeout for the request in milliseconds."), passed to the HTTP client as `timeout` (`_api_client.py`); httpx applies it per operation ("5s timeout on all operations", httpx 0.28.1 `Timeout`), so a `get` can return after the deadline, and its state is used as is. A `get` that runs past its timeout raises the HTTP client's timeout error instead of exiting with "still ..." (with no client `retry_options` the SDK makes one attempt, `_api_client.py`).
- For thinking models the source recommends the thinking level `LOW` (Gemini 3.8 Flash) or `MINIMAL` (other Gemini 3 models), or a thinking budget of `0` ("for Gemini 2.5 and earlier models") on tuned tasks. Set `0` only for Gemini 2.5 Flash and Flash-Lite: the thinking page says "You can't turn off thinking for Gemini 2.5 Pro." and lists 128 as its minimum budget.
- Console create / list / details / cancel / test / metrics are available for Gemini 2.5 and earlier only. The source also shows Console, PowerShell, Colab Enterprise side-panel steps, the 2.5-and-earlier REST list / get / cancel / generateContent / delete variants (regional host `https://REGION-aiplatform.googleapis.com`), and the REST request with `evaluationConfig`; they are omitted here.
- Agent Platform was formerly Vertex AI; the SDK shown is the Google Gen AI SDK (`google-genai`) with the Agent Platform endpoint and ADC. API keys of Google AI Studio belong to the `google-gemini-api` skill.
- Source inconsistency: the Python sample output shows `us-central1` resource names (model, endpoint, experiment, checkpoints), although the example sets `GOOGLE_CLOUD_LOCATION=us`; the output is kept as in the source. The source says the tuning job region "is also the default region for where the tuned model is uploaded".
- The model versions page lists May 19, 2027 or later as the retirement date of `gemini-3.5-flash` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21); the supervised tuning page lists it as supported, in `us` and `eu` only ([supervised-tuning.md](./supervised-tuning.md)).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use (retrieved 2026-11-21; thinking settings rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Role scope (not in the official docs): for the `SERVICE_ACCOUNT` row, the source grants `roles/iam.serviceAccountTokenCreator` "to the customer-managed Service Account", that is, on that service account, with the Tuning Service Agent as the member (the IAM roles reference lists "Service Account" under "Lowest-level resources where you can grant this role" for this role). Not in the official docs: with gcloud 593.0.0 that grant is `gcloud iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-vertex-tune.iam.gserviceaccount.com --role=roles/iam.serviceAccountTokenCreator --condition=None`, a command that "adds an IAM policy binding to a service account resource" (its help is in the gcp-foundation skill, `gcloud iam service-accounts add-iam-policy-binding`). The member is the "Vertex AI Secure Fine Tuning Service Agent", `service-PROJECT_NUMBER@gcp-sa-vertex-tune.iam.gserviceaccount.com` (https://docs.cloud.google.com/iam/docs/service-agents, retrieved 2026-11-24), with `PROJECT_NUMBER` of the project that runs the tuning job. `--condition=None` is there because gcloud stops in non-interactive mode when the policy has conditional bindings and no condition is given ("Run the command again with `--condition=None`", `googlecloudsdk/command_lib/iam/iam_util.py`, read, not run).
- Corrected from the official docs: the `SERVICE_ACCOUNT` row leaves out the source's sentence "If you plan to use a customer-managed Service Account, you must grant the `roles/aiplatform.tuningServiceAgent` role to the service account.", and its next sentence, "Also grant the ...", is written as "If you plan to use a customer-managed Service Account, grant the ...".
- Source inconsistency: the access control page says of this role "Do not grant service agent roles to any principals except service agents." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control, retrieved 2026-11-21). Neither page states which permissions a customer-managed service account needs instead; confirm that with the official pages before using one.
- Adapted from the official docs: the REST example writes the source's `TUNING_JOB_REGION` as `us`, the Python example's `GOOGLE_CLOUD_LOCATION`, in the host and the path; for an `eu` job, replace `us` with `eu` in both (`aiplatform.eu.rep.googleapis.com`, https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24). The source uses `us` or `eu` for Gemini 3 and later and a region for Gemini 2.5 and earlier.
- Adapted from the official docs: the REST example is the source's "Example curl command" with the token, host and `curl` option changes above. Not in the official docs: the URIs are read by `jq` as data, one per line, so tabs, quotes and `\` in them stay data and the body stays valid JSON; one URI per line is safe because "Object names cannot contain Carriage Return or Line Feed characters." (Cloud Storage objects, "Naming considerations", https://docs.cloud.google.com/storage/docs/objects, retrieved 2026-11-26). The source marks `VALIDATION_DATASET_URI` Optional, but its examples send a validation dataset, and [prepare-data.md](./prepare-data.md)'s source says "We strongly recommend that you provide a validation dataset." The display names `"Example tuning job"` (Python) and `"tuned_gemini"` (REST) are replaced by a name generated for each run, `tuned_gemini_`, the UTC time to the second and 12 random hexadecimal digits (for example `tuned_gemini_20261126T081100Z_5e2f8c108496`, 42 characters), so that two runs started in the same second still get different names and the job of a run can be found by its name; Discovery `aiplatform.v1` `TuningJob.tunedModelDisplayName`: "The name can be up to 128 characters long and can consist of any UTF-8 characters."
- Adapted from the official docs: the Python sample sets `gcs_uri` to `gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_train_data.jsonl` and `sft_validation_data.jsonl`, the source's sample data; the example writes the placeholders `TRAINING_DATASET_URI` and `VALIDATION_DATASET_URI` instead, as Python string literals like the source's (an object name with `"` or `\` is written with Python escapes, `\"` and `\\`). Not in the official docs: left unreplaced, the placeholders name no Cloud Storage object, so the request is expected to fail instead of starting a job on the source's sample data (that API error was not checked).
- Adapted from the official docs: while waiting, the Python sample prints only `tuning_job.state`; here `print(tuning_job.name, flush=True)` follows `client.tunings.tune`, so the job's resource name (`projects/.../locations/.../tuningJobs/...`) is shown, and written out even when standard output is a pipe or file, before the first `get`. If a `get` raises (for example a network error or its HTTP timeout), the job may keep running: get or cancel it with that name ([manage-tuning-jobs.md](./manage-tuning-jobs.md): `cancel_tuning_job(tuning_job_name)` takes the full name, the REST examples its last segment as `TUNING_JOB_ID`) instead of running the sample again, which creates another job. Without the two parts named in the Python example's Adapted line (the `validation_dataset = TuningValidationDataset(...)` definition and the `validation_dataset=validation_dataset,` line), `CreateTuningJobConfig` gets no `validation_dataset`, which is then `None`: `validation_dataset: Optional[TuningValidationDataset] = Field(default=None, ...)` in `class CreateTuningJobConfig` (google-genai 3.6.1 `google/genai/types.py`).
- Adapted from the official docs: the source runs `pip install --upgrade google-genai`; the example pins 3.6.1, the version checked for this page.
- "For best results, provide at least 100 to 500 examples" (`TRAINING_DATASET_URI`) is the source's wording; the recommended starting size is 100 examples, as [prepare-data.md](./prepare-data.md) quotes: "For best results, we recommend that you start with 100 examples."

## Related

- [manage-tuning-jobs.md](./manage-tuning-jobs.md)
- [supervised-tuning.md](./supervised-tuning.md)
- [prepare-data.md](./prepare-data.md)
- [tuning.md](./tuning.md)

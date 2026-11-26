---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use
---

# Tune Gemini models by using supervised fine-tuning

How to create a supervised fine-tuning job for a Gemini model. Jobs can be created with the Google Gen AI SDK, the REST API, or Colab Enterprise, and for Gemini 2.5 and earlier also with the Google Cloud console. Prepare a dataset first (see [prepare-data.md](./prepare-data.md)). Listing, getting and cancelling tuning jobs, and testing and copying tuned models, are in [manage-tuning-jobs.md](./manage-tuning-jobs.md).

## Signature / Usage

### Create a tuning job: environment (Google Gen AI SDK)

"User data, such as the transformed dataset and the tuned model, is stored in the tuning job region. During tuning, computation could be offloaded to other `US` or `EU` regions for available accelerators." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning, retrieved 2026-11-21)

```bash
# Replace PROJECT_ID with your project ID, and set GOOGLE_CLOUD_LOCATION to
# the region where the tuning job runs.
export GOOGLE_CLOUD_PROJECT=PROJECT_ID
export GOOGLE_CLOUD_LOCATION=us # Use us-central1 for Gemini 2.5 and earlier models
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

### Create a tuning job: Python

Requires ADC (gcp-auth.md in overview-setup-sdk). If `GOOGLE_API_KEY` or `GEMINI_API_KEY` is set, unset both and check that an ADC call to your project and location succeeds first, as in migrate-google-ai.md in overview-setup-sdk.

Adapted (not in the official docs): the version is pinned (Notes).

```bash
pip install google-genai==3.6.1
```

The `# Example response:` comments below are the source's output for a `us-central1` job; for the `us` job above, expect `locations/us` in the resource names (Notes).

Adapted (not in the official docs): the source's `gs://cloud-samples-data/...` URIs are replaced by inputs, as in the REST example: set `VALIDATION` (`none` or `file`) for each run and the environment variable `RUN_DIR`, an empty directory made for this run only and not shared with another run, and write there `training-dataset-uri.txt` (and, for `file`, `validation-dataset-uri.txt`) with the URIs of the datasets you prepared ([prepare-data.md](./prepare-data.md)); an unset or empty `RUN_DIR`, a missing file, bytes that are not valid UTF-8, a value that fails the shape check (a NUL byte included; bucket naming rules are not checked; rename or copy a dataset whose object name has ASCII whitespace) or another `VALIDATION` raises `SystemExit` before `client.tunings.tune` (Notes). `tuning_job.name` is printed with `flush=True` as soon as `client.tunings.tune` returns, so the job can be tracked or cancelled with [manage-tuning-jobs.md](./manage-tuning-jobs.md) if polling fails (Notes). Removed `evaluation_config` (with `output_gcs_uri` and the imports only it used), because integrated evaluation does not support `gemini-3.5-flash` (Notes). The wait covers every non-terminal job state and starts no new `get` after `MAX_WAIT_SECONDS`: each `get` gets the time remaining right before it, after the state is printed, as its HTTP timeout (not a limit on the whole call), a state returned after the deadline is used as is (a late success counts), the state is checked before sleeping, and the sleep stops at the deadline; a wait timeout and a final state other than success exit with different messages, a success without `tuned_model.model` or `tuned_model.endpoint` exits too, and a `get` past its own timeout raises (Notes).

```python
import os
import time

from google import genai
from google.genai.types import (
    CreateTuningJobConfig,
    HttpOptions,
    TuningDataset,
    TuningValidationDataset,
)

RUN_DIR = os.environ.get("RUN_DIR")
if not RUN_DIR:
    raise SystemExit("set RUN_DIR")

client = genai.Client(http_options=HttpOptions(api_version="v1beta1"))

VALIDATION = "none"  # Set for each run: "none" or "file".


def dataset_uri(path):
    try:
        with open(path, "rb") as f:
            data = f.read(1048577)
        if len(data) > 1048576:
            raise SystemExit(f"{path} is larger than 1 MiB")
        uri = data.decode("utf-8").rstrip("\n")
    except (OSError, UnicodeDecodeError) as e:
        raise SystemExit(f"{path}: {e}")
    bucket, _, obj = uri.removeprefix("gs://").partition("/")
    if (not uri.startswith("gs://") or not bucket or not obj
            or any(c in uri for c in " \t\n\r\v\f\x00") or "gs://" in uri[len("gs://"):]):
        raise SystemExit(f"{path}: not a gs://BUCKET/OBJECT URI")
    return uri


if VALIDATION not in ("none", "file"):
    raise SystemExit("VALIDATION must be none or file")
training_dataset = TuningDataset(
    gcs_uri=dataset_uri(os.path.join(RUN_DIR, "training-dataset-uri.txt")),
)
validation_dataset = None
if VALIDATION == "file":
    validation_dataset = TuningValidationDataset(
        gcs_uri=dataset_uri(os.path.join(RUN_DIR, "validation-dataset-uri.txt")),
    )

tuning_job = client.tunings.tune(
    base_model="gemini-3.5-flash",
    training_dataset=training_dataset,
    config=CreateTuningJobConfig(
        tuned_model_display_name="Example tuning job",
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

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). A `case` check picks the API host and stops unless `LOCATION` is `us` or `eu` (Notes). Set `VALIDATION` for each run: `none` omits `validationDatasetUri`, `file` reads it from `validation-dataset-uri.txt`. Set `RUN_DIR`, an empty directory made for this run only and not shared with another run, and write that file and `training-dataset-uri.txt` there; each must be a single `gs://BUCKET/OBJECT` URI, of which only the shape is checked (`gs://`, a non-empty bucket part, `/`, a non-empty object name, no ASCII whitespace or NUL, no second `gs://`), not the bucket naming rules (rename or copy a dataset whose object name has ASCII whitespace); each file's value is read once, by `jq --rawfile`, which checks the shape and builds the body, and an unset or empty `RUN_DIR`, a missing file, a NUL byte, bytes that are not valid UTF-8 or a value that fails the check stop it before the token is read; the body is sent on standard input (Notes). `PROJECT_ID` must be lowercase letters, digits and `-` (Notes). Each input file is read once, at most 1 MiB + 1 byte (`head -c` piped to `jq --rawfile ... /dev/stdin` with `pipefail`, so a failed read stops it), and one over 1 MiB stops it before the token (a local guard, not an API limit).

```bash
PROJECT_ID=PROJECT_ID
LOCATION=us
VALIDATION=none
( set +x; set +a; unset TOKEN TRAIN VAL API_HOST BODY VALIDATION_FILE
CDPATH= cd -- "${RUN_DIR:?set RUN_DIR}/." || exit 1
case "${LOCATION}" in
  us) API_HOST="aiplatform.us.rep.googleapis.com" ;;
  eu) API_HOST="aiplatform.eu.rep.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${PROJECT_ID}" in ""|*[^$LOWER$DIGIT-]*) echo "unsupported PROJECT_ID" >&2; exit 1 ;; esac
case "$VALIDATION" in
  none) VALIDATION_FILE=/dev/null ;;
  file) VALIDATION_FILE=validation-dataset-uri.txt ;;
  *) exit 1 ;;
esac
TRAIN=$(set -o pipefail; head -c 1048577 training-dataset-uri.txt | jq -n --rawfile v /dev/stdin '{train: $v}') || exit 1
VAL=$(set -o pipefail; head -c 1048577 "$VALIDATION_FILE" | jq -n --rawfile v /dev/stdin '{val: $v}') || exit 1
BODY=$(printf '%s\n' "$TRAIN" "$VAL" | jq -s --arg validation "$VALIDATION" 'add | .train as $train | .val as $val | def uri_check(f): if utf8bytelength > 1048576 then error(f + " is larger than 1 MiB") else . end | explode as $c | .[:reduce range($c | length) as $i (0; if $c[$i] == 10 then . else $i + 1 end)] | if startswith("gs://") and (.[5:] | (split("/") | .[0] != "" and (.[1:] | join("/")) != "") and (contains("gs://") | not)) and all(explode[]; . != 0 and . != 32 and (. < 9 or . > 13) and . != 65533) then . else error("not a single gs://BUCKET/OBJECT URI") end;
{
   "baseModel": "gemini-3.5-flash",
   "supervisedTuningSpec" : {
      "trainingDatasetUri": ($train | uri_check("training-dataset-uri.txt"))
   },
   "tunedModelDisplayName": "tuned_gemini"
} | if $validation == "none" then . else .supervisedTuningSpec.validationDatasetUri = ($val | uri_check("validation-dataset-uri.txt")) end') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body \
-X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json; charset=utf-8" \
--data-binary @- \
"https://${API_HOST}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/tuningJobs" )
```

The source also has a Gemini 2.5 and earlier variant of this request (regional host `https://TUNING_JOB_REGION-aiplatform.googleapis.com`). It is not shown: the model versions page lists October 20, 2026 as the retirement date of `gemini-2.5-pro`, `gemini-2.5-flash` and `gemini-2.5-flash-lite` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21).

## Options / Props

| Name | Description |
|---|---|
| `PROJECT_ID` | Your [project ID](https://docs.cloud.google.com/resource-manager/docs/creating-managing-projects#identifiers). |
| `TUNING_JOB_REGION` | The [region](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations) where the tuning job runs. This is also the default region for where the tuned model is uploaded. |
| `BASE_MODEL` | Name of the foundation model to tune. |
| `TRAINING_DATASET_URI` | Cloud Storage URI of your training dataset. The dataset must be formatted as a JSONL file. Not in the official docs: the API field `trainingDatasetUri` also takes the resource name of a Multimodal Dataset (Discovery `aiplatform.v1`); the example on this page accepts only a `gs://` URI of a JSONL file. For best results, provide at least 100 to 500 examples. For more information, see [About supervised tuning datasets](./prepare-data.md). |
| `VALIDATION_DATASET_URI` | Optional: The Cloud Storage URI of your validation dataset file. Not in the official docs: as for `TRAINING_DATASET_URI`, the API field also takes a Multimodal Dataset resource name; the example accepts only `gs://`. |
| `EPOCH_COUNT` | Optional: The number of complete passes the model makes over the entire training dataset during training. Leave it unset to use the [pre-populated recommended value](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning#supervisedtuningspec). |
| `ADAPTER_SIZE` | Optional: The [Adapter size](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning#adaptersize) to use for the tuning job. For example, `ADAPTER_SIZE_FOUR` (Discovery `aiplatform.v1`). The adapter size influences the number of trainable parameters for the tuning job. A larger adapter size implies that the model can learn more complex tasks, but it requires a larger training dataset and longer training times. |
| `LEARNING_RATE_MULTIPLIER` | Optional: A multiplier to apply to the recommended learning rate. Leave it unset to use the [recommended value](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/tuning#supervisedtuningspec). |
| `EXPORT_LAST_CHECKPOINT_ONLY` | Optional: Set to `true` to use only the latest checkpoint. |
| `TUNED_MODEL_DISPLAYNAME` | Optional: A display name for the tuned model. If not set, a random name is generated. |
| `KMS_KEY_NAME` | Optional: The Cloud Key Management Service resource identifier of the customer-managed encryption key used to protect a resource. The key has the format: `projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key`. The key needs to be in the same region as where the compute resource is created. For more information, see [Customer-managed encryption keys (CMEK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek). |
| `SERVICE_ACCOUNT` | Optional: The service account that the tuningJob workload runs as. If not specified, the Agent Platform Secure Fine-Tuning Service Agent in the project is used. See [Tuning Service Agent](https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-account). If you plan to use a customer-managed Service Account, grant the [Tuning Service Agent](https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-account) `roles/iam.serviceAccountTokenCreator` role to the customer-managed Service Account (not in the official docs: on that service account only, with the Tuning Service Agent as the member; Notes). |

## Notes

- `TUNING_JOB_REGION` depends on the model: "For Gemini 3 and later models, use the `us` or `eu` multi-region endpoint." and "Multi-region endpoints aren't supported for Gemini 2.5 and earlier models. Use a regional endpoint, such as `us-central1`." The other request-data placeholders of the REST request are under Options / Props, from the source's list (the same for its Gemini 2.5 variant, apart from this sentence and the `METRIC_SPEC` group of the omitted `evaluationConfig` request).
- The request-body template under "Create a tuning job: REST (Gemini 3 and later, `us` / `eu` multi-region endpoint)" uses unquoted placeholders (`EPOCH_COUNT`, `LEARNING_RATE_MULTIPLIER`, `EXPORT_LAST_CHECKPOINT_ONLY`), so it is shown as `text`; it is not valid JSON until they are replaced.
- Integrated evaluation (REST, Gemini 2.5 and earlier): `METRIC_SPEC` is one or more of `pointwiseMetricSpec`, `pairwiseMetricSpec`, `exactMatchSpec`, `bleuSpec`, and `rougeSpec`; `CLOUD_STORAGE_BUCKET` stores the evaluation results. The request with `evaluationConfig` is omitted here.
- Console (Gemini 2.5 and earlier only): the tuned model name can be up to 128 characters.
- Hyperparameters: submit the first job without changing them; defaults are the recommended values from benchmarking. Epochs are adjusted automatically to the dataset size. Raise the learning rate multiplier to converge faster, lower it to avoid overfitting.
- For `serviceAccount`, the Discovery document (`aiplatform.v1`, `TuningJob`) says "Users starting the pipeline must have the `iam.serviceAccounts.actAs` permission on this service account."
- Corrected from the official docs: the Python sample tunes `gemini-3.5-flash` with `evaluation_config` (a `FLUENCY` `Metric`, results under `output_gcs_uri`, a line the source leaves commented out), but the source offers `evaluationConfig` "For Gemini 2.5 and earlier models" in `us-central1`, and the supervised tuning page lists its supported models as `gemini-2.5-pro`, `gemini-2.5-flash`, and `gemini-2.5-flash-lite`; the example omits it. The model versions page lists those models' retirement date as October 20, 2026 (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21), so this page shows no job with integrated evaluation.
- As written in the source, the Python sample loops while `tuning_job.state` is `JOB_STATE_PENDING` or `JOB_STATE_RUNNING` and then reads `tuning_job.tuned_model`; it does not branch on the final state. Adapted from the official docs: the loop stops after `MAX_WAIT_SECONDS` (24 hours, not from the docs; the job keeps running), and the sample exits unless the state is `JOB_STATE_SUCCEEDED` and `tuned_model`, `tuned_model.model` and `tuned_model.endpoint` are set (all `Optional` in google-genai 3.6.1). The loop also waits on `JOB_STATE_QUEUED` ("The job has been just created or resumed and processing has not yet begun."), `JOB_STATE_CANCELLING`, `JOB_STATE_PAUSED` and `JOB_STATE_UPDATING`, the non-terminal values of `TuningJob.state` in Discovery `aiplatform.v1`; a timeout exits with "still ...". No `get` starts after the deadline; its `http_options.timeout` is the time remaining right before the call (after the state is printed), in milliseconds (google-genai 3.6.1 `HttpOptions.timeout`: "Timeout for the request in milliseconds."), passed to the HTTP client as `timeout` (`_api_client.py`); httpx applies it per operation ("5s timeout on all operations", httpx 0.28.1 `Timeout`), so a `get` can return after the deadline, and its state is used as is. A `get` that runs past its timeout raises the HTTP client's timeout error instead of exiting with "still ..." (with no client `retry_options` the SDK makes one attempt, `_api_client.py`).
- For thinking models the source recommends the thinking level `MINIMAL` (Gemini 3 and later) or a thinking budget of `0` ("for Gemini 2.5 and earlier models") on tuned tasks. Set `0` only for Gemini 2.5 Flash and Flash-Lite: the thinking page says "You can't turn off thinking for Gemini 2.5 Pro." and lists 128 as its minimum budget.
- Console create / list / details / cancel / test / metrics are available for Gemini 2.5 and earlier only. The source also shows Console, PowerShell, Colab Enterprise side-panel steps, the 2.5-and-earlier REST list / get / cancel / generateContent / delete variants (regional host `https://REGION-aiplatform.googleapis.com`), and the REST request with `evaluationConfig`; they are omitted here.
- Agent Platform was formerly Vertex AI; the SDK shown is the Google Gen AI SDK (`google-genai`) with the Agent Platform endpoint and ADC. API keys of Google AI Studio belong to the `google-gemini-api` skill.
- Source inconsistency: the Python sample output shows `us-central1` resource names (model, endpoint, experiment, checkpoints), although the example sets `GOOGLE_CLOUD_LOCATION=us`; the output is kept as in the source. The source says the tuning job region "is also the default region for where the tuned model is uploaded".
- The model versions page lists May 19, 2027 or later as the retirement date of `gemini-3.5-flash` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21); the supervised tuning page lists it as supported, in `us` and `eu` only ([supervised-tuning.md](./supervised-tuning.md)).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/supervised-tuning/use (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Role scope (not in the official docs): for the `SERVICE_ACCOUNT` row, the source grants `roles/iam.serviceAccountTokenCreator` "to the customer-managed Service Account", that is, on that service account, with the Tuning Service Agent as the member (the IAM roles reference lists "Service Account" under "Lowest-level resources where you can grant this role" for this role). Not in the official docs: with gcloud 593.0.0 that grant is `gcloud iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-vertex-tune.iam.gserviceaccount.com --role=roles/iam.serviceAccountTokenCreator --condition=None`, a command that "adds an IAM policy binding to a service account resource" (its help is in the gcp-foundation skill, `gcloud iam service-accounts add-iam-policy-binding`). The member is the "Vertex AI Secure Fine Tuning Service Agent", `service-PROJECT_NUMBER@gcp-sa-vertex-tune.iam.gserviceaccount.com` (https://docs.cloud.google.com/iam/docs/service-agents, retrieved 2026-11-24), with `PROJECT_NUMBER` of the project that runs the tuning job. `--condition=None` is there because gcloud stops in non-interactive mode when the policy has conditional bindings and no condition is given ("Run the command again with `--condition=None`", `googlecloudsdk/command_lib/iam/iam_util.py`, read, not run).
- Corrected from the official docs: the `SERVICE_ACCOUNT` row leaves out the source's sentence "If you plan to use a customer-managed Service Account, you must grant the `roles/aiplatform.tuningServiceAgent` role to the service account.", and its next sentence, "Also grant the ...", is written as "If you plan to use a customer-managed Service Account, grant the ...".
- Source inconsistency: the access control page says of this role "Do not grant service agent roles to any principals except service agents." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control, retrieved 2026-11-21). Neither page states which permissions a customer-managed service account needs instead; confirm that with the official pages before using one.
- Adapted from the official docs: the REST example sends the token only to `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com` (exactly `us` or `eu`; https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24). Any other value, `global` included, stops the example. The source uses `us` or `eu` for Gemini 3 and later and a region for Gemini 2.5 and earlier.
- Adapted from the official docs: the source's `curl` examples put the body in an ANSI-C quoted `$'...'` string; here `TRAINING_DATASET_URI` and `VALIDATION_DATASET_URI` are read from files in `RUN_DIR` as data by `jq -n --rawfile` (jq 1.6 or later), so they are in no process argument, and an empty or missing training file stops the command. The source marks `VALIDATION_DATASET_URI` Optional, but its examples send a validation dataset, and [prepare-data.md](./prepare-data.md)'s source says "We strongly recommend that you provide a validation dataset." Not in the official docs: each run sets `VALIDATION` (`none` omits `validationDatasetUri`; `file` reads `validation-dataset-uri.txt`, and a missing or empty file, or one that fails the shape check, stops the command). Not in the official docs: the shape check (`gs://`, a non-empty bucket part, `/`, a non-empty object name, no ASCII whitespace or NUL, no second `gs://`) rejects values such as `gs://bucket`, `gs://bucket/`, `gs:///x`, `gs://b/ x` and several lines before anything is sent; it does not check the bucket naming rules (it accepts `gs://bad:bucket/train.jsonl`) or that the bucket or object exists. Not in the official docs: each file's value is read once, by `--rawfile` (at most 1 MiB + 1 byte, as one string; `none` reads `/dev/null`, not the validation file); `uri_check` stops on more than 1 MiB, removes trailing newlines, applies the shape check and stops (`error`, non-zero exit) unless the value passes, and the checked value is the one in the body, so a file changed after that read cannot change what is sent. It rejects NUL (code point 0), ASCII whitespace (tab, newline, vertical tab, form feed, carriage return, space) and U+FFFD, which jq puts in place of bytes that are not valid UTF-8 (a file `gs://b/<0xFF>.jsonl` reads as `gs://b/\ufffd.jsonl`), so it cannot tell them from a U+FFFD in the file and rejects both. The Python example decodes strictly, so it accepts a U+FFFD that is in the file; only this example cannot be used for such an object name. Measured with jq 1.7.1 only (macOS `/usr/bin/jq`): a NUL byte reaches the check as code point 0 and invalid bytes as U+FFFD; other jq versions are untested. `uri_check` uses no regular expressions. The check follows this page's "Cloud Storage URI"; Discovery `aiplatform.v1` also accepts a Multimodal Dataset resource name, which this example does not.
- Adapted from the official docs: the Python sample sets `gcs_uri` to `gs://cloud-samples-data/ai-platform/generative_ai/gemini/text/sft_train_data.jsonl` and `sft_validation_data.jsonl`, the source's sample data. The example reads, in `RUN_DIR`, the training URI from `training-dataset-uri.txt` and, with `VALIDATION = "file"`, the validation URI from `validation-dataset-uri.txt` (the same files and rule as the REST example, read once in binary, at most 1 MiB + 1 byte (over 1 MiB raises `SystemExit`, a local guard, not an API limit), decoded as UTF-8 whatever the default encoding is, trailing newlines removed; a carriage return is kept, which the check rejects as in the shell), and raises `SystemExit` before `client.tunings.tune` on an unset or empty `RUN_DIR`, a file that cannot be read or is not valid UTF-8 (`OSError` and `UnicodeDecodeError`, with the file name), a value that fails the shape check of the REST example (with the same ASCII whitespace: space, tab, newline, carriage return, vertical tab and form feed; a U+FFFD in valid UTF-8 is accepted), or a `VALIDATION` other than `none` or `file`; a NUL byte (`\x00`) is rejected too, as in the shell.
- Adapted from the official docs: while waiting, the Python sample prints only `tuning_job.state`; here `print(tuning_job.name, flush=True)` follows `client.tunings.tune`, so the job's resource name (`projects/.../locations/.../tuningJobs/...`) is shown, and written out even when standard output is a pipe or file, before the first `get`. If a `get` raises (for example a network error or its HTTP timeout), the job may keep running: get or cancel it with that name ([manage-tuning-jobs.md](./manage-tuning-jobs.md): `cancel_tuning_job(tuning_job_name)` takes the full name, the REST examples its last segment as `TUNING_JOB_ID`) instead of running the sample again, which creates another job. With `none`, `validation_dataset` is `None` (`CreateTuningJobConfig.validation_dataset` is `Optional[TuningValidationDataset]`, default `None`, google-genai 3.6.1).
- Adapted from the official docs: the source runs `pip install --upgrade google-genai`; the example pins 3.6.1, the version checked for this page.
- Adapted from the official docs: the REST examples stop before the token unless `PROJECT_ID` is lowercase letters, digits and `-`, so a `/`, `?` or `#` in it cannot change the request path.

## Related

- [manage-tuning-jobs.md](./manage-tuning-jobs.md)
- [supervised-tuning.md](./supervised-tuning.md)
- [prepare-data.md](./prepare-data.md)
- [tuning.md](./tuning.md)

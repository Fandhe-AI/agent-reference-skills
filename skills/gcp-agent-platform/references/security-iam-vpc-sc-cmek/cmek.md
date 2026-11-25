---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek
---

# Customer-managed encryption keys (CMEK) for Agent Platform

By default Agent Platform encrypts customer content at rest with Google default encryption. With CMEK you control the Cloud KMS keys (protection level, location, rotation schedule, usage and access permissions) that protect Agent Platform resources. This page lists the CMEK-supported resources, how to grant the Agent Platform service agent access to a key, how to create resources with `encryptionSpec`, and how to use serving profiles for resourceless APIs (Gemini Live API and the Interactions API).

## Signature / Usage

### Grant the Agent Platform service agent access to the key

Agent Platform runs operations through the Google-managed service agent `service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com` (named `Agent Platform Service Agent`). Grant it encrypt and decrypt on your key.

```bash
gcloud kms keys add-iam-policy-binding KEY_NAME \
  --keyring=KEY_RING_NAME \
  --location=REGION \
  --project=KMS_PROJECT_ID \
  --member=serviceAccount:service-AI_PLATFORM_PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com \
  --role=roles/cloudkms.cryptoKeyEncrypterDecrypter
```

### Create a resource with a key

When you create a supported resource through REST, add an `encryptionSpec` object to the request and set `encryptionSpec.kmsKeyName` to your key resource (`projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME`). Client libraries use the `EncryptionSpec` (Java), `encryptionSpec` (Node.js) or `encryption_spec` (Python) parameter.

### Create a serving profile (resourceless APIs)

REST requests go to `https://aiplatform.LOCATION.rep.googleapis.com`; `LOCATION` is the multi-region `us` or `eu` and also the location of the key; the source allows `v1` and `v1beta1`. The `displayName`, `scope` (`GEMINI_LIVE` or `INTERACTIONS_API`) and `cmekConfig.encryptionSpec.kmsKeyName` fields are required. A serving profile changes encryption for the whole project, location and scope, not for one user or request (Caution in Notes); try it in a disposable project first.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). A `case` check picks the API host and stops unless `LOCATION` is `us` or `eu` (Notes). `API_VERSION` is `v1`. `KMS_KEY_RESOURCE_NAME` is the key's full name, `projects/PROJECT/locations/LOCATION/keyRings/RING/cryptoKeys/KEY` in the source.

```bash
PROJECT=PROJECT
LOCATION=LOCATION
( set +x; set +a; unset TOKEN API_HOST
case "${LOCATION}" in
  us) API_HOST="aiplatform.us.rep.googleapis.com" ;;
  eu) API_HOST="aiplatform.eu.rep.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  "https://${API_HOST}/v1/projects/${PROJECT}/locations/${LOCATION}/servingProfiles?servingProfileId=SERVING_PROFILE_ID" \
  -d '{
    "displayName": "My CMEK serving profile",
    "description": "CMEK for Gemini Live",
    "scope": "GEMINI_LIVE",
    "cmekConfig": {
      "encryptionSpec": {
        "kmsKeyName": "KMS_KEY_RESOURCE_NAME"
      }
    }
  }' )
```

Create returns a long-running operation. Poll `GET https://aiplatform.LOCATION.rep.googleapis.com/v1/OPERATION_NAME` until the response contains `"done": true` and check that it has no `error`; wait for it to finish before you get, update or delete the serving profile.

### Confirm a serving profile

The command gets one profile. The source's list request is the same with `servingProfiles?pageSize=50` instead of `servingProfiles/SERVING_PROFILE_ID`.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). A `case` check picks the API host and stops unless `LOCATION` is `us` or `eu` (Notes). `API_VERSION` is `v1`.

```bash
PROJECT=PROJECT
LOCATION=LOCATION
( set +x; set +a; unset TOKEN API_HOST
case "${LOCATION}" in
  us) API_HOST="aiplatform.us.rep.googleapis.com" ;;
  eu) API_HOST="aiplatform.eu.rep.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  "https://${API_HOST}/v1/projects/${PROJECT}/locations/${LOCATION}/servingProfiles/SERVING_PROFILE_ID" )
```

### Update or delete a serving profile

`PATCH .../servingProfiles/SERVING_PROFILE_ID?updateMask=displayName,description` with `{"displayName": "Renamed profile", "description": "Updated description"}` returns the updated profile. Only `displayName` and `description` can be updated; the key and scope are immutable. `updateMask` is optional (if omitted, all populated mutable fields are updated).

`DELETE .../servingProfiles/SERVING_PROFILE_ID` disables CMEK for the scope: new data is then encrypted with Google-managed encryption; data already encrypted with your key remains protected until it reaches its TTL or is wiped, according to the API's retention policy. It affects every user and workload of that API in the project and location, so this page shows no command for it (not in the official docs).

## Options / Props

### Current CMEK-supported resources

| Resource | Material encrypted | Documentation links |
|---|---|---|
| [Dataset](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets) | - All user imported data (for example, text content) for `DataItems` and `Annotations`. - User created content such as `AnnotationSpecs`, `ColumnSpecs`. | - [Create a dataset for training classification and regression models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/create-dataset) - [Create a dataset for training forecast models](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/create-dataset) |
| [Model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.models) | - Uploaded model files. - Evaluation results of the trained model. | - [Train a classification or regression model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/train-model) - [Train a forecast model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model) - [Train an AutoML Edge model using the Google Cloud console](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-console) - [Train an AutoML Edge model using the Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-api) - [Creating training pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline) - [Importing models to Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model) |
| [Endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.endpoints) | - All model files used for the model deployment under the endpoint. This does *not* include any in-memory data, but the model will be auto-undeployed if the key is disabled. | - [Deploying a model using the Google Cloud console](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console) - [Deploying a model using the Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api) |
| [CustomJob](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.customJobs) | - The copy of your code on the VMs used to run the operation. - Any data that gets loaded by your code. - Any temporary data that gets saved to the local disk by your code. | - [Creating custom training jobs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-custom-job) - [Creating training pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline) |
| [HyperparameterTuningJob](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.hyperparameterTuningJobs) | - The copy of your code on the VMs used to run the operation. - Any data that gets loaded by your code. - Any temporary data that gets saved to the local disk by your code. | - [Using hyperparameter tuning](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning) |
| [TrainingPipeline](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines) | - The copy of your code on the VMs used to run the operation. - Any data that gets loaded by your code. - Any temporary data that gets saved to the local disk by your code. - AutoML-trained models. | - [Train a classification or regression model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/train-model) - [Train a forecast model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/train-model) - [Train an AutoML Edge model using the Google Cloud console](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-console) - [Train an AutoML Edge model using the Agent Platform API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-edge-api) - [Creating training pipelines](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/create-training-pipeline) |
| [BatchPredictionJob](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.batchPredictionJobs) (excludes AutoML image batchPrediction) | - Any temporary files (for example, model files, logs, VM disks) used in the job to proceed the batch prediction job. - If the written results of the BatchPrediction are stored in the user provided destination, it will respect the encryption config of its default value. Otherwise, it will also be encrypted with CMEK. | - [Get batch predictions and explanations for a classification or regression model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-batch-predictions) - [Get predictions for a forecast model](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/get-predictions) |
| [ModelDeploymentMonitoringJob](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.modelDeploymentMonitoringJobs) | - Any temporary files (for example, training dataset files, logs, VM disks) used in the job to process the model deployment monitoring job. - Any data used for detection monitoring anomalies. - If the key is disabled, the model deployment monitoring job will be paused. | - [Setting up model monitoring](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview) |
| [PipelineJob](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.pipelineJobs) | - The pipeline job and all of its sub-resources. | - [Running a pipeline](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/run-pipeline) |
| [MetadataStore](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.metadataStores) | - All content in the metadata store. | - [Configuring your project's metadata store](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/ml-metadata/configure) |
| [TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.tensorboards) | - All data from the uploaded TensorBoard logs including scalars, histograms, graph defs, images, and text. | - [Using Vertex AI TensorBoard](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-introduction) |
| [Featurestore](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.featurestores) | - The featurestore and all content in the featurestore. | - [Create an online store that uses a CMEK](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/create-onlinestore#create_fos_bigtable_cmek) |
| [Index](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.indexes) | - All data files used for Vector Search indexes stored in Cloud Storage, Pub/Sub, and internal storage. Index and IndexEndpoint must be created with the same key. | - [Manage indexes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/create-manage-index) |
| [IndexEndpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.indexEndpoints) | - All data files used for Vector Search indexes stored in Cloud Storage, Pub/Sub, and internal storage. Index and IndexEndpoint must be created with the same key. | - [Deploy and manage public endpoints](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-public) - [Deploy and manage index endpoints in a VPC network](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/deploy-index-vpc) - [Vector Search Private Service Connect](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/private-service-connect) |
| [Colab Enterprise runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.notebookRuntimes) | - The boot disk and data disks of the runtime's VM | - [Use Customer-managed encryption keys (CMEK) in Colab Enterprise](https://docs.cloud.google.com/colab/docs/cmek) |
| Colab Enterprise notebook | - The notebook file and its comments | - [Use Customer-managed encryption keys (CMEK) in Colab Enterprise](https://docs.cloud.google.com/colab/docs/cmek) |
| [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines) | - The copy of your agent source files, including code, scripts, and any dependency files - The container images built from your agent source files - The running instances deployed from your agent container images | - [Agent Runtime overview](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/overview) |
| [Agent Platform sandboxes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.reasoningEngines.sandboxEnvironments) | - Memory checkpoint states and disk storage of running sandbox instances - Custom container overlays and environment configurations - Saved sandbox snapshots and templates | - [Configure Customer-managed encryption keys (CMEK) for sandboxes](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox/configure-cmek) - [Sandboxes overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/sandbox) |
| `ServingProfile` (`us` / `eu` only) | - Data stored at rest by resourceless (request-based) APIs---for example, Gemini Live API session-resumption data and Interactions API stored interactions. | - [Use CMEK with resourceless APIs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek#serving-profiles) |

### Serving profile request fields

| Name | Type | Default | Description |
|---|---|---|---|
| `scope` | string | — | The resourceless API that the serving profile applies to. Supported values are `GEMINI_LIVE` and `INTERACTIONS_API`. |
| `cmekConfig.encryptionSpec.kmsKeyName` | string | — | The Cloud KMS key; must match `projects/*/locations/*/keyRings/*/cryptoKeys/*`. |

## Notes

- Current CMEK-supported resources: CMEK support for Preview features is in Preview status as well.
- Serving profile request values:
  - `LOCATION`: the multi-region, `us` or `eu`
  - `PROJECT`: your project ID or number
  - `API_VERSION`: `v1` or `v1beta1` (`v1` in the examples)
  - `SERVING_PROFILE_ID`: 1-63 characters---lowercase letters, digits, and hyphens; it must start with a letter and end with a letter or digit. This value becomes the last component of the resource name.
- Tuning: see the Tuning rows in [security-controls.md](./security-controls.md). Source inconsistency: this page's source lists only `BERT`, `T5` and `image-generation (GPU)` for Generative AI tuning pipelines, which doesn't match that table.
- Not supported:
  - AutoML image model batch prediction (`BatchPredictionJob`)
  - TPU tuning
  - Agent Platform Memory Bank or Agent Platform Sessions configured to use the global endpoint
  - Serving profile CMEK for resourceless APIs outside Gemini Live API and the Interactions API, or outside the `us` and `eu` multi-regions (the global region isn't supported)
- What CMEK encrypts: for training jobs (AutoML or custom) the key encrypts boot-disk data on Agent Platform VMs (code copy, loaded data, temporary data, AutoML-trained models, media files in media datasets). In general it does not encrypt metadata such as a job's name and region or a dataset display name; metadata is always encrypted with Google default encryption. Data labeling: input files, temporary discussion and output are CMEK-encrypted; annotation spec display names are not. For agents, CMEK encrypts all source files used for agent development, container images and deployed instances.
- Cloud EKM: when an external key is unavailable, Agent Platform rejects requests for resources encrypted with it, and there can be a delay of up to 10 minutes before you can access the resource once the key is available again.
- CMEK for Agent Platform does not automatically configure CMEK for other products used with it (Cloud Storage buckets for training data, code and exported model artifacts, Artifact Registry container images, Cloud Logging logs); configure those separately. Colab Enterprise and Agent Platform Workbench instances have their own CMEK pages.
- Memory Bank / Sessions with the global endpoint are not supported because Cloud KMS requires keys to reside within a fixed geographic data residency boundary and the global region has none.
- Key ring location: use a region that supports Agent Platform operations; training only supports CMEK when the resource and key use the same region. Do not use a dual-regional, multi-regional or global key ring location. This does not apply to serving profile CMEK, which requires a key in the `us` or `eu` multi-region.
- Recommended setup uses two projects (a Cloud KMS project and an Agent Platform project) for separation of duties; a single project also works.
- Resourceless APIs: Gemini Live API stores session-resumption data for up to 24 hours and the Interactions API stores stateful interaction data for up to 7 days. A serving profile links a Cloud KMS key to a project, location and API scope; request format doesn't change. If no serving profile exists, Google-managed encryption is used. Data stored before the profile was created isn't re-encrypted.
- Caution (source): "A serving profile applies to an entire project, location, and API scope---not to an individual user or request. An Agent Platform user can create, update, or delete a serving profile, or disable or revoke its Cloud KMS key, and any such change affects all users and workloads that use that API in the project." Not in the official docs: the `servingProfiles` requests change the serving profile only (permissions: next items); disabling a key version needs `cloudkms.cryptoKeyVersions.update` on the key or a parent resource (https://docs.cloud.google.com/kms/docs/enable-disable), and removing access on the key needs `cloudkms.cryptoKeys.setIamPolicy` on it (https://docs.cloud.google.com/iam/docs/roles-permissions/cloudkms, both retrieved 2026-11-25), and the key may be in another project. Try create, update, delete and key revocation in a disposable project first.
- Source inconsistency: the source gives `GEMINI_LIVE` and `INTERACTIONS_API` as the supported `scope` values; the Discovery enum (`aiplatform.v1`, `ServingProfile.scope`) also has `RESPONSE_API` and `VOICES_API`.
- Serving profile prerequisites: enable the Cloud KMS API and the Agent Platform API; key in `us` or `eu` multi-region; grant the service agent `roles/cloudkms.cryptoKeyEncrypterDecrypter` on the key (as in the `gcloud kms keys add-iam-policy-binding` example). The source: "Make sure you have the IAM permissions to manage serving profiles (`aiplatform.servingProfiles.create`, `get`, `list`, `update`, and `delete`)." It doesn't say which operation needs which permission, and the IAM roles-permissions page for `aiplatform` (retrieved 2026-11-14) doesn't list them, so a per-operation mapping is not confirmed.
- Deleting a serving profile reserves its `servingProfileId` for 30 days; within 30 days you can restore it by creating a profile with the same `servingProfileId`, `scope` and key (the original key must still be enabled and the service agent must still have access). To use a different key or scope in that period, use a different `servingProfileId`; until that profile exists, new data for the scope uses Google-managed encryption (not in the official docs for this step).
- Key revocation: if you disable the key or remove the service agent's access, Agent Platform can no longer encrypt or decrypt the scope's persistent data, and requests that need protected data fail with a `FAILED_PRECONDITION` error indicating the key is unavailable. Re-enable the key or restore the IAM grant to resume access.
- Pricing: no additional charge for serving profiles; standard Cloud KMS key operation rates apply.
- Troubleshooting: creation fails or is stuck, confirm the service agent role, that the key is enabled and in `us` or `eu` (not global); inference not using CMEK, confirm a serving profile exists for the matching project, location and scope; `FAILED_PRECONDITION`, the key was disabled or access revoked.
- Omitted from the source: the Console steps, the dataset `encryptionSpec` request body (written with unquoted placeholders, so it is not valid JSON) and the Java, Node.js and Python links. The CMEK-supported resources table is copied from the source, including its documentation links (Corrected from the official docs: the `IndexEndpoint` link pointed to `projects.locations.indexes`). Cloud KMS, EKM and key management in general belong to the `gcp-security` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Adapted from the official docs: the `case` check sends the token only to `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`; any other `LOCATION` stops the example before the token is read. The source also shows the list, update and delete requests as `curl` commands.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Not in the official docs: if the key's policy has conditional bindings, gcloud 593.0.0 (`iam_util.py`) asks for a condition, and stops in non-interactive mode; then check the existing conditions and pass the condition you need with `--condition` (`None` adds an unconditional grant).
- Not in the official docs: the REST examples use the active gcloud CLI account (`gcloud auth list`), not Application Default Credentials; it needs the required permissions on the project.

## Related

- [access-control.md](./access-control.md)
- [vpc-service-controls.md](./vpc-service-controls.md)
- [zero-data-retention.md](./zero-data-retention.md)
- [security-controls.md](./security-controls.md)

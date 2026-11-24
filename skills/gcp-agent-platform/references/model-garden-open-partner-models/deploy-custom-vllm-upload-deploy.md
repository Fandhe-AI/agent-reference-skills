---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-custom-vllm
---

# Upload and Deploy a Custom vLLM Model

After building a custom vLLM container image ([deploy-custom-vllm.md](./deploy-custom-vllm.md)), upload the model to Model Registry, create an endpoint, deploy the model, and verify it with a Raw Inference Request (`raw_predict`). The examples load Llama 3.2 3B weights from a dedicated Cloud Storage bucket, so no Hugging Face token is stored on the model (Notes).

## Signature / Usage

### Load models from Cloud Storage

Put the weights in a dedicated bucket first: the official Cloud Storage notebook downloads them from Hugging Face with `git clone` and copies them with `gcloud storage cp --recursive` (Notes). The custom container downloads the model from a Cloud Storage location instead of downloading it from Hugging Face. When you use Cloud Storage:

- Set the `model_id` parameter in the `upload_model` function to a Cloud Storage URI, for example, `gs://my-bucket/my-models/llama_3_2_3B`.
- Omit the `HF_TOKEN` variable from `env_vars` when you call `upload_model`.
- When you call `model.deploy`, specify a `service_account` that has permissions to read from the Cloud Storage bucket.

Create the service account and grant it read access on that bucket only (`BUCKET_NAME` is the bucket in `model_id`).

Adapted (not in the official docs): added `--project=PROJECT_ID`, grants `roles/storage.objectViewer` on the bucket instead of the whole project, added `--condition=None`, and chained the grant with `&&`, without the source's comment line between the commands (Notes).

```bash
gcloud iam service-accounts create SERVICE_ACCOUNT_NAME \
    --display-name="Agent Platform Endpoint Service Account" \
    --project=PROJECT_ID &&
gcloud storage buckets add-iam-policy-binding gs://BUCKET_NAME \
    --member="serviceAccount:SERVICE_ACCOUNT_EMAIL" \
    --role="roles/storage.objectViewer" \
    --condition=None
```

When you deploy, pass the service account email to the `deploy` method: `service_account=SERVICE_ACCOUNT_EMAIL`.

Adapted (not in the official docs): interpolates `SERVICE_ACCOUNT_NAME`, as the official notebook does (Notes). `SERVICE_ACCOUNT_EMAIL` in the commands above is this same value.

```python
SERVICE_ACCOUNT_NAME = "vertexai-endpoint-sa"
SERVICE_ACCOUNT_EMAIL = f"{SERVICE_ACCOUNT_NAME}@PROJECT_ID.iam.gserviceaccount.com"
```

### Upload to Model Registry and deploy

Adapted (not in the official docs): registers the image by digest, read from your build's own tag so a concurrent build cannot change it (Notes). Replace `PUSHED_IMAGE_DIGEST` with the whole output (`sha256:...`) of `gcloud artifacts docker images describe LOCATION-docker.pkg.dev/PROJECT_ID/DOCKER_REPOSITORY/vllm-DEVICE_TYPE:BUILD_ID --format='value(image_summary.digest)'`, where `DEVICE_TYPE` is the build's `gpu`, `tpu` or `cpu` and `BUILD_ID` is the `ID` that `gcloud builds submit` prints.

```python
DOCKER_URI = f"LOCATION-docker.pkg.dev/PROJECT_ID/DOCKER_REPOSITORY/vllm-DEVICE_TYPE@PUSHED_IMAGE_DIGEST"
```

Adapted (not in the official docs): `model_id` is a Cloud Storage URI and the Hugging Face token variable is removed, because the official sample's token would be stored on the model (Notes). Use the `BUCKET_NAME` of the grant above, with no trailing slash.

```python
model_name = "gpu-llama3_2_3B-serve-vllm"
model_id = "gs://BUCKET_NAME/my-models/llama_3_2_3B"
machine_type = "g2-standard-8"
accelerator_type = "NVIDIA_L4"
accelerator_count = 1
```

Adapted (not in the official docs): the functions take no token and `HF_TOKEN` is removed from `env_vars`; the TPU and CPU functions then pass no environment variables, as the official Cloud Storage notebook does; `aiplatform.init` names the project and region on this page (Notes). Replace `IMAGE_LD_LIBRARY_PATH` with the image's own `LD_LIBRARY_PATH` (its `Env` in `docker image inspect`), or use just `/usr/local/nvidia/lib64` if the image sets none; the value is set as-is, not expanded (Notes).

```python
from google.cloud import aiplatform

aiplatform.init(project="PROJECT_ID", location="LOCATION")

def upload_model_gpu(model_name, model_id, accelerator_count, docker_uri):
    vllm_args = [
        "python3", "-m", "vllm.entrypoints.openai.api_server",
        "--host=0.0.0.0", "--port=8080", f"--model={model_id}",
        "--max-model-len=2048", "--gpu-memory-utilization=0.9",
        "--enable-prefix-caching", f"--tensor-parallel-size={accelerator_count}",
    ]
    env_vars = {
        "LD_LIBRARY_PATH": "IMAGE_LD_LIBRARY_PATH:/usr/local/nvidia/lib64",
    }
    model = aiplatform.Model.upload(
        display_name=model_name,
        serving_container_image_uri=docker_uri,
        serving_container_args=vllm_args,
        serving_container_ports=[8080],
        serving_container_predict_route="/v1/completions",
        serving_container_health_route="/health",
        serving_container_environment_variables=env_vars,
        serving_container_shared_memory_size_mb=(16 * 1024),  # 16 GB
        serving_container_deployment_timeout=1800,
    )
    return model

def upload_model_tpu(model_name, model_id, tpu_count, docker_uri):
    vllm_args = [
        "python3", "-m", "vllm.entrypoints.openai.api_server",
        "--host=0.0.0.0", "--port=8080", f"--model={model_id}",
        "--max-model-len=2048", "--enable-prefix-caching",
        f"--tensor-parallel-size={tpu_count}",
    ]
    model = aiplatform.Model.upload(
        display_name=model_name,
        serving_container_image_uri=docker_uri,
        serving_container_args=vllm_args,
        serving_container_ports=[8080],
        serving_container_predict_route="/v1/completions",
        serving_container_health_route="/health",
        serving_container_shared_memory_size_mb=(16 * 1024),  # 16 GB
        serving_container_deployment_timeout=1800,
    )
    return model

def upload_model_cpu(model_name, model_id, docker_uri):
    vllm_args = [
        "python3", "-m", "vllm.entrypoints.openai.api_server",
        "--host=0.0.0.0", "--port=8080", f"--model={model_id}",
        "--max-model-len=2048",
    ]
    model = aiplatform.Model.upload(
        display_name=model_name,
        serving_container_image_uri=docker_uri,
        serving_container_args=vllm_args,
        serving_container_ports=[8080],
        serving_container_predict_route="/v1/completions",
        serving_container_health_route="/health",
        serving_container_shared_memory_size_mb=(16 * 1024),  # 16 GB
        serving_container_deployment_timeout=1800,
    )
    return model

# Example for GPU:
vertexai_model = upload_model_gpu(model_name, model_id, accelerator_count, DOCKER_URI)
```

Adapted (not in the official docs): interpolates `model_name`, as the official notebook does (Notes).

```python
endpoint = aiplatform.Endpoint.create(display_name=f"{model_name}-endpoint")
```

Use this call only on the new, empty `endpoint` created above: `traffic_percentage=100` leaves any model already deployed there with no traffic (Notes).

Whoever runs this deployment needs `iam.serviceAccounts.actAs` on `SERVICE_ACCOUNT_EMAIL`; the Service Account User role (`roles/iam.serviceAccountUser`) includes it (Notes).

Adapted (not in the official docs): added `service_account=SERVICE_ACCOUNT_EMAIL`, so the container can read the weights from the bucket (Notes).

```python
# Example for GPU:
vertexai_model.deploy(
    endpoint=endpoint,
    deployed_model_display_name=model_name,
    machine_type=machine_type,
    accelerator_type=accelerator_type,
    accelerator_count=accelerator_count,
    traffic_percentage=100,
    deploy_request_timeout=1800,
    service_account=SERVICE_ACCOUNT_EMAIL,
    min_replica_count=1,
    max_replica_count=4,
    autoscaling_target_accelerator_duty_cycle=60,
)
```

### Get predictions with `raw_predict`

Adapted (not in the official docs): `assert raw_response.status_code == 200` is `raw_response.raise_for_status()` (Notes).

```python
import json

PROMPT = "Distance of moon from earth is "
request_body = json.dumps(
    {
        "prompt": PROMPT,
        "temperature": 0.0,
    },
)

raw_response = endpoint.raw_predict(
    body=request_body, headers={"Content-Type": "application/json"}
)
raw_response.raise_for_status()
result = json.loads(raw_response.text)

for choice in result["choices"]:
    print(choice)
```

```json
{
  "index": 0,
  "text": "384,400 km. The moon is 1/4 of the earth's",
  "logprobs": null,
  "finish_reason": "length",
  "stop_reason": null,
  "prompt_logprobs": null
}
```

## Notes

- `upload_model_*` varies by device type because of different vLLM arguments and environment variables. Container port `8080`, predict route `/v1/completions`, health route `/health`.
- Model deployment might take 20 to 30 minutes. For TPUs, omit the `accelerator_type` and `accelerator_count` parameters, and use `autoscaling_target_request_count_per_minute=60`. For CPUs, omit the `accelerator_type` and `accelerator_count` parameters, and use `autoscaling_target_cpu_utilization=60`.
- Adapted from the official docs: the official sample sets `hf_token = "your-hugging-face-auth-token"` and `model_id = "meta-llama/Llama-3.2-3B"`, takes `hf_token` in each `upload_model_*` function, and passes it as `HF_TOKEN` in `env_vars`. This page does not, because `serving_container_environment_variables` stores the value on the model in the immutable `containerSpec.env`, where any principal who can read the model (`models.get`) can read it. Every runnable example here uses the source's Cloud Storage path instead: a `gs://` `model_id`, no `HF_TOKEN`, and `service_account` on `deploy`. Gated models need prior access approval on Hugging Face.
- Adapted from the official docs: the Cloud Storage flow follows the official notebook `vertexai_serving_vllm_tpu_gcs_llama3_2_3B.ipynb` (https://github.com/GoogleCloudPlatform/vertex-ai-samples/blob/fb92aa65d6d9563f8243232788a45fdfa663ea20/notebooks/official/prediction/vertexai_serving_vllm/vertexai_serving_vllm_tpu_gcs_llama3_2_3B.ipynb, retrieved 2026-11-24). It downloads the weights from Hugging Face with `git clone`, copies them with `gcloud storage cp --recursive`, calls `Model.upload` without environment variables, and passes `service_account` to `deploy`; its download cells are not reproduced here. Its `cloud-build/entrypoint.sh` (same commit) copies a `--model=gs://...` URI with `gcloud storage cp -r "$gcs_uri/*"` to a local directory, so the URI is a directory with no trailing slash.
- Not in the official docs: in the Discovery documents (`aiplatform.v1`, `v1beta1`), `ModelContainerSpec.env` is `Immutable` and holds plain `EnvVar` name / value pairs; `SecretEnvVar` is used only by `ReasoningEngineSpecDeploymentSpec.secretEnv`. `Model.containerSpec` has no input-only marker, and `models.get` returns `Model`. In google-cloud-aiplatform 2.10.0, `Model.upload` copies `serving_container_environment_variables` into `container_spec.env`, and `Model.container_spec` returns that field. The source gives no Secret Manager path for this container.
- Corrected from the official docs: the source's `SERVICE_ACCOUNT_EMAIL` and `display_name` f-strings have no interpolation; the Cloud Storage notebook has `f"{SERVICE_ACCOUNT_NAME}@{PROJECT_ID}.iam.gserviceaccount.com"` and `f"{model_name}-endpoint"`. Replace `PROJECT_ID` and the `DOCKER_URI` placeholders yourself.
- Adapted from the official docs: the source grants the role on the whole project (`gcloud projects add-iam-policy-binding PROJECT_ID --member="serviceAccount:SERVICE_ACCOUNT_EMAIL" --role="roles/storage.objectViewer"`), which applies to every bucket in the project. The grant here is on the model bucket; the role's lowest-level grant resource is a managed folder (https://docs.cloud.google.com/iam/docs/roles-permissions/storage, retrieved 2026-11-14).
- Deploying creates billable endpoints (accelerators, min replica count 1); try it in a disposable project. Afterward, `endpoint.delete(force=True)` undeploys the model before deleting the endpoint (google-cloud-aiplatform 2.10.0); then delete unused models.
- Uses `google.cloud.aiplatform` (Model Registry and Endpoint classes); this is not the generative AI module of the Vertex AI SDK.
- Not in the official docs: in google-cloud-aiplatform 2.10.0, `_allocate_traffic` gives the new model the whole split when `traffic_percentage=100` and leaves the other deployed models out of it. For an endpoint that already serves a model, pass a lower `traffic_percentage` or a `traffic_split`.
- Adapted from the official docs: added `aiplatform.init(project="PROJECT_ID", location="LOCATION")` (keyword arguments of `init` in google-cloud-aiplatform 2.10.0). The `vertexai.init` call in deploy-custom-vllm.md doesn't carry over to a new Python process, and `Model.upload` / `Endpoint.create` would otherwise use the SDK's default project and location.
- `DeployedModel.serviceAccount` in the Discovery document (`aiplatform.v1`, revision 20261114): "Users deploying the Model must have the `iam.serviceAccounts.actAs` permission on this service account." Role: https://docs.cloud.google.com/iam/docs/roles-permissions/iam.
- Adapted from the official docs: the source's `DOCKER_URI` has no tag or digest, which "defaults to `:latest`"; `@sha256:DIGEST` is the "By digest" `imageUri` format in https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements (retrieved 2026-11-24). The source's `DOCKER_URI` names `vllm-gpu`; the build page pushes `vllm-${_DEVICE_TYPE}`, so the path here uses `DEVICE_TYPE`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-custom-vllm (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: added `--project=PROJECT_ID`, so `service-accounts create` does not use the active gcloud project, and `--condition=None` (gcloud 593.0.0 help: "a binding without a condition is added"). The grant runs only if `service-accounts create` succeeds; to grant an account that already exists, run only the second command. The source's comment line between the commands is removed: in interactive zsh it ended the `&&` chain, and the grant ran after a failed create (measured on stubs).
- Adapted from the official docs: the source sets `$LD_LIBRARY_PATH:/usr/local/nvidia/lib64`, but Discovery `EnvVar.value` expands only `$(VAR_NAME)` references, so that text would replace the image's path with a literal. The image is the base you pick as `REVIEWED_DIGEST`, so no single value can be confirmed from this page (not in the official docs).
- Adapted from the official docs: `python -O` skips `assert`, so the HTTP check is `raise_for_status()` on the `requests.models.Response` that `raw_predict` returns (google-cloud-aiplatform 2.10.0).

## Related

- [deploy-custom-vllm.md](./deploy-custom-vllm.md)
- [deploy-model-garden.md](./deploy-model-garden.md)
- [self-deployed-models.md](./self-deployed-models.md)

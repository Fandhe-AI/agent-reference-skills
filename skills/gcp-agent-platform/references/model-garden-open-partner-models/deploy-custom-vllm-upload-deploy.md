---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-custom-vllm
---

# Upload and Deploy a Custom vLLM Model

After building a custom vLLM container image ([deploy-custom-vllm.md](./deploy-custom-vllm.md)), upload the model to Model Registry, create an endpoint, deploy the model, and verify it with a Raw Inference Request (`raw_predict`). The example uses Llama 3.2 3B from Hugging Face; weights can also be loaded from Cloud Storage.

## Signature / Usage

### Load models from Cloud Storage

Prefer weights already placed in a dedicated bucket: no Hugging Face token is then stored on the model (Notes). The custom container downloads the model from a Cloud Storage location instead of downloading it from Hugging Face. When you use Cloud Storage:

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

### Upload to Model Registry and deploy

```python
DOCKER_URI = f"LOCATION-docker.pkg.dev/PROJECT_ID/DOCKER_REPOSITORY/vllm-gpu"
```

With weights from Hugging Face, the token is passed in `serving_container_environment_variables`, which stores its value on the model in the immutable `containerSpec.env`. Treat it as readable by any principal who can read the model (`models.get`); this field has no Secret Manager reference (Notes).

Adapted (not in the official docs): the Hugging Face token is read from the `HF_TOKEN` environment variable instead of a string literal.

```python
import os

hf_token = os.environ["HF_TOKEN"]
model_name = "gpu-llama3_2_3B-serve-vllm"
model_id = "meta-llama/Llama-3.2-3B"
machine_type = "g2-standard-8"
accelerator_type = "NVIDIA_L4"
accelerator_count = 1
```

For Cloud Storage weights, remove `HF_TOKEN` from `env_vars`, and remove `hf_token` from the variables above, the functions, and the call.

```python
from google.cloud import aiplatform

def upload_model_gpu(model_name, model_id, hf_token, accelerator_count, docker_uri):
    vllm_args = [
        "python3", "-m", "vllm.entrypoints.openai.api_server",
        "--host=0.0.0.0", "--port=8080", f"--model={model_id}",
        "--max-model-len=2048", "--gpu-memory-utilization=0.9",
        "--enable-prefix-caching", f"--tensor-parallel-size={accelerator_count}",
    ]
    env_vars = {
        "HF_TOKEN": hf_token,
        "LD_LIBRARY_PATH": "$LD_LIBRARY_PATH:/usr/local/nvidia/lib64",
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

def upload_model_tpu(model_name, model_id, hf_token, tpu_count, docker_uri):
    vllm_args = [
        "python3", "-m", "vllm.entrypoints.openai.api_server",
        "--host=0.0.0.0", "--port=8080", f"--model={model_id}",
        "--max-model-len=2048", "--enable-prefix-caching",
        f"--tensor-parallel-size={tpu_count}",
    ]
    env_vars = {"HF_TOKEN": hf_token}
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

def upload_model_cpu(model_name, model_id, hf_token, docker_uri):
    vllm_args = [
        "python3", "-m", "vllm.entrypoints.openai.api_server",
        "--host=0.0.0.0", "--port=8080", f"--model={model_id}",
        "--max-model-len=2048",
    ]
    env_vars = {"HF_TOKEN": hf_token}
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

# Example for GPU:
vertexai_model = upload_model_gpu(model_name, model_id, hf_token, accelerator_count, DOCKER_URI)
```

```python
endpoint = aiplatform.Endpoint.create(display_name=f"model_name-endpoint")
```

Use this call only on the new, empty `endpoint` created above: `traffic_percentage=100` leaves any model already deployed there with no traffic (Notes). With Cloud Storage weights, also pass `service_account=SERVICE_ACCOUNT_EMAIL`.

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
    min_replica_count=1,
    max_replica_count=4,
    autoscaling_target_accelerator_duty_cycle=60,
)
```

### Get predictions with `raw_predict`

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
assert raw_response.status_code == 200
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
- Corrected from the official docs: the Hugging Face token was written as `hf_token = "your-hugging-face-auth-token"`, an inline credential literal; it is read from the environment here. The token is still passed to the container as the `HF_TOKEN` environment variable, as in the source. Gated models need prior access approval on Hugging Face.
- Not in the official docs: in the Discovery documents (`aiplatform.v1`, `v1beta1`), `ModelContainerSpec.env` is `Immutable` and holds plain `EnvVar` name / value pairs; `SecretEnvVar` is used only by `ReasoningEngineSpecDeploymentSpec.secretEnv`. `Model.containerSpec` has no input-only marker, and `models.get` returns `Model`. In google-cloud-aiplatform 2.10.0, `Model.upload` copies `serving_container_environment_variables` into `container_spec.env`, and `Model.container_spec` returns that field. The source gives no Secret Manager path for this container.
- Suspected source quirks left verbatim (no verification source settles them): `DOCKER_URI = f"LOCATION-docker.pkg.dev/..."` and `display_name=f"model_name-endpoint"` are f-strings without interpolation, so substitute real values yourself; the source also defines `SERVICE_ACCOUNT_EMAIL = f"SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com"` the same way (omitted here).
- Adapted from the official docs: the source grants the role on the whole project (`gcloud projects add-iam-policy-binding PROJECT_ID --member="serviceAccount:SERVICE_ACCOUNT_EMAIL" --role="roles/storage.objectViewer"`), which applies to every bucket in the project. The grant here is on the model bucket; the role's lowest-level grant resource is a managed folder (https://docs.cloud.google.com/iam/docs/roles-permissions/storage, retrieved 2026-11-14).
- Deploying creates billable endpoints (accelerators, min replica count 1); try it in a disposable project and delete the endpoint and unused models afterward.
- Uses `google.cloud.aiplatform` (Model Registry and Endpoint classes); this is not the generative AI module of the Vertex AI SDK.
- Not in the official docs: in google-cloud-aiplatform 2.10.0, `_allocate_traffic` gives the new model the whole split when `traffic_percentage=100` and leaves the other deployed models out of it. For an endpoint that already serves a model, pass a lower `traffic_percentage` or a `traffic_split`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-custom-vllm (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: added `--project=PROJECT_ID`, so `service-accounts create` does not use the active gcloud project, and `--condition=None` (gcloud 593.0.0 help: "a binding without a condition is added"). The grant runs only if `service-accounts create` succeeds; to grant an account that already exists, run only the second command. The source's comment line between the commands is removed: in interactive zsh it ended the `&&` chain, and the grant ran after a failed create (measured on stubs).

## Related

- [deploy-custom-vllm.md](./deploy-custom-vllm.md)
- [deploy-model-garden.md](./deploy-model-garden.md)
- [self-deployed-models.md](./self-deployed-models.md)

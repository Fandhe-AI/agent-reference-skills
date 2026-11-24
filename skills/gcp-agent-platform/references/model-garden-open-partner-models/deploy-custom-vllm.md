---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-custom-vllm
---

# Deploy Open Models with a Custom vLLM Container

Serve models on Agent Platform with your own vLLM container image on CPUs, GPUs, or TPUs. The vLLM API server implements the OpenAI API protocol but not the Agent Platform request and response requirements, so use a Raw Inference Request (`raw_predict`) against a Prediction Endpoint. Models can come from Hugging Face (with an access token) or Cloud Storage. This page covers preparing and building the container image; uploading, deploying, and calling the model are in [deploy-custom-vllm-upload-deploy.md](./deploy-custom-vllm-upload-deploy.md).

## Signature / Usage

### Before you begin

Adapted (not in the official docs): added `--project=PROJECT_ID`, so the API is enabled in the intended project, not the one of the current gcloud configuration, and `cloudbuild.googleapis.com`, which `gcloud builds submit` below calls (Notes).

```bash
gcloud services enable aiplatform.googleapis.com \
    artifactregistry.googleapis.com \
    cloudbuild.googleapis.com \
    --project=PROJECT_ID
```

```python
PROJECT_ID = "PROJECT_ID"
LOCATION = "LOCATION"
import vertexai
vertexai.init(project=PROJECT_ID, location=LOCATION)
```

Adapted (not in the official docs): added `--project=PROJECT_ID`, so the command does not use the active gcloud project (Notes).

```bash
gcloud artifacts repositories create DOCKER_REPOSITORY \
    --project=PROJECT_ID \
    --repository-format=docker \
    --location=LOCATION \
    --description="Agent Platform Docker repository"
```

For gated models like Llama 3.2, request access on Hugging Face and create an access token (**Your Profile > Settings > Access Tokens**, role of at least **Read**). Use it only to download the weights: the examples in [deploy-custom-vllm-upload-deploy.md](./deploy-custom-vllm-upload-deploy.md) read them from Cloud Storage and do not pass the token to the model.

### Container build files

```docker
ARG BASE_IMAGE
FROM ${BASE_IMAGE}

ENV DEBIAN_FRONTEND=noninteractive
# Install gcloud SDK
RUN apt-get update && \
    apt-get install -y apt-utils git apt-transport-https gnupg ca-certificates curl \
    && echo "deb [signed-by=/usr/share/keyrings/cloud.google.gpg] https://packages.cloud.google.com/apt cloud-sdk main" | tee -a /etc/apt/sources.list.d/google-cloud-sdk.list \
    && curl https://packages.cloud.google.com/apt/doc/apt-key.gpg | gpg --dearmor -o /usr/share/keyrings/cloud.google.gpg \
    && apt-get update -y && apt-get install google-cloud-cli -y \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace/vllm

# Copy entrypoint.sh to the container
COPY ./entrypoint.sh /workspace/vllm/vertexai/entrypoint.sh
RUN chmod +x /workspace/vllm/vertexai/entrypoint.sh

ENTRYPOINT ["/workspace/vllm/vertexai/entrypoint.sh"]
```

`REVIEWED_DIGEST`, `REVIEWED_BUILDER_DIGEST` and `REVIEWED_VLLM_COMMIT` are placeholders, not values: replace them with an image digest (GPU, TPU), a `gcr.io/cloud-builders/docker` digest and a full vLLM commit (CPU) that you have reviewed, or the build stops.

Adapted (not in the official docs): the first step line is indented as `- name:` so the YAML is valid, the builder is pinned by digest, the `docker` arguments are double-quoted, and the script stops unless `_BASE_IMAGE` is a digest (GPU, TPU) or `_VLLM_COMMIT` a full commit (CPU) (Notes); for CPU, first check that each `FROM` in that commit's `docker/Dockerfile.cpu` uses a reviewed digest. Each image is tagged with its build's `$BUILD_ID` (Notes). `-f dockerfile` keeps an untracked `Dockerfile` from being used.

```yaml
steps:
- name: 'gcr.io/cloud-builders/docker@sha256:REVIEWED_BUILDER_DIGEST'
  automapSubstitutions: true
  script: |
      #!/usr/bin/env bash
      set -euo pipefail
      device_type_param=${_DEVICE_TYPE}
      device_type=${device_type_param,,}
      base_image=${_BASE_IMAGE}
      image_name="vllm-${_DEVICE_TYPE}"
      if [[ $device_type == "cpu" ]]; then
        [[ $_VLLM_COMMIT =~ ^[0-9a-f]{40}$ ]] || { echo "_VLLM_COMMIT must be a reviewed full commit" >&2; exit 1; }
        echo "Quietly building open source vLLM CPU container image"
        git clone https://github.com/vllm-project/vllm.git
        git -C vllm checkout "$_VLLM_COMMIT"
        test "$(git -C vllm rev-parse HEAD)" = "$_VLLM_COMMIT"
        cd vllm && DOCKER_BUILDKIT=1 docker build -t "$base_image" -f docker/Dockerfile.cpu . -q
        cd ..
      elif [[ ! $base_image =~ @sha256:[0-9a-f]{64}$ ]]; then
        echo "_BASE_IMAGE must be a reviewed image digest" >&2
        exit 1
      fi
      echo "Quietly building container image for: $device_type"
      docker build -t "$LOCATION-docker.pkg.dev/$PROJECT_ID/${_REPOSITORY}/$image_name:$BUILD_ID" -f dockerfile --build-arg "BASE_IMAGE=$base_image" . -q
      docker push "$LOCATION-docker.pkg.dev/$PROJECT_ID/${_REPOSITORY}/$image_name:$BUILD_ID"
substitutions:
    _DEVICE_TYPE: gpu
    _BASE_IMAGE: vllm/vllm-openai@sha256:REVIEWED_DIGEST
    _VLLM_COMMIT: REVIEWED_VLLM_COMMIT
    _REPOSITORY: my-docker-repo
```

Adapted (not in the official docs): the checkout is pinned to the commit whose files were compared (Notes).

```bash
git clone https://github.com/GoogleCloudPlatform/vertex-ai-samples.git &&
git -C vertex-ai-samples checkout fb92aa65d6d9563f8243232788a45fdfa663ea20
```

Save the corrected YAML above as `cloudbuild-adapted.yaml` in the checkout's `notebooks/official/prediction/vertexai_serving_vllm/cloud-build/` directory (not in the official docs). At this commit, its `dockerfile` matches the Dockerfile above except for its license header and copies only `entrypoint.sh`.

### Build and push (GPU)

Before submitting, check which account runs the build with `gcloud builds get-default-service-account --project=PROJECT_ID --region=LOCATION`. If it cannot push to `DOCKER_REPOSITORY`, grant it `roles/artifactregistry.writer` on that repository; `gcloud auth configure-docker` below does not give the build this access (Notes).

Adapted (not in the official docs): added `--project=PROJECT_ID`, `git rev-parse` stops the build unless the checkout is at the pinned commit, the build context is a new directory holding only that commit's `dockerfile` and `entrypoint.sh`, `--config` uses the saved `cloudbuild-adapted.yaml`, `BASE_IMAGE` is a digest placeholder instead of the source's tag, and the `--substitutions` value is double-quoted (Notes).

```bash
DEVICE_TYPE="gpu"
BASE_IMAGE="vllm/vllm-openai@sha256:REVIEWED_DIGEST"
cd vertex-ai-samples/notebooks/official/prediction/vertexai_serving_vllm/cloud-build && \
test "$(git rev-parse HEAD)" = "fb92aa65d6d9563f8243232788a45fdfa663ea20" && \
ctx="$(mktemp -d)" && \
git show HEAD:./dockerfile > "$ctx/dockerfile" && \
git show HEAD:./entrypoint.sh > "$ctx/entrypoint.sh" && \
gcloud builds submit "$ctx" \
    --project=PROJECT_ID \
    --config=cloudbuild-adapted.yaml \
    --region=LOCATION \
    --timeout="2h" \
    --machine-type=e2-highcpu-32 \
    --substitutions="_REPOSITORY=DOCKER_REPOSITORY,_DEVICE_TYPE=$DEVICE_TYPE,_BASE_IMAGE=$BASE_IMAGE"
```

For TPU use `DEVICE_TYPE="tpu"` and `BASE_IMAGE="vllm/vllm-tpu@sha256:REVIEWED_DIGEST"`; for CPU use `DEVICE_TYPE="cpu"`, `BASE_IMAGE="vllm-cpu-base"` (the image the script builds from the commit), and add `,_VLLM_COMMIT=REVIEWED_VLLM_COMMIT` to `--substitutions`. Then:

```bash
gcloud auth configure-docker LOCATION-docker.pkg.dev --quiet
```

## Notes

- The source shows separate `gcloud builds submit` blocks for GPU, TPU, and CPU; they differ only in `DEVICE_TYPE` and `BASE_IMAGE` (GPU: `"gpu"`, `"vllm/vllm-openai"`; TPU: `"tpu"`, `"vllm/vllm-tpu:nightly"`; CPU: `"cpu"`, `"vllm-cpu-base"`), so only the GPU block is reproduced. All three use `--timeout="2h"` and `--machine-type=e2-highcpu-32`.
- The source also links notebooks for Llama 3.2 3B on CPU, GPU, TPU, and TPU with Cloud Storage weights.
- Corrected from the official docs: the Cloud Build YAML was shown as `-   name: 'gcr.io/cloud-builders/docker'` with `automapSubstitutions` and `script` at a shallower indent, which is not valid YAML.
- Adapted from the official docs: the source's builder `gcr.io/cloud-builders/docker` has no tag or digest; the YAML here pins it to a reviewed digest.
- The source also configures the CLI with `gcloud config set project {PROJECT_ID}` (braces as written in the source); that block is omitted here.
- The Dockerfile pipes `curl` output into `gpg --dearmor` to install the Google Cloud CLI signing key; this is the source's form. The official install page (https://docs.cloud.google.com/sdk/docs/install-sdk, retrieved 2026-11-24) publishes no fingerprint for this key, so the example doesn't verify one; the key is trusted as fetched over HTTPS, as in that guide. `curl` has no `--fail`, but an error page or empty body makes `gpg --dearmor` exit 2 (measured locally with gpg 2.5.19), which stops the build; a truncated key is not caught by `gpg` and is left to apt's signature check (not measured).
- Agent Platform was formerly Vertex AI (note the `vertex-ai-samples` repository and `vertexai` module names).
- Corrected from the official docs: `gcloud services enable` had no `--project` and used the project of the current gcloud configuration; `--project` is a gcloud-wide flag of the command (gcloud 593.0.0 help).
- Adapted from the official docs: added `--project=PROJECT_ID` to `gcloud artifacts repositories create` and `gcloud builds submit`; without it they use the project of the active gcloud configuration (gcloud-wide flag, gcloud 593.0.0 help).
- Adapted from the official docs: the source leaves the image references, the `--build-arg` value and the `--substitutions` value unquoted. With `automapSubstitutions`, the script reads substitutions as environment variables ("Scripts don't directly support substitutions, but they support environment variables.", https://docs.cloud.google.com/build/docs/configuring-builds/substitute-variable-values, retrieved 2026-11-24), so bash expands the double-quoted forms.
- Adapted from the official docs: the source submits the checkout's `cloudbuild.yaml`, whose image references are unquoted. The command here passes the page's YAML with `--config=cloudbuild-adapted.yaml`, so a missing file stops the command instead of falling back to the upstream config, and names the new directory as `[SOURCE]` (gcloud 593.0.0 help). The directory's files were compared at commit `fb92aa6`: https://github.com/GoogleCloudPlatform/vertex-ai-samples/tree/fb92aa65d6d9563f8243232788a45fdfa663ea20/notebooks/official/prediction/vertexai_serving_vllm/cloud-build (retrieved 2026-11-24).
- Adapted from the official docs: the source clones the default branch. The steps pin the sample checkout to the compared commit and stop otherwise. A local `[SOURCE]` uploads files its ignore rules don't skip (gcloud 593.0.0 help), so the context holds only that commit's two files. The source's `BASE_IMAGE` values are tags and its CPU build uses vLLM's default branch; here they are placeholders that stop the script until replaced. No commit or digest is named because none was reviewed, and a commit does not pin base images that `docker/Dockerfile.cpu` pulls.
- Adapted from the official docs: the source enables only the Agent Platform and Artifact Registry APIs, but builds with `gcloud builds submit`, whose client uses `https://cloudbuild.googleapis.com/` (`BASE_URL`, gcloud 593.0.0).
- Adapted from the official docs: the source pushes `$image_name` with no tag, so every build moves `latest`. The example tags it with the default substitution `$BUILD_ID` ("ID of your build", same page).
- Not in the source: Cloud Build may use "the Compute Engine default service account or the legacy Cloud Build service account", depending on organization settings (https://docs.cloud.google.com/build/docs/cloud-build-service-account), and pushing needs "at least Artifact Registry Writer" access (https://docs.cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling), both retrieved 2026-11-24. `gcloud builds get-default-service-account` gets the project's default (this config names no other account); `gcloud auth configure-docker` registers a local Docker credential helper (gcloud 593.0.0).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/deploy-custom-vllm (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-custom-vllm-upload-deploy.md](./deploy-custom-vllm-upload-deploy.md)
- [deploy-model-garden.md](./deploy-model-garden.md)
- [use-hugging-face-models.md](./use-hugging-face-models.md)
- [self-deployed-models.md](./self-deployed-models.md)

---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container
---

# Use a custom container for online inference

To customize how Agent Platform serves online inferences from a custom-trained model, specify a custom container instead of a prebuilt container when you create a `Model`. Agent Platform runs a Docker container of your choice on each inference node. Use it for frameworks without a prebuilt container, pre/post-processing, a server in any language, or custom dependencies. The guide does not explain how to design a Docker image.

## Signature / Usage

### Prepare the image

Build an image that meets the custom container requirements, then push it to an Artifact Registry repository. An existing trusted third-party image may let you skip these steps.

### Create a `Model` with `gcloud ai models upload`

Create the `Model` by importing a custom-trained model, or by creating a `TrainingPipeline` that runs a `CustomJob` and imports the artifacts as a `Model`. Set `Model.containerSpec` (a `ModelContainerSpec`) instead of a prebuilt container.

Adapted (not in the official docs): the source block ends the middle lines with doubled backslashes (`\\`), which breaks the line continuation; they are single `\` here, and those lines are indented like the first ones.

```bash
gcloud ai models upload \
  --region=LOCATION \
  --display-name=MODEL_NAME \
  --container-image-uri=IMAGE_URI \
  --container-command=COMMAND \
  --container-args=ARGS \
  --container-ports=PORTS \
  --container-env-vars=ENV \
  --container-health-route=HEALTH_ROUTE \
  --container-predict-route=PREDICT_ROUTE \
  --container-shared-memory-size-mb=SHARED_MEMORY_SIZE \
  --container-startup-probe-exec=STARTUP_PROBE_EXEC \
  --container-startup-probe-period-seconds=STARTUP_PROBE_PERIOD \
  --container-startup-probe-timeout-seconds=STARTUP_PROBE_TIMEOUT \
  --container-health-probe-exec=HEALTH_PROBE_EXEC \
  --container-health-probe-period-seconds=HEALTH_PROBE_PERIOD \
  --container-health-probe-timeout-seconds=HEALTH_PROBE_TIMEOUT \
  --artifact-uri=PATH_TO_MODEL_ARTIFACT_DIRECTORY
```

`--container-image-uri` is required; all other `--container-` flags are optional.

## Notes

- `ModelContainerSpec` subfields (set `Model.containerSpec`; the `gcloud ai models upload` flag in parentheses):
  - `imageUri` (required; `--container-image-uri`): the Artifact Registry URI. Specify a digest (`IMAGE@sha256:DIGEST`), a tag (`IMAGE:TAG`), or neither (defaults to `:latest`); don't specify both a tag and a digest.
  - `command` (`--container-command`): an array of an executable and arguments to override the container's `ENTRYPOINT`.
  - `args` (`--container-args`): an array of an executable and arguments to override the container's `CMD`.
  - `ports` (`--container-ports`): liveness checks, health checks and inference requests go to the first port listed, or `8080` by default; additional ports have no effect.
  - `env` (`--container-env-vars`): environment variables that `ENTRYPOINT`, `command` and `args` can reference.
  - `healthRoute` (`--container-health-route`) and `predictRoute` (`--container-predict-route`): HTTP paths for health checks and inference requests; when unset they default, at deployment, to `/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL` and `/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL:predict` (`ENDPOINT` is the last segment of the `Endpoint` `name`, `DEPLOYED_MODEL` the `DeployedModel` `id`).
  - `invokeRoutePrefix`: "/\*" enables arbitrary routing ("/invoke/foo/bar" would be forwarded as "/foo/bar"); "This feature is in the public preview stage." The source names no gcloud flag for it, and the gcloud 593.0.0 help of `gcloud ai models upload` lists none.
  - `sharedMemorySizeMb` (`--container-shared-memory-size-mb`): VM memory in megabytes to reserve in a shared memory volume; the amount needed is an implementation detail of your container and model.
  - `startupProbe` (`--container-startup-probe-exec`, `--container-startup-probe-period-seconds`, `--container-startup-probe-timeout-seconds`): checks whether the container application has started.
  - `healthProbe` (`--container-health-probe-exec`, `--container-health-probe-period-seconds`, `--container-health-probe-timeout-seconds`): checks whether the container is ready to accept traffic.
- Every flag in the example appears in the gcloud 593.0.0 help of `gcloud ai models upload` (GA); `--container-image-uri` and `--display-name` are its required flags.
- You can't create a `TrainingPipeline` with the Google Cloud CLI; set these fields in the `TrainingPipeline` request instead.
- Sending inference requests works the same with or without a custom container (see the online prediction guide in `gcp-agent-platform`, the generative-AI / online inference side).
- The source also shows Java, Node.js and Python upload samples; they are omitted because the twin renders them with mangled code (Markdown links inside Java identifiers, escaped brackets, broken indentation).
- Corrected from the official docs: the gcloud block ended the middle lines with `\\` (for example `--container-image-uri=IMAGE_URI \\`) instead of a single `\`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-custom-container (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [custom-container-requirements.md](./custom-container-requirements.md)
- [exporting-model-artifacts.md](./exporting-model-artifacts.md)
- Model import: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/ai/models/upload

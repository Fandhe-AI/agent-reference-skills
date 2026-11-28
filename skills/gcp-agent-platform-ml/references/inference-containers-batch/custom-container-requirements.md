---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements
---

# Custom container requirements for inference

To serve inferences from a custom-trained model with a custom container, provide a Docker image that runs an HTTP server listening for liveness checks, health checks and inference requests. This is version 1.0.0 of the requirements document (updated according to semantic versioning; `AIP_MODE_VERSION` is `1.0.0`). The server can use any language or framework, for example Flask, TensorFlow Serving, TorchServe or KServe Python Server.

## Signature / Usage

### Request format (`/predict` route)

Agent Platform forwards a `projects.locations.endpoints.predict` request as an HTTP `POST` to `containerSpec.predictRoute`. The server must accept the `Content-Type: application/json` header and JSON bodies of this format (`INSTANCES` is an array of one or more JSON values of any type; `PARAMETERS` is a JSON object, and `parameters` is optional):

```text
{
  "instances": INSTANCES,
  "parameters": PARAMETERS
}
```

### Response format

`INFERENCES` is an array of JSON values, one for each of the `INSTANCES` in the request.

```text
{
  "predictions": INFERENCES
}
```

Agent Platform adds a `deployedModelId` field to the response before returning it to the client. A container that doesn't meet these request and response requirements can still be used for raw inferences (`rawPredict`).

## Options / Props

### Variables set by Agent Platform

Each variable begins with `AIP_`; don't set variables with this prefix yourself.

| Variable name | Default value | How to configure value | Details |
|---|---|---|---|
| `AIP_ACCELERATOR_TYPE` | Unset | At deployment, set `dedicatedResources.machineSpec.acceleratorType` | Type of accelerator of the VM the container runs on, if applicable |
| `AIP_DEPLOYED_MODEL_ID` | A string of digits identifying the `DeployedModel` | Not configurable | The `DeployedModel`'s `id` field |
| `AIP_ENDPOINT_ID` | A string of digits identifying the `Endpoint` | Not configurable | The last segment of the `Endpoint`'s `name` field (following `endpoints/`) |
| `AIP_FRAMEWORK` | `CUSTOM_CONTAINER` | Not configurable | |
| `AIP_HEALTH_ROUTE` | `/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL` (`ENDPOINT` = `AIP_ENDPOINT_ID`, `DEPLOYED_MODEL` = `AIP_DEPLOYED_MODEL_ID`) | When you create a `Model`, set `containerSpec.healthRoute` | HTTP path that receives health checks |
| `AIP_HTTP_PORT` | `8080` | When you create a `Model`, set `containerSpec.ports`; the first entry becomes the value | Port that receives liveness checks, health checks and inference requests; the server must listen on it |
| `AIP_MACHINE_TYPE` | No default, must be configured | At deployment, set `dedicatedResources.machineSpec.machineType` | Type of VM the container runs on |
| `AIP_MODE` | `PREDICTION` | Not configurable | The container is running on Agent Platform to serve online inferences |
| `AIP_MODE_VERSION` | `1.0.0` | Not configurable | Version of the custom container requirements (this document) |
| `AIP_MODEL_NAME` | The value of `AIP_ENDPOINT_ID` | Not configurable | Exists for compatibility reasons |
| `AIP_PREDICT_ROUTE` | `/v1/endpoints/ENDPOINT/deployedModels/DEPLOYED_MODEL:predict` (same replacements as `AIP_HEALTH_ROUTE`) | When you create a `Model`, set `containerSpec.predictRoute` | HTTP path that receives inference requests |
| `AIP_PROJECT_NUMBER` | The project number of the project where you use Agent Platform | Not configurable | |
| `AIP_STORAGE_URI` | An empty string if `artifactUri` is not set; otherwise a `gs://` URI of a directory in a bucket managed by Agent Platform | Not configurable | Directory with a copy of your model artifacts, if applicable |
| `AIP_VERSION_NAME` | The value of `AIP_DEPLOYED_MODEL_ID` | Not configurable | Exists for compatibility reasons |

## Notes

- Run the HTTP server with `ENTRYPOINT` and / or `CMD`, or override them with `containerSpec.command` / `containerSpec.args` when you create the `Model`. The command must run indefinitely: "don't run a command that starts an HTTP server in the background and then exits; if you do, the container will exit immediately after it starts running."
- The server must listen on `0.0.0.0`, on the port set in `containerSpec.ports`.
- Liveness checks: a TCP liveness probe on the configured port "makes up to 4 attempts to establish a connection, waiting 10 seconds after each failure"; then Agent Platform restarts the container.
- Optional `startup_probe` / `health_probe` run an `exec` command in the container; exit code 0 means alive and healthy. With a startup probe, health checks wait until it succeeds. Legacy applications that need extra startup time (for example copying model artifacts) should use a startup probe; applications that return `200 OK` before the model is loaded should use a health probe.
- Default health checks: HTTP `GET` to `containerSpec.healthRoute`. When ready, respond within 10 seconds with `200 OK` (the body is ignored); when not ready, don't respond within 10 seconds or respond with another status, for example `503 Service Unavailable`. After an unhealthy response the probe sends up to 3 additional checks at 10 second intervals; after 4 consecutive unhealthy responses Agent Platform stops routing inference traffic to the container (other healthy nodes still serve). The container is not restarted; checks continue and traffic resumes after a healthy response.
- Shared public endpoint: each inference request and each response must be 1.5 MB or smaller.
- Custom routes: setting `Model.containerSpec.invokeRoutePrefix` to "/\*" at model upload enables the invoke API; `/invoke/foo/bar` is forwarded to the server's `/foo/bar` path.
- Image location: push the image to Artifact Registry in a region that matches the locational endpoint where you create the `Model` (for `us-central1-aiplatform.googleapis.com` the image name starts with `us-central1-docker.pkg.dev/`). Don't use a multi-regional repository.
- Image URI formats for `containerSpec.imageUri`: by digest `LOCATION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE@sha256:DIGEST`, by tag `LOCATION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG`, or without a tag or digest (defaults to `:latest`) `LOCATION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE`. A URI that combines a tag and a digest (for example `IMAGE:TAG@sha256:DIGEST`) is rejected during model upload.
- Permissions: the Agent Platform Service Agent (`service-PROJECT_NUMBER@gcp-sa-aiplatform.iam.gserviceaccount.com`) needs the Artifact Registry Reader role (`roles/artifactregistry.reader`) on the repository. In the same project the default permissions suffice; for an image in another project, grant the role on the repository. A custom service account needs no Artifact Registry permissions; Agent Platform uses it only to run the serving code.
- Artifacts: without a custom container `artifactUri` is required; with one it is optional. If set, the container must load the artifacts when it starts from `AIP_STORAGE_URI`, a copy in a different, Agent Platform-managed bucket that you can't update (create a new `Model` for new artifacts). A custom service account set at deployment automatically gets Storage Object Viewer (`roles/storage.objectViewer`) on that bucket. Use any ADC-aware library; no explicit authentication is needed.
- Variables set with Docker `ENV` can be used by `ENTRYPOINT` but can't be referenced in the `Model`'s API fields; additional variables can be set in `containerSpec.env` when you create the `Model`. Docker build instructions such as `RUN` can't access the `AIP_` variables. Some `AIP_` values are set when you deploy the `Model` and are expanded at each deployment.
- `INSTANCES`, `PARAMETERS` and `INFERENCES` stand for JSON arrays and objects, so the request and response formats are in `text` fences.
- Online inference endpoint basics are in `gcp-agent-platform`; Artifact Registry itself is in `gcp-devops`.
- The source also links the "Vertex AI Inference: Deploying Iris-detection model using FastAPI and custom container serving" notebook.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/custom-container-requirements (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [use-custom-container.md](./use-custom-container.md)
- [exporting-model-artifacts.md](./exporting-model-artifacts.md)
- [get-batch-predictions.md](./get-batch-predictions.md)

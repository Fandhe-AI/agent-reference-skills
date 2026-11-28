---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/rolling-deployment
---

# Rolling deployment

Preview. In a rolling deployment a deployed model is replaced with a new version of the same model, reusing the previous model's compute resources. Traffic split and `dedicatedResources` are the same as for the previous deployment; replicas and traffic migrate gradually (`v1beta1` API).

## Signature / Usage

### Start a rolling deployment

Include `rolloutOptions` in the model deployment request.

```text
POST https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel
```

```json
{
  "deployedModel": {
    "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID",
    "rolloutOptions": {
      "previousDeployedModel": "PREVIOUS_DEPLOYED_MODEL",
      "maxUnavailableReplicas": "MAX_UNAVAILABLE_REPLICAS",
      "maxSurgeReplicas": "MAX_SURGE_REPLICAS"
    }
  }
}
```

Save the request body in a file named `request.json`, and execute the following command.

Adapted (not in the official docs): added the `Authorization` header, which the source omits for this request; the header is the one the source's own `GET` example on this page uses.

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID:deployModel"
```

The response is a long-running operation (`GoogleLongrunningOperation`), not an empty body, and a 2xx status does not mean that the model is deployed. Get the operation by its `name` with `endpoints.operations.get` (`GET https://LOCATION_ID-aiplatform.googleapis.com/v1beta1/OPERATION_NAME`, where `OPERATION_NAME` is the returned `name`) until `done` is `true`; then `error` is set if the deployment failed, and `response` holds the result if it succeeded.

### Use percentages instead

You can replace `maxSurgeReplicas` and `maxUnavailableReplicas`, or both, with percentage values.

Adapted (not in the official docs): the model path used `projects/PROJECT/...`, a placeholder the source never defines; it is `projects/PROJECT_ID/...` as in the first example and in the request URL.

```json
{
  "deployedModel": {
    "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID",
    "rolloutOptions": {
      "previousDeployedModel": "PREVIOUS_DEPLOYED_MODEL",
      "maxUnavailablePercentage": "MAX_UNAVAILABLE_PERCENTAGE",
      "maxSurgePercentage": "MAX_SURGE_PERCENTAGE"
    }
  }
}
```

### Roll back a rolling deployment

Start a new rolling deployment of the previous model, using the ongoing rolling deployment's `DeployedModel` ID as `previousDeployedModel`. To get that ID, set `allDeploymentStates=true` in the `GetEndpoint` call.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION_ID-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID?allDeploymentStates=true"
```

The response is similar to:

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/endpoints/ENDPOINT_ID",
  "displayName": "rolling-deployments-endpoint",
  "deployedModels": [
    {
      "id": "2718281828459045",
      "model": "projects/PROJECT_ID/locations/LOCATION_ID/models/MODEL_ID@1",
      "displayName": "rd-test-model",
      "createTime": "2024-09-11T21:37:48.522692Z",
      "dedicatedResources": {
        "machineSpec": {
          "machineType": "e2-standard-2"
        },
        "minReplicaCount": 5,
        "maxReplicaCount": 5
      },
      "modelVersionId": "1",
      "state": "BEING_DEPLOYED"
    }
  ],
  "etag": "AMEw9yMs3TdZMn8CUg-3DY3wS74bkIaTDQhqJ7-Ld_Zp7wgT8gsEfJlrCOyg67lr9dwn",
  "createTime": "2024-09-11T21:22:36.588538Z",
  "updateTime": "2024-09-11T21:27:28.563579Z",
  "dedicatedEndpointEnabled": true,
  "dedicatedEndpointDns": "ENDPOINT_ID.LOCATION_ID-PROJECT_ID.prediction.vertexai.goog"
}
```

## Notes

- Preview: subject to the "Pre-GA Offerings Terms"; Pre-GA products and features are available "as is" and might have limited support.
- Placeholders: `PREVIOUS_DEPLOYED_MODEL` is the `DeployedModel` ID of a model on the same endpoint whose backing resources are to be reused (call `GetEndpoint` to list deployed models with their numeric IDs); `MAX_UNAVAILABLE_REPLICAS` is the number of model replicas that can be taken down during the rolling deployment; `MAX_SURGE_REPLICAS` is the number of additional replicas that can be brought up (zero means only the existing capacity is used); `MAX_UNAVAILABLE_PERCENTAGE` / `MAX_SURGE_PERCENTAGE` are the same as percentages. The aiplatform v1beta1 Discovery document types these four `RolloutOptions` fields as `int32`.
- A rolling deployment creates a new `DeployedModel` with a new ID and a new `revisionNumber` in `rolloutOptions`; with several rolling deployments on the same backing resources, the `DeployedModel` with the highest `revisionNumber` is the intended final state. Other fields (`serviceAccount`, `disableContainerLogging`, `enableAccessLogging`) default to the previous values and can be overridden.
- Existing replicas are replaced with replicas of the new `DeployedModel` whenever the deployment has enough available replicas or surge capacity; traffic migrates gradually and is load-balanced in proportion to ready-to-serve replicas. If the new replicas never become ready because the health route keeps returning a non-200 code, no traffic is sent to them; the deployment eventually fails and the replicas are reverted to the previous `DeployedModel`.
- Constraints: the previous `DeployedModel` must be on the same endpoint; you can't create multiple rolling deployments with the same `previousDeployedModel`; you can't create one on top of a `DeployedModel` that isn't fully deployed, except when `previousDeployedModel` is itself an in-progress rolling deployment (this allows rolling back deployments that start to fail); on shared public endpoints the new model's `predictRoute` and `healthRoute` must be the same as the previous model's; not compatible with model cohosting; can't be used for models that require online explanations.
- Previous models don't automatically undeploy after a rolling deployment completes. When undeploying the previous model manually, wait at least 10--15 minutes after traffic migration completes so in-flight connections drain and routing updates synchronize. Try undeploying in a disposable project first.
- `allDeploymentStates` is not listed as a query parameter of `endpoints.get` in the local aiplatform `v1` or `v1beta1` Discovery documents; it is kept as the source writes it.
- The `GetEndpoint` response example shows `"state": "BEING_DEPLOYED"` in `deployedModels[]`. `DeployedModel` has no `state` field in the local aiplatform `v1` and `v1beta1` Discovery documents or in googleapis `endpoint.proto` (https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1/endpoint.proto and https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/endpoint.proto, retrieved 2026-11-28), where the documented runtime status is the output-only `status` (`GoogleCloudAiplatformV1DeployedModelStatus` with `availableReplicaCount`, `lastUpdateTime` and `message`); the response example is kept as the source writes it, like `allDeploymentStates`.
- Corrected from the official docs: the source's curl commands for `deployModel` are `curl -X POST -H "Content-Type: application/json; charset=utf-8" -d @request.json ...` without an `Authorization` header.
- Corrected from the official docs: the percentage example has `"model": "projects/PROJECT/locations/LOCATION_ID/models/MODEL_ID",`.
- Corrected from the official docs: after the `deployModel` request the source says "You should receive a successful status code (2xx) and an empty response." In the `aiplatform.v1beta1` Discovery document `aiplatform.projects.locations.endpoints.deployModel` returns `GoogleLongrunningOperation`, whose `done` is "If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available."; the operation is read with `aiplatform.projects.locations.endpoints.operations.get` (`GET v1beta1/{+name}`).
- The source also shows PowerShell requests; these are omitted.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/rolling-deployment (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [undeploy-model.md](./undeploy-model.md)
- [autoscaling.md](./autoscaling.md)
- REST: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1beta1/projects.locations.endpoints/deployModel

---
source: https://docs.cloud.google.com/vision-ai/docs/create-app-instances
---

# Create and update app instances

After you build and deploy an app, create and update app instances with `createApplicationInstances` and `updateApplicationInstances` on `visionai.googleapis.com` (API `v1`). The page also gives the workflow for apps with more than 20 instances.

## Signature / Usage

### Create an app instance

```text
POST https://visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/applications/APPLICATION_ID:createApplicationInstances
```

Request JSON body (the source uses `[...]` as an elision, so the fragment is tagged `text`):

```text
{
  "applicationInstances": [
    {
      "instance": {
        "inputResources": [
          {
            "consumerNode": "input-stream",
            "inputResource": "projects/PROJECT_NUMBER/locations/LOCATION_ID/clusters/application-cluster-0/streams/STREAM_ID"
          }
        ]
      },
      "instanceId": "INSTANCE_ID"
    },
    {
      "instance": {
         [...]
    },
    [...]
  ]
}
```

Save the request body in a file named `request.json`, and execute:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/applications/APPLICATION_ID:createApplicationInstances"
```

The response is a long-running operation with `"done": false`; poll it as shown in `deploy-app.md`.

### Update an app instance

Updates the input stream (`inputResources`) and all output resources associated with the app instance (`outputResources`).

```text
POST https://visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/applications/APPLICATION_ID:updateApplicationInstances
```

Adapted (not in the official docs): removed the trailing commas after the `instance` object and after the `applicationInstances` array, which make the JSON invalid.

```json
{
  "applicationInstances": [
    {
      "instance": {
        "name": "INSTANCE_NAME",
        "inputResources": [
          {
            "consumerNode": "input-stream",
            "inputResource": "projects/PROJECT_NUMBER/locations/LOCATION_ID/clusters/application-cluster-0/streams/STREAM_ID"
          }
        ],
        "outputResources":[
          {
            "outputResource": "projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora/CORPUS_ID/assets/ASSET_ID",
            "producerNode": "warehouse"
          },
          {
            "outputResource": "projects/PROJECT_NUMBER/locations/LOCATION_ID/clusters/application-cluster-0/streams/STREAM_ID",
            "producerNode": "occupancy-count"
          }
        ]
      }
    }
  ]
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/applications/APPLICATION_ID:updateApplicationInstances"
```

## Options / Props

### Updatable app instance resources

| Resource | Description |
|----------|-------------|
| Input stream | You can change the input stream asset. The input and output streams must be under the same cluster for the same application instance. |
| Output warehouse asset | Update the output asset if connected to a warehouse and you want to write output to a different warehouse (`corpus`) asset. |
| Output stream | Overwrite the output stream to change from an auto generated stream to a specific stream you create. The input and output streams must be under the same cluster for the same application instance. |

### Request fields

| Field | Description |
|-------|-------------|
| `inputResources` | The input resource(s) for the instance; array of objects. |
| `inputResources[].consumerNode` | The name of the graph node that receives the input resource. |
| `inputResources[].inputResource` | The full input resource name. |
| `outputResources` | All output resources associated to one application instance; array of objects. |
| `outputResources[].outputResource` | The full output resource name. |
| `outputResources[].producerNode` | The name of the graph node that produces the output resource. |
| `INSTANCE_NAME` | Full resource name, for example `projects/PROJECT/locations/LOCATION_ID/applications/APPLICATION_ID/instances/INSTANCE_ID`. |

## Notes

- Large scale apps: the deploy and undeploy methods are valid for applications with less than 20 instances; if your app has more than 20 instances you must create and remove instances incrementally with the API. Caution (source): for a single application there can only be one update request running at a time; you are responsible for queueing these requests and performing the necessary retries if there is a failure.
- Recommended workflow for more than 20 instances: (1) create your app; (2) add 1-20 experimental instances; (3) deploy your application; (4) verify your app works as expected; (5) use `createApplicationInstances` to incrementally add more inputs to the deployed application; (6) allow the app to run; (7) use `deleteApplicationInstances` to incrementally remove inputs from deployed applications; (8) undeploy the application.
- Corrected from the official docs: the update body in the source ends the `instance` object with `},` and the `applicationInstances` array with `],`, which are trailing commas; they were removed in the fence above.
- Source inconsistency: the create response in the source writes `"Target"` and `"Verb"` capitalised and without separating commas, and uses `[...]` for `createTime`; that block is not copied. Its other fields are `name`, `metadata.@type` = `type.googleapis.com/google.cloud.visionai.v1.OperationMetadata`, `metadata.apiVersion` = `v1` and `done` = `false`.
- Source inconsistency: the update replacement list names `PROJECT` while the URL uses `PROJECT_NUMBER`.
- Methods: https://docs.cloud.google.com/vision-ai/docs/reference/rest/v1/projects.locations.applications/createApplicationInstances, https://docs.cloud.google.com/vision-ai/docs/reference/rest/v1/projects.locations.applications/updateApplicationInstances, https://docs.cloud.google.com/vision-ai/docs/reference/rest/v1/projects.locations.applications/deleteApplicationInstances.
- Removing instances with `deleteApplicationInstances` is destructive; try it in a disposable project first.
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- The source also shows PowerShell (`Invoke-WebRequest`) equivalents, which are omitted here.
- Source: https://docs.cloud.google.com/vision-ai/docs/create-app-instances (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-app.md](./deploy-app.md)
- [build-app.md](./build-app.md)
- [enable-stream-output.md](./enable-stream-output.md)

---
source: https://docs.cloud.google.com/vision-ai/docs/deploy-app
---

# Deploy and undeploy an application

After building an app with all necessary components, deploy it to stream and analyze data; undeploy it to stop using it. Both are long-running operations on `visionai.googleapis.com` (API `v1`) that you poll by operation ID.

## Signature / Usage

### Deploy

```text
POST https://visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/applications/APPLICATION_ID:deploy
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/applications/APPLICATION_ID:deploy"
```

If successful, the request starts a long-running operation and returns a JSON object with the operation ID:

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.visionai.v1.OperationMetadata",
    "createTime": "YYYY-MM-DDTHH:MM:SS.454506987Z",
    "target": "projects/PROJECT_ID/locations/LOCATION_ID/applications/APPLICATION_ID",
    "verb": "update",
    "requestedCancellation": false,
    "apiVersion": "v1"
  },
  "done": false
}
```

### Get operation status

Use the operation ID in the response to get the status of the deploy (or undeploy) request.

```text
GET https://visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/operations/OPERATION_ID
```

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/operations/OPERATION_ID"
```

### Undeploy

```text
POST https://visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/applications/APPLICATION_ID:undeploy
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/applications/APPLICATION_ID:undeploy"
```

## Options / Props

### Variables

| Variable | Description |
|----------|-------------|
| `PROJECT` | Your Google Cloud project ID or project number (listed in the source's replacement list). |
| `PROJECT_NUMBER` | Your Google Cloud project number (used in the URLs and in the operation-status replacements). |
| `LOCATION_ID` | The region where you use Agent Platform Vision, for example `us-central1`, `europe-west4`. Available regions: https://docs.cloud.google.com/vision-ai/docs/warehouse-supported-regions |
| `APPLICATION_ID` | The ID of your target application. |
| `REGIONALIZED_ENDPOINT` | Listed for the operation request: "Endpoint might include a prefix matching the `LOCATION_ID` such as `europe-west4-`." |
| `OPERATION_ID` | The operation ID returned when you start a long-running operation. |

## Notes

- Console: on the application graph builder page click Deploy and, in the Deploy application menu, select options and click Deploy; green check marks appear next to the nodes when deployment completes. The menu has an "Enable output streaming" option (see `enable-stream-output.md`) and an "Enable monitoring for this application" option (https://docs.cloud.google.com/vision-ai/docs/monitor-app). To undeploy in the console click Deactivate.
- REST references: https://docs.cloud.google.com/vision-ai/docs/reference/rest/v1/projects.locations.applications/deploy and https://docs.cloud.google.com/vision-ai/docs/reference/rest/v1/projects.locations.applications/undeploy.
- Both calls start a long-running operation; poll the operation until `"done": true` and check the response before relying on the app state. The source shows the two final operation responses (about 90 lines each), which are left out for length: after deploy, `response.state` is `DEPLOYED` and `metadata.statusMessage` is `Instance Deployment Pending....`; after undeploy, `response.state` is `CREATED` and `metadata.statusMessage` is `Instance Undeployment Pending....`. Both carry `"deploymentEnvironment": "DEPLOYMENT_ENVIRONMENT_CLOUD"` and the application's `applicationConfigs.nodes` (for example `builtin-input-stream` with processor `builtin:stream-input`, `builtin-general-object-detector`, and `builtin-media-warehouse` with a `mediaWarehouseConfig.corpus`).
- Source inconsistency: the replacement lists name `PROJECT` while the URLs use `PROJECT_NUMBER`, and `REGIONALIZED_ENDPOINT` is listed for the operation request but does not appear in the URL; the commands are copied as the source writes them.
- Source inconsistency: the example responses use `PROJECT_ID` / `APPLICATION_NAME` in resource names while the requests use `PROJECT_NUMBER` / `APPLICATION_ID`.
- To stop using an app, undeploy it. Try deployment in a disposable project first.
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- The source also shows PowerShell (`Invoke-WebRequest`) equivalents, which are omitted here.
- Source: https://docs.cloud.google.com/vision-ai/docs/deploy-app (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [build-app.md](./build-app.md)
- [create-app-instances.md](./create-app-instances.md)
- [enable-stream-output.md](./enable-stream-output.md)
- [create-manage-streams.md](./create-manage-streams.md)
- [read-stream.md](./read-stream.md)

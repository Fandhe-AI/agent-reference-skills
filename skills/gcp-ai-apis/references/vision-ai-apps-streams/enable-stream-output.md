---
source: https://docs.cloud.google.com/vision-ai/docs/enable-stream-output
---

# Enable live stream output

Receive live app output directly so you can act on real-time analytics: forward a model node's output to a stream resource, then consume it with `vaictl` or the Agent Platform Vision API. Enable it in the console at deploy time, or through the API by patching the app node and optionally updating the app instance.

## Signature / Usage

The example app has three nodes: the data source `input-stream`, the processing node `occupancy-count` and the output destination `warehouse` (Media Warehouse).

### Update the app node (REST)

Uses the `projects.locations.applications.patch` method. The `occupancy-count` node sends output annotations to a stream through `output_all_output_channels_to_stream`.

```text
PATCH https://visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/applications/APPLICATION_ID
```

```json
{
  "applicationConfigs": {
    "nodes": [
        {
          "displayName": "Input Stream",
          "name": "input-stream",
          "processor": "builtin:stream-input"
        },
        {
          "displayName": "Occupancy Count",
          "name": "occupancy-count",
          "nodeConfig": {
            "occupancyCountConfig": {
              "enablePeopleCounting": true,
              "enableVehicleCounting": true
            }
          },
          "parents": [
            {
              "parentNode": "input-stream"
            }
          ],
          "processor": "builtin:occupancy-count",
          "output_all_output_channels_to_stream": true
        }
    ]
  }
}
```

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/applications/APPLICATION_ID"
```

If the update finishes, the operation returns `200 OK` without any error and the service updates the application resource.

### Update the app instance (REST)

Optionally point the producer node at an existing stream resource. Create the stream first (see `create-manage-streams.md`). If you do not specify a stream, the app platform keeps using the default stream created when the app node is deployed.

```text
POST https://visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/applications/APPLICATION_ID:updateApplicationInstances
```

Adapted (not in the official docs): quoted the unquoted `INSTANCE_ID` placeholder, which makes the JSON invalid.

```json
{
  "applicationInstances": [
    {
      "instance": {
        "inputResources": [
          {
            "consumerNode": "input-stream",
            "inputResource": "projects/PROJECT_NUMBER/locations/LOCATION_ID/clusters/application-cluster-0/streams/INPUT_STREAM_ID"
          }
        ],
        "outputResources":[
          {
            "outputResource": "projects/PROJECT_NUMBER/locations/LOCATION_ID/clusters/application-cluster-0/streams/OUTPUT_STREAM_ID",
            "producerNode": "occupancy-count"
          }
        ]
      },
      "instanceId": "INSTANCE_ID"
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

If the update finishes, the operation returns `200 OK` without any error and the service updates the application instance.

## Options / Props

| Item | Description |
|------|-------------|
| `inputResources` | Input resource(s) of the instance; each has `consumerNode` (graph node receiving the input) and `inputResource` (full input resource name). |
| `outputResources.outputResource` | The `stream` resource to output app data to. |
| `outputResources.producerNode` | The app output producer node name; in the example the analysis node `occupancy-count`. |
| `INSTANCE_ID` | The ID of the app instance. |

## Notes

- Warning (source): each application can have a maximum of 2 output streams per instance.
- Console: stream output can be enabled when you first deploy the app or when you undeploy and redeploy it. On the app graph builder page click Deploy, select Enable output streaming, choose the models to stream from the Model(s) dropdown, then click Deploy.
- The base app configuration in the source is shown as a one-line JSON table cell (nodes `input-stream` with processor `builtin:stream-input`, `occupancy-count` with `occupancyCountConfig` `enablePeopleCounting` / `enableVehicleCounting` true, and `warehouse` with `mediaWarehouseConfig` `corpus` `projects/PROJECT_ID/locations/LOCATION_ID/corpora/CORPUS_ID` and `ttl` `86400s`); it is not copied as a fence.
- Corrected from the official docs: the source writes `"instanceId": INSTANCE_ID` without quotes; the fence above quotes it.
- Source inconsistency: the update-instance replacement list names `PROJECT` while the URLs use `PROJECT_NUMBER`. The PATCH body shown above is the node definition only, as the source writes it.
- In general, model output is stored in a data warehouse such as Media Warehouse or BigQuery (see `gcp-bigquery`) for offline analytic jobs; stream output lets you consume it in real time with `vaictl` or the API (see `read-stream.md`).
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- The source also shows PowerShell (`Invoke-WebRequest`) equivalents, which are omitted here.
- Source: https://docs.cloud.google.com/vision-ai/docs/enable-stream-output (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [read-stream.md](./read-stream.md)
- [create-app-instances.md](./create-app-instances.md)
- [deploy-app.md](./deploy-app.md)
- [build-app.md](./build-app.md)

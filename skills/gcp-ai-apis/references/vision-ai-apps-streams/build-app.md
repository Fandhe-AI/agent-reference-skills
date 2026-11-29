---
source: https://docs.cloud.google.com/vision-ai/docs/build-app
---

# Build an application

Create an app and combine components (input streams, analysis models, warehouses and other data destinations) on the Agent Platform Vision app platform. An app must contain a stream input node and at least one other component node (such as a model or warehouse) to be deployed. This page covers stream inputs, pre-trained and user-trained (Vertex AI AutoML / custom) models, event notification and connecting outputs.

## Signature / Usage

### Add stream input (REST)

Uses `projects.locations.applications.addStreamInput`.

```text
POST https://visionai.googleapis.com/v1/projects/PROJECT/locations/LOCATION_ID/applications/APPLICATION_ID:addStreamInput
```

```json
{
  "applicationStreamInputs": [
     {
       "streamWithAnnotation": {
         "stream": "projects/PROJECT/locations/LOCATION_ID/clusters/application-cluster-0/streams/STREAM_ID"
       }
     },
     {
       "streamWithAnnotation": {
         "stream": "projects/PROJECT/locations/LOCATION_ID/clusters/application-cluster-0/streams/STREAM_ID"
       }
     }
   ]
}
```

Save the request body in a file named `request.json`, and execute:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://visionai.googleapis.com/v1/projects/PROJECT/locations/LOCATION_ID/applications/APPLICATION_ID:addStreamInput"
```

You should receive a successful status code (2xx) and an empty response.

### Add stream input with node annotations (REST)

Adds `STREAM_ANNOTATION_TYPE_ACTIVE_ZONE` or `STREAM_ANNOTATION_TYPE_CROSSING_LINE` annotations to a node such as `builtin-occupancy-count`. Same URL as above (`:addStreamInput`).

The body is shown as the source writes it, in a `text` fence: it is not valid JSON (see Notes).

```text
{
  "applicationStreamInputs": [
    {
      "streamWithAnnotation": {
        "stream": "projects/PROJECT/locations/LOCATION_ID/clusters/application-cluster-0/streams/STREAM_ID",
        "nodeAnnotations": [
          {
            "node": "NODE_NAME",
            "annotations": [
              {
                "id": "ANNOTATION_ID",
                "displayName": "ANNOTATION_DISPLAYNAME",
                "sourceStream": "projects/PROJECT/locations/LOCATION_ID/clusters/application-cluster-0/streams/STREAM_ID",
                "type": ANNOTATION_TYPE,
                "activeZone": {
                  "normalizedVertices": {
                    "x": 0.07434944,
                    "y": 0.18061674
                  },
                  "normalizedVertices": {
                    "x": 0.64684016,
                    "y": 0.16079295
                  },
                  "normalizedVertices": {
                    "x": 0.6047088,
                    "y": 0.92070484
                  },
                  "normalizedVertices": {
                    "x": 0.1251549,
                    "y": 0.76651984
                  }
                }
              }
            ]
          }
        ]
      }
    }
  ]
}
```

### Remove stream input (REST)

Uses `projects.locations.applications.removeStreamInput`.

```text
POST https://visionai.googleapis.com/v1/projects/PROJECT/locations/LOCATION_ID/applications/APPLICATION_ID:removeStreamInput
```

```json
{
  "targetStreamInputs": [
     {
       "stream": "projects/PROJECT/locations/LOCATION_ID/clusters/application-cluster-0/streams/STREAM_ID"
     },
     {
       "stream": "projects/PROJECT/locations/LOCATION_ID/clusters/application-cluster-0/streams/STREAM_ID"
     }
   ]
}
```

### Custom model: instances YAML and prediction input

Request format Vertex AI sends:

```text
{
  "instances": [
    <value>|<simple/nested list>|<object>,
    ...
  ]
}
```

Example instances schema (receives the image in a field called `image_bytes`):

```yaml
properties:
  image_bytes:
    type: string
```

Your custom model receives prediction input in this format:

```json
{
  "instances": [
    {
      "image_bytes" : {
        "b64": "BASE64_ENCODED_IMAGE_BYTES"
      }
    }
  ]
}
```

### Optional: attach application metadata

Set `attach_application_metadata` to include the application metadata with the request to the custom container. Schema:

```text
'appPlatformMetadata': {
     'application': STRING;
     'instanceId': STRING;
     'node': STRING;
     'processor': STRING;
   }
```

### Optional: dynamic frame rate Pub/Sub message

Add a Pub/Sub topic in the `Dynamic Configuration` section of the node settings. If it is configured, the initial frame rate is 0. Send messages in this format in real time to change the frame rate; `stream_id` must match the ID of the input stream of the application.

Adapted (not in the official docs): removed the trailing comma after `"fps": 5`, which makes the JSON invalid.

```json
{
  "stream_id": "input-stream-id",
  "fps": 5
}
```

## Options / Props

### Annotation variables

| Variable | Description |
|----------|-------------|
| `NODE_NAME` | Name of the target node in the app graph, for example `builtin-occupancy-count`. |
| `ANNOTATION_ID` | ID of your target annotation. |
| `ANNOTATION_DISPLAYNAME` | User-specified display name. |
| `ANNOTATION_TYPE` | Must match the `annotation_payload` (`activeZone` or `crossingLine`). |
| `normalizedVertices` | x, y values normalized to [0,1] relative to the original image; 0.0 is X_MIN or Y_MIN, 1.0 is X_MAX or Y_MAX. |

### `STREAM_ANNOTATION_TYPE` values

| Value |
|-------|
| `STREAM_ANNOTATION_TYPE_UNSPECIFIED` |
| `STREAM_ANNOTATION_TYPE_ACTIVE_ZONE` |
| `STREAM_ANNOTATION_TYPE_CROSSING_LINE` |

### Placeholders

| Variable | Description |
|----------|-------------|
| `PROJECT` | Your Google Cloud project ID or project number. |
| `LOCATION_ID` | Region where you use Agent Platform Vision, for example `us-central1`, `europe-west4`. Available regions: https://docs.cloud.google.com/vision-ai/docs/warehouse-supported-regions |
| `APPLICATION_ID` | ID of your target application. |
| `STREAM_ID` | ID of the target stream. |

## Notes

- App requirements: an app must contain a stream input node (data source) and at least one other component node, such as a model or warehouse, to be deployed; you are unable to deploy the application if you don't add a Streams node. If the app is not deployed, stream input updates are applied automatically; if it is already deployed, undeploy it and update it for changes to be applied. Undeployed apps store modifications (such as adding or removing component nodes) automatically.
- Annotations: for each stream draw either a crossing line or an active zone; if both lines and zones are annotated, the API only registers line counts and ignores zones.
- The annotation request body is not valid JSON as the source writes it: it repeats the key `normalizedVertices` four times inside `activeZone` and leaves `ANNOTATION_TYPE` unquoted. It is kept verbatim in a `text` fence; there is no local Discovery document for `visionai` to confirm the field shape.
- AutoML models: Agent Platform Vision supports Vertex AI AutoML vision models created in October 2022 or later; for models trained before October 2022, compatibility is not guaranteed. Training is done in Vertex AI (Datasets page, Train new model, Model training method AutoML, "Choose where to use the model" set to Agent Platform Vision) and can take many hours; training itself is covered by `gcp-agent-platform-ml`.
- Custom-trained models: the model must be stateless; the input size is limited to 1.5MB (the original RGB image is compressed into a lossy format such as JPG); only models with exactly one named prediction input, an encoded JPEG string, are supported, with the schema given as an OpenAPI schema object in `instances.yaml` stored in Cloud Storage. `maxPredictionFps` can't be more than 10 and must be set lower than the model's processing FPS (a model that processes 5 FPS needs a value less than 5).
- The source also shows a predictions YAML example (`classification_1.0.0.yaml`, https://storage.googleapis.com/google-cloud-aiplatform/schema/predict/prediction/classification_1.0.0.yaml); the predictions YAML file (`predictions.yaml`) is optional but recommended. The example is left out for length.
- Corrected from the official docs: the dynamic configuration message ends with `"fps": 5,` (a trailing comma); the fence drops the comma.
- Source inconsistency: the `<value>|<simple/nested list>|<object>,` request format and the `appPlatformMetadata` schema are pseudo-code (single quotes, semicolons) that the source tags `json`; they are tagged `text` here.
- Custom container service account: the default service credential of the custom container is the Google-owned service account of the app platform; to access other Google Cloud services, grant permissions to `service-PROJECT_NUMBER@gcp-sa-visionai.iam.gserviceaccount.com` (see `gcp-foundation` for IAM).
- Event notification: the Occupancy analytics model and Vertex AI custom-trained models offer Cloud Run functions event generation and Pub/Sub event notification. The Cloud Run function should return an `AppPlatformCloudFunctionResponse` (https://docs.cloud.google.com/vision-ai/docs/reference/rpc/google.cloud.visionai.v1#appplatformcloudfunctionresponse); the events (`AppPlatformEventBody`) are sent to the Pub/Sub topic you configure, and the Frequency field sets an integer value in seconds between notifications for the same type of event. A sample function is at https://docs.cloud.google.com/vision-ai/docs/model-event-notification#sample-oa-function; to read messages, choose and create a subscription (https://docs.cloud.google.com/pubsub/docs/subscriber; Pub/Sub is covered by `gcp-messaging-workflows`).
- Console: create an app on the Applications tab (https://console.cloud.google.com/ai/vision-ai/applications) with a name and region (supported regions: https://docs.cloud.google.com/vision-ai/docs/app-supported-regions). Data destinations: Vision Warehouse (https://docs.cloud.google.com/vision-ai/docs/connect-warehouse), BigQuery (https://docs.cloud.google.com/vision-ai/docs/connect-bigquery; see `gcp-bigquery`) and live stream data (`enable-stream-output.md`).
- Responsible AI: the source asks you to assess your use case from a Responsible AI perspective and to comply with the Terms of Service and Acceptable Use Policy. It strongly recommends caution and careful evaluation of benefits and risks for biometrics-based persistent individual tracking and surveillance; inferring individual characteristics including but not limited to gender, age, and race; and decision making without a human in the loop for predictions that could impact human rights in sensitive domains (employment, access to public services, healthcare, safety-critical contexts).
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- The source also shows PowerShell (`Invoke-WebRequest`) equivalents and the curl commands for the annotation and `removeStreamInput` requests (same shape as the add-stream curl); they are omitted here.
- Source: https://docs.cloud.google.com/vision-ai/docs/build-app (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-app.md](./deploy-app.md)
- [create-manage-streams.md](./create-manage-streams.md)
- [create-app-instances.md](./create-app-instances.md)
- [enable-stream-output.md](./enable-stream-output.md)
- [read-stream.md](./read-stream.md)

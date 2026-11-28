---
source: https://docs.cloud.google.com/livestream/docs/how-to/create-input-endpoints
---

# Create and manage Live Stream API input endpoints

An input endpoint is the Live Stream API resource that receives your input video stream. This page covers creating, getting, updating, listing and deleting input endpoints with the `projects.locations.inputs` methods (API `v1`, host `livestream.googleapis.com`). Create, update and delete return a long-running operation (LRO).

## Signature / Usage

### Create an input endpoint

Method: `projects.locations.inputs.create` (`POST .../inputs?inputId=INPUT_ID`). Save the request body, then send it.

```bash
cat > request.json << 'EOF'
{
  "type": "RTMP_PUSH"
}
EOF
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/inputs?inputId=INPUT_ID"
```

The response is an operation (the `done: false` state means it is still running):

```text
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.video.livestream.v1.OperationMetadata",
    "createTime": CREATE_TIME,
    "target": "projects/PROJECT_NUMBER/locations/LOCATION/inputs/INPUT_ID",
    "verb": "create",
    "requestedCancellation": false,
    "apiVersion": "v1"
  },
  "done": false
}
```

Python client library (waits for the LRO with `operation.result(900)`):

```python
import argparse

from google.cloud.video import live_stream_v1
from google.cloud.video.live_stream_v1.services.livestream_service import (
    LivestreamServiceClient,
)


def create_input(
    project_id: str, location: str, input_id: str
) -> live_stream_v1.types.Input:
    """Creates an input.
    Args:
        project_id: The GCP project ID.
        location: The location in which to create the input.
        input_id: The user-defined input ID."""

    client = LivestreamServiceClient()

    parent = f"projects/{project_id}/locations/{location}"

    input = live_stream_v1.types.Input(
        type_="RTMP_PUSH",
    )
    operation = client.create_input(parent=parent, input=input, input_id=input_id)
    response = operation.result(900)
    print(f"Input: {response.name}")

    return response
```

Node.js:

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.
 */
// projectId = 'my-project-id';
// location = 'us-central1';
// inputId = 'my-input';

// Imports the Livestream library
const {LivestreamServiceClient} = require('@google-cloud/livestream').v1;

// Instantiates a client
const livestreamServiceClient = new LivestreamServiceClient();

async function createInput() {
  // Construct request
  const request = {
    parent: livestreamServiceClient.locationPath(projectId, location),
    inputId: inputId,
    input: {
      type: 'RTMP_PUSH',
    },
  };

  // Run request
  const [operation] = await livestreamServiceClient.createInput(request);
  const response = await operation.promise();
  const [input] = response;
  console.log(`Input: ${input.name}`);
}

createInput();
```

### Get input endpoint details

Method: `projects.locations.inputs.get`.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/inputs/INPUT_ID"
```

Response shape (the source writes `INPUT_STREAM_URI` as a placeholder and adds an inline comment; this is not valid JSON as written):

```text
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/inputs/INPUT_ID",
  "createTime": CREATE_TIME,
  "updateTime": UPDATE_TIME,
  "type": "RTMP_PUSH",
  "uri":  "INPUT_STREAM_URI", # For example, "rtmp://1.2.3.4/live/b8ebdd94-c8d9-4d88-a16e-b963c43a953b",
  "tier": "HD"
}
```

```python
import argparse

from google.cloud.video import live_stream_v1
from google.cloud.video.live_stream_v1.services.livestream_service import (
    LivestreamServiceClient,
)


def get_input(
    project_id: str, location: str, input_id: str
) -> live_stream_v1.types.Input:
    """Gets an input.
    Args:
        project_id: The GCP project ID.
        location: The location of the input.
        input_id: The user-defined input ID."""

    client = LivestreamServiceClient()

    name = f"projects/{project_id}/locations/{location}/inputs/{input_id}"
    response = client.get_input(name=name)
    print(f"Input: {response.name}")

    return response
```

### Update an input endpoint

Method: `projects.locations.inputs.patch`. The example updates the video cropping fields (`preprocessingConfig.crop`); the `updateMask` query parameter names the field to update.

```bash
cat > request.json << 'EOF'
{
  "preprocessingConfig": {
    "crop": {
      "topPixels": 10,
      "bottomPixels": 10,
      "leftPixels": 5,
      "rightPixels": 5
    }
  }
}
EOF
```

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/inputs/INPUT_ID?updateMask=preprocessingConfig"
```

```python
import argparse

from google.cloud.video import live_stream_v1
from google.cloud.video.live_stream_v1.services.livestream_service import (
    LivestreamServiceClient,
)
from google.protobuf import field_mask_pb2 as field_mask


def update_input(
    project_id: str, location: str, input_id: str
) -> live_stream_v1.types.Input:
    """Updates an input.
    Args:
        project_id: The GCP project ID.
        location: The location of the input.
        input_id: The user-defined input ID."""

    client = LivestreamServiceClient()

    name = f"projects/{project_id}/locations/{location}/inputs/{input_id}"

    input = live_stream_v1.types.Input(
        name=name,
        preprocessing_config=live_stream_v1.types.PreprocessingConfig(
            crop=live_stream_v1.types.PreprocessingConfig.Crop(
                top_pixels=5,
                bottom_pixels=5,
            )
        ),
    )
    update_mask = field_mask.FieldMask(paths=["preprocessing_config"])

    operation = client.update_input(input=input, update_mask=update_mask)
    response = operation.result(600)
    print(f"Updated input: {response.name}")

    return response
```

### List input endpoints

Method: `projects.locations.inputs.list` lists all input endpoints you created in a location.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/inputs"
```

```python
import argparse

from google.cloud.video.live_stream_v1.services.livestream_service import (
    LivestreamServiceClient,
    pagers,
)


def list_inputs(project_id: str, location: str) -> pagers.ListInputsPager:
    """Lists all inputs in a location.
    Args:
        project_id: The GCP project ID.
        location: The location of the inputs."""

    client = LivestreamServiceClient()

    parent = f"projects/{project_id}/locations/{location}"
    page_result = client.list_inputs(parent=parent)
    print("Inputs:")

    responses = []
    for response in page_result:
        print(response.name)
        responses.append(response)

    return responses
```

### Delete an input endpoint

Method: `projects.locations.inputs.delete`.

```bash
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/inputs/INPUT_ID"
```

```python
import argparse

from google.cloud.video.live_stream_v1.services.livestream_service import (
    LivestreamServiceClient,
)
from google.protobuf import empty_pb2 as empty


def delete_input(project_id: str, location: str, input_id: str) -> empty.Empty:
    """Deletes an input.
    Args:
        project_id: The GCP project ID.
        location: The location of the input.
        input_id: The user-defined input ID."""

    client = LivestreamServiceClient()

    name = f"projects/{project_id}/locations/{location}/inputs/{input_id}"
    operation = client.delete_input(name=name)
    response = operation.result(600)
    print("Deleted input")

    return response
```

## Options / Props

### Request placeholders

| Name | Description |
| --- | --- |
| `PROJECT_NUMBER` | Your Google Cloud project number, shown in the **Project number** field on the IAM Settings page. |
| `LOCATION` | Location of the input endpoint; use one of the supported regions below. |
| `INPUT_ID` | User-defined identifier for the new input endpoint (the endpoint you send your input stream to). 1-63 characters, begins and ends with `[a-z0-9]`, may contain dashes (-) between characters. For example, `my-input`. |

### Supported `LOCATION` values

| Regions |
| --- |
| `us-central1`, `us-east1`, `us-east4`, `us-west1`, `us-west2`, `northamerica-northeast1`, `southamerica-east1`, `asia-east1`, `asia-east2`, `asia-south1`, `asia-northeast1`, `asia-southeast1`, `australia-southeast1`, `europe-north1`, `europe-west1`, `europe-west2`, `europe-west3`, `europe-west4` |

## Notes

- Create, update and delete create a long-running operation (LRO) you can use to track progress; see https://docs.cloud.google.com/livestream/docs/how-to/manage-long-running-operations.
- Not all fields can be updated; the supported fields are the `update_mask` list on https://docs.cloud.google.com/livestream/docs/reference/rest/v1/projects.locations.inputs/patch. The REST example uses `updateMask=preprocessingConfig`; the client library examples use `preprocessing_config`.
- The examples use `"type": "RTMP_PUSH"`; the get and list responses in the source show `"tier": "HD"`.
- Methods (API `v1`): `projects.locations.inputs.create`, `get`, `patch`, `list` and `delete`.
- Client library samples wait for the LRO with timeouts: Python `operation.result(900)` for create and `operation.result(600)` for update and delete. The Java samples carry the comment "First API call in a project can take up to 15 minutes." (create) and "First API call in a project can take up to 10 minutes." (update, delete).
- Delete is destructive: try create and delete in a disposable project first.
- Authentication: the curl examples assume you are logged in to the `gcloud` CLI (`gcloud init`, `gcloud auth login`, or Cloud Shell); client libraries use Application Default Credentials.
- Omitted forms: the source also shows PowerShell, C#, Go, Java, PHP and Ruby for every operation, Node.js for get, update, list and delete (Node.js is shown here only for create), and the JSON responses of update, list and delete (update and delete return the same operation shape as create, with `"verb": "update"` / `"verb": "delete"`; list returns an `inputs` array of input objects like the get response).
- Source: https://docs.cloud.google.com/livestream/docs/how-to/create-input-endpoints (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- Create and manage channels that use the input endpoint: https://docs.cloud.google.com/livestream/docs/how-to/create-channels
- REST reference: https://docs.cloud.google.com/livestream/docs/reference/rest/v1/projects.locations.inputs/create
- Supported regions: https://docs.cloud.google.com/livestream/docs/locations

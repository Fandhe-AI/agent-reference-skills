---
source: https://docs.cloud.google.com/livestream/docs/how-to/create-channels
---

# Create and manage Live Stream API channels

A Live Stream API channel resource represents the processor that does a user-defined "streaming" operation: it gets an input stream through an input endpoint, transcodes the input stream into multiple renditions, and publishes output live streams in certain formats in the specified location. This page covers create (HLS and H.265), get, update, start, stop, list and delete. Every create, update, start, stop and delete call returns a long-running operation (LRO).

## Signature / Usage

### Create a channel (REST)

Prerequisite: create an input endpoint first. The sample creates a channel that generates an HLS live stream consisting of a single, high-definition (1280x720) rendition. Save the request body:

```bash
cat > request.json << 'EOF'
{
  "inputAttachments": [
    {
      "key": "my-input",
      "input": "projects/PROJECT_NUMBER/locations/LOCATION/inputs/INPUT_ID"
    }
  ],
  "output": {
    "uri": "gs://BUCKET_NAME"
  },
  "elementaryStreams": [
    {
      "key": "es_video",
      "videoStream": {
        "h264": {
          "profile": "high",
          "widthPixels": 1280,
          "heightPixels": 720,
          "bitrateBps": 3000000,
          "frameRate": 30
        }
      }
    },
    {
      "key": "es_audio",
      "audioStream": {
        "codec": "aac",
        "channelCount": 2,
        "bitrateBps": 160000
      }
    }
  ],
  "muxStreams": [
    {
      "key": "mux_video_ts",
      "container": "ts",
      "elementaryStreams": ["es_video", "es_audio"],
      "segmentSettings": { "segmentDuration": "2s" }
    }
  ],
  "manifests": [
    {
      "key": "manifest_hls",
      "fileName": "main.m3u8",
      "type": "HLS",
      "muxStreams": [
        "mux_video_ts"
      ],
      "maxSegmentCount": 5
    }
  ]
}
EOF
```

Send the request:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/channels?channelId=CHANNEL_ID"
```

### Create a channel (Python)

```python
import argparse

from google.cloud.video import live_stream_v1
from google.cloud.video.live_stream_v1.services.livestream_service import (
    LivestreamServiceClient,
)
from google.protobuf import duration_pb2 as duration


def create_channel(
    project_id: str, location: str, channel_id: str, input_id: str, output_uri: str
) -> live_stream_v1.types.Channel:
    """Creates a channel.
    Args:
        project_id: The GCP project ID.
        location: The location in which to create the channel.
        channel_id: The user-defined channel ID.
        input_id: The user-defined input ID.
        output_uri: Uri of the channel output folder in a Cloud Storage bucket."""

    client = LivestreamServiceClient()
    parent = f"projects/{project_id}/locations/{location}"
    input = f"projects/{project_id}/locations/{location}/inputs/{input_id}"
    name = f"projects/{project_id}/locations/{location}/channels/{channel_id}"

    channel = live_stream_v1.types.Channel(
        name=name,
        input_attachments=[
            live_stream_v1.types.InputAttachment(
                key="my-input",
                input=input,
            ),
        ],
        output=live_stream_v1.types.Channel.Output(
            uri=output_uri,
        ),
        elementary_streams=[
            live_stream_v1.types.ElementaryStream(
                key="es_video",
                video_stream=live_stream_v1.types.VideoStream(
                    h264=live_stream_v1.types.VideoStream.H264CodecSettings(
                        profile="high",
                        width_pixels=1280,
                        height_pixels=720,
                        bitrate_bps=3000000,
                        frame_rate=30,
                    ),
                ),
            ),
            live_stream_v1.types.ElementaryStream(
                key="es_audio",
                audio_stream=live_stream_v1.types.AudioStream(
                    codec="aac", channel_count=2, bitrate_bps=160000
                ),
            ),
        ],
        mux_streams=[
            live_stream_v1.types.MuxStream(
                key="mux_video",
                elementary_streams=["es_video"],
                segment_settings=live_stream_v1.types.SegmentSettings(
                    segment_duration=duration.Duration(
                        seconds=2,
                    ),
                ),
            ),
            live_stream_v1.types.MuxStream(
                key="mux_audio",
                elementary_streams=["es_audio"],
                segment_settings=live_stream_v1.types.SegmentSettings(
                    segment_duration=duration.Duration(
                        seconds=2,
                    ),
                ),
            ),
        ],
        manifests=[
            live_stream_v1.types.Manifest(
                file_name="manifest.m3u8",
                type_="HLS",
                mux_streams=["mux_video", "mux_audio"],
                max_segment_count=5,
            ),
        ],
    )
    operation = client.create_channel(
        parent=parent, channel=channel, channel_id=channel_id
    )
    response = operation.result(600)
    print(f"Channel: {response.name}")

    return response
```

### Create a channel with H.265 output

Specify the `h265` codec in the video stream; the rest of the request body is the same as the H.264 sample above (the source repeats the same `curl` command). H.265 live streams are supported only in the regions listed under Options / Props. The video stream of the source's H.265 request body:

```text
      "videoStream": {
        "h265": {
          "widthPixels": 4096,
          "heightPixels": 2160,
          "bitrateBps": 25000000,
          "frameRate": 60
        }
      }
```

### Get channel details

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/channels/CHANNEL_ID"
```

### Update a channel

The example updates the input endpoint used by the channel. Not all fields can be updated; see the list of supported fields at the `update_mask` query parameter of `projects.locations.channels.patch`.

```bash
cat > request.json << 'EOF'
{
  "inputAttachments": [
    {
      "key": "input-primary",
      "input": "projects/PROJECT_NUMBER/locations/LOCATION/inputs/INPUT_ID"
    }
  ]
}
EOF
```

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/channels/CHANNEL_ID?updateMask=input_attachments"
```

### Start a channel

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/channels/CHANNEL_ID:start"
```

### Stop a channel

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d "" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/channels/CHANNEL_ID:stop"
```

### List channels

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/channels"
```

### Delete a channel

You must stop the channel and delete all channel events before you can delete the channel.

```bash
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/channels/CHANNEL_ID"
```

## Options / Props

### Request placeholders

| Placeholder | Description |
|-------------|-------------|
| `PROJECT_NUMBER` | Your Google Cloud project number (the **Project number** field on the IAM Settings page) |
| `LOCATION` | Location of the channel; one of the supported regions below |
| `CHANNEL_ID` | User-defined identifier for the channel; 1-63 characters, begins and ends with `[a-z0-9]`, can contain dashes (-) between characters |
| `INPUT_ID` | User-defined identifier for the input endpoint |
| `BUCKET_NAME` | Name of the Cloud Storage bucket you created to hold the live stream manifest and segment files |

### Supported regions (`LOCATION`)

| Regions |
|---------|
| `us-central1`, `us-east1`, `us-east4`, `us-west1`, `us-west2`, `northamerica-northeast1`, `southamerica-east1`, `asia-east1`, `asia-east2`, `asia-south1`, `asia-northeast1`, `asia-southeast1`, `australia-southeast1`, `europe-north1`, `europe-west1`, `europe-west2`, `europe-west3`, `europe-west4` |

### H.265 supported regions (table in the source)

| Region description | Region name |
|---|---|
| Iowa, USA | `us-central1` |
| South Carolina, USA | `us-east1` |
| Oregon, USA | `us-west1` |
| Mumbai | `asia-south1` |
| Tokyo | `asia-northeast1` |
| Singapore | `asia-southeast1` |
| Belgium | `europe-west1` |
| London | `europe-west2` |
| Netherlands | `europe-west4` |

## Notes

- Source: https://docs.cloud.google.com/livestream/docs/how-to/create-channels (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The H.265 fence is an excerpt: only the `videoStream` object of the source's H.265 request body is shown; the rest of that body (input attachment, output, audio stream, mux stream, manifest) is the same as the H.264 body above.
- REST methods (API `v1`, host `livestream.googleapis.com`): `projects.locations.channels.create`, `get`, `patch`, `start`, `stop`, `list` and `delete`.
- Create, update, start, stop and delete return an LRO (`"done": false` with `metadata.verb` `create` / `update` / `start` / `stop` / `delete`); see https://docs.cloud.google.com/livestream/docs/how-to/manage-long-running-operations. The REST samples do not poll it; check it before relying on the result. The Python samples wait with `operation.result(...)`.
- Source inconsistency: the H.265 region table lists `us-east1` but not `asia-east1`, while the H.265 REST `LOCATION` list names `us-central1`, `us-west1`, `asia-east1`, `asia-south1`, `asia-northeast1`, `asia-southeast1`, `europe-west1`, `europe-west2`, `europe-west4` (no `us-east1`). Both are reproduced as written; verify the region before creating an H.265 channel.
- Server behavior: the server creates a part of the video pipeline when the `channels.start` request is received and releases a part of the video pipeline when the `channels.stop` request is received. Try the whole create / start / stop / delete cycle in a disposable project first.
- Delete is destructive: the channel must be stopped and all channel events deleted first (https://docs.cloud.google.com/livestream/docs/how-to/create-channel-events). Try it in a disposable project first.
- The get-channel response example in the source (not reproduced) contains `"activeInput"`, defaulted fields such as `gopDuration`, `vbvSizeBits`, `entropyCoder`, `channelLayout`, `sampleRateHertz`, `segmentKeepDuration` and `"streamingState": "STOPPED"`; it also has a trailing comma in a `muxStreams` array, so it is not valid JSON. The list response lists channels with `name`, `createTime`, `updateTime`, `activeInput` and `output`.
- By default the channel platform logs for the API are deactivated; enable them to debug (https://docs.cloud.google.com/livestream/docs/how-to/logging#activate_platform_logging).
- The Java sample comment states "First API call in a project can take up to 10 minutes." and waits up to 10 minutes.
- The REST samples send an access token through `$(gcloud auth print-access-token)`; the client library samples use Application Default Credentials. The output bucket and its access control are covered by `gcp-storage`.
- Omitted forms: the source also shows PowerShell, C#, Go, Java, Node.js, PHP and Ruby for each operation, and Python for get / update / start / stop / list / delete. Those Python samples call `client.update_channel(channel=channel, update_mask=update_mask)` and `client.stop_channel(name=name)` / `client.delete_channel(name=name)` with `operation.result(600)`, and `client.start_channel(name=name)` with `operation.result(900)`; the create sample above uses `operation.result(600)`.

## Related

- [Create input endpoints](https://docs.cloud.google.com/livestream/docs/how-to/create-input-endpoints)
- [Create and manage channel events](https://docs.cloud.google.com/livestream/docs/how-to/create-channel-events)
- [Manage long-running operations](https://docs.cloud.google.com/livestream/docs/how-to/manage-long-running-operations)
- [Supported regions](https://docs.cloud.google.com/livestream/docs/locations)

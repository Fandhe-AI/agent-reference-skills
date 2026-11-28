---
source: https://docs.cloud.google.com/livestream/docs/how-to/create-channel-clips
---

# Create and manage Live Stream API channel clips

A channel clip is a sub-resource of a channel. A channel clip creates video on demand (VOD) files from a live stream and saves them to Cloud Storage. This page covers create, get, list and delete with the REST API (`v1`). The channel must have a retention config before a clip can be created.

## Signature / Usage

### Create a channel clip

Start the channel and start streaming content to it before creating a channel clip. The method is `projects.locations.channels.clips.create`.

```bash
cat > request.json << 'EOF'
{
  "outputUri": "gs://BUCKET_NAME",
  "clipManifests":[
    {
      "manifestKey": "manifest_hls"
    }
  ],
  "slices":[
    {
      "timeSlice": {
        "markinTime": "MARK_IN_TIME",
        "markoutTime": "MARK_OUT_TIME"
      }
    }
  ]
}
EOF
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/channels/CHANNEL_ID/clips?clipId=CLIP_ID"
```

The response is a long-running operation (LRO) that tracks the request:

```text
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/operations/OPERATION_ID",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.video.livestream.v1.OperationMetadata",
    "createTime": CREATE_TIME,
    "target": "projects/PROJECT_NUMBER/locations/LOCATION/channels/CHANNEL_ID/clips/CLIP_ID",
    "verb": "create",
    "requestedCancellation": false,
    "apiVersion": "v1"
  },
  "done": false
}
```

### Get channel clip details

Method `projects.locations.channels.clips.get`.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/channels/CHANNEL_ID/clips/CLIP_ID"
```

```text
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION/channels/CHANNEL_ID/clips/CLIP_ID",
  "createTime": CREATE_TIME,
  "startTime": START_TIME,
  "updateTime": UPDATE_TIME,
  "state": "SUCCEEDED",
  "outputUri": "gs://BUCKET_NAME",
  "slices": [
    {
      "timeSlice": {
        "markinTime": "MARK_IN_TIME",
        "markoutTime": "MARK_OUT_TIME"
      }
    }
  ],
  "features": {},
  "clipManifests": [
    {
      "manifestKey": "manifest_hls",
      "outputUri": "gs://BUCKET_NAME/main.m3u8"
    }
  ]
}
```

### List channel clips

Method `projects.locations.channels.clips.list` lists all clips created for a channel.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/channels/CHANNEL_ID/clips"
```

### Delete a channel clip

Method `projects.locations.channels.clips.delete`. It only deletes the clipping task.

```bash
curl -X DELETE \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/channels/CHANNEL_ID/clips/CLIP_ID"
```

## Options / Props

### Placeholders

| Name | Description |
|------|-------------|
| `PROJECT_NUMBER` | Google Cloud project number (the **Project number** field on the IAM Settings page) |
| `LOCATION` | Location of the channel; one of the supported regions below |
| `CHANNEL_ID` | User-defined identifier for the channel |
| `CLIP_ID` | User-defined identifier for the VOD clip |
| `MARK_IN_TIME` | Mark-in Unix epoch time in the original live stream manifest; RFC3339 UTC "Zulu" format (for example, `2014-10-02T15:01:23Z`) |
| `MARK_OUT_TIME` | Mark-out Unix epoch time in the original live stream manifest; RFC3339 UTC "Zulu" format (for example, `2014-10-02T15:01:23Z`) |
| `BUCKET_NAME` | Cloud Storage bucket for the VOD clip manifest and segment files; can be the live stream bucket or a different one; a directory name can be appended (for example `my-bucket/vod-clip`) |

### Supported regions

| `LOCATION` values |
|-------------------|
| `us-central1`, `us-east1`, `us-east4`, `us-west1`, `us-west2`, `northamerica-northeast1`, `southamerica-east1`, `asia-east1`, `asia-east2`, `asia-south1`, `asia-northeast1`, `asia-southeast1`, `australia-southeast1`, `europe-north1`, `europe-west1`, `europe-west2`, `europe-west3`, `europe-west4` |

## Notes

- Prerequisites: create an input endpoint, then create a channel with a `retentionConfig` (see the retention config reference of the Live Stream REST `v1` `Channel` resource).
- Only the most recent 1000 clip job records per channel are available through `projects.locations.channels.clips.get`; older clip job records are removed.
- You must manage the generated clip files in `outputUri`; the Live Stream API does not delete them from Cloud Storage. `clips.delete` removes only the clipping task, not the VOD resources in the bucket.
- Delete is destructive: try it in a disposable project first.
- Create and delete return an LRO; see "Manage long-running operations" (https://docs.cloud.google.com/livestream/docs/how-to/manage-long-running-operations).
- The source also shows PowerShell (`Invoke-WebRequest`) variants of every request, and the JSON responses of list and delete (omitted here). The list response has a `clips` array of the same objects as the get response.
- Source: https://docs.cloud.google.com/livestream/docs/how-to/create-channel-clips (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [live-to-vod.md](./live-to-vod.md)
- [create-dvr-session.md](./create-dvr-session.md)

---
source: https://docs.cloud.google.com/livestream/docs/how-to/create-dvr-session
---

# Create a DVR session from a live stream

How to create a digital video recorder (DVR) session from a live stream with the Live Stream API (REST `v1`). A DVR session can be viewed during the live stream as well as after it ends. The source walks through creating an input endpoint, creating a channel with `retentionConfig`, starting it, sending a test stream, creating the DVR session and checking the bucket; this page keeps the DVR-specific parts and points to the input endpoint and channel pages for the rest.

## Signature / Usage

### Prepare the input endpoint and the channel

Create an input endpoint and copy the `uri` field of its details as `INPUT_STREAM_URI` (https://docs.cloud.google.com/livestream/docs/how-to/create-input-endpoints). Create a channel with the HLS request body shown on https://docs.cloud.google.com/livestream/docs/how-to/create-channels, adding the two fragments below, then start the channel (https://docs.cloud.google.com/livestream/docs/how-to/create-channels#start_channel).

To enable the creation of DVR sessions, add the `retentionConfig` object to the channel configuration (fragment from the source):

Adapted (not in the official docs): `retentionWindowDuration` is written as the REST JSON Duration string `"86400s"` instead of the source's `{"seconds": 86400}` object.

```text
"retentionConfig": {
  "retentionWindowDuration": "86400s"
},
```

Specify a `key` for the manifest; the DVR session refers to this key. Only HLS manifests are supported (fragment as written in the source):

```text
"manifests": [
{
  ...
  "key": "manifest_hls"
}
```

In a new terminal window, send the test stream to `INPUT_STREAM_URI`:

```bash
ffmpeg -re -f lavfi -i "testsrc=size=1280x720 [out0]; sine=frequency=500 [out1]" \
  -acodec aac -vcodec h264 -f flv INPUT_STREAM_URI
```

### Create a DVR session

Method `projects.locations.channels.dvrSessions.create`. Several time sections can be combined by adding `timeInterval` objects to `dvrWindows`. Example fragment from the source:

```text
"dvrManifests": [
  {
    "manifestKey": "manifest_hls"
  }
],
"dvrWindows": [
  {
    "timeInterval": {
      "startTime": "2022-07-08T23:03:20.000Z",
      "endTime": "2022-07-08T23:04:20.000Z"
    }
  },
  {
    "timeInterval": {
      "startTime": "2022-07-08T23:05:20.000Z",
      "endTime": "2022-07-08T23:06:20.000Z"
    }
  }
]
```

```bash
cat > request.json << 'EOF'
{
  "dvrManifests":[
    {
      "manifestKey": "manifest_hls"
    }
  ],
  "dvrWindows":[
    {
      "timeInterval": {
        "startTime": "INTERVAL_START_TIME",
        "endTime": "INTERVAL_END_TIME"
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
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/channels/CHANNEL_ID/dvrSessions?dvr_session_id=DVR_SESSION_ID"
```

### Get the DVR session

Method `projects.locations.channels.dvrSessions.get`.

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://livestream.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION/channels/CHANNEL_ID/dvrSessions/DVR_SESSION_ID"
```

The `state` field shows the session state; `PENDING` means the session is waiting to be processed (for example, waiting for the channel to start):

```text
{
  ...
  "state": "PENDING" // DVR session is waiting to be processed (for example, it is waiting for the channel to start)
  ...
}
```

### Play the DVR session (Shaka Player)

Source steps: make the bucket publicly readable, enable CORS with this JSON file, then apply it.

Adapted (not in the official docs): the CORS origin is written without the source's trailing slash.

```json
[
  {
    "origin": ["https://shaka-player-demo.appspot.com"],
    "responseHeader": ["Content-Type", "Range"],
    "method": ["GET", "HEAD"],
    "maxAgeSeconds": 3600
  }
]
```

```bash
gcloud storage buckets update gs://BUCKET_NAME --cors-file=JSON_FILE_NAME.json
```

## Options / Props

### DVR session rules (from the source's "Note the following" list)

| Item | Rule |
|------|------|
| `dvrWindows` | Each DVR session must contain at least one `timeInterval` in `dvrWindows` |
| `dvrManifests.manifestKey` | Must refer to a defined HLS manifest in the DVR session's parent channel; the URI of the generated DVR manifest is returned in `dvrManifests.outputUri`, in the path specified by the channel's `outputUri` field |
| `dvrManifests` | Supports only one manifest per request; to generate multiple manifests for the same DVR windows, split the manifests into multiple DVR sessions |
| `timeInterval` set | Non-overlapping and in chronological order; `startTime` earlier than `endTime` in every `timeInterval` |
| Timeline | `startTime` and `endTime` refer to the live stream timeline; if embedded timecode is enabled for the manifest, the timeline is based on the embedded timecode provided in the input stream and may differ from the wall clock |
| Max duration | The maximum total duration for the DVR window is 24 hours |
| Empty `endTime` | The `endTime` of the last `timeInterval` in `dvrWindows` can be left empty; it is then calculated to maximize the DVR session duration (a total duration of 24 hours) |
| Future windows | DVR windows can cover any time range, including the future; the number of DVR sessions with `dvrWindows` extending to a future time is limited to one |
| Past windows | No limit on the number of DVR sessions where all DVR windows are strictly in the past |

### Supported regions

| Regions |
|---------|
| `us-central1`, `us-east1`, `us-east4`, `us-west1`, `us-west2`, `northamerica-northeast1`, `southamerica-east1`, `asia-east1`, `asia-east2`, `asia-south1`, `asia-northeast1`, `asia-southeast1`, `australia-southeast1`, `europe-north1`, `europe-west1`, `europe-west2`, `europe-west3`, `europe-west4` |

## Notes

- DVR sessions vs channel clips (source): DVR sessions save the DVR manifest in the same location as the live stream segments (no additional copying to Cloud Storage), the DVR manifest is similar to the live stream manifest but longer, and it is deleted along with the segment files when the retention window expires; DVR sessions can cover past, current and future content (follow a live stream or be scheduled); typical use is DVR capabilities for live events (a viewer joins one hour late and views with a one hour lag). Channel clips copy the clip manifest and segment files to a user-specified directory so they are not deleted when the retention window expires; only past content can be clipped; typical use is archiving a live stream as a VOD file indefinitely.
- Retention window: "The retention window is limited to 30 days. After the retention window has passed, the segment files, live stream manifest, and DVR manifest are automatically deleted from Cloud Storage. You can't create DVR sessions using deleted segments." The deletion process is asynchronous and may take up to 24 hours to complete. The retention window begins at the time the segment is created in Cloud Storage.
- Input and channel IDs: 1-63 characters, begin and end with `[a-z0-9]`, and can contain dashes (-) between characters. `INTERVAL_START_TIME` / `INTERVAL_END_TIME` use RFC3339 UTC "Zulu" timestamps (for example, `2014-10-02T15:01:23Z`).
- Bucket contents: a top-level DVR manifest named like the channel's `manifests.fileName` (for example `main.m3u8`) and a subdirectory per `muxStreams.key` (for example `mux_video_ts`) with a playlist (for example `index-1.m3u8`).
- Ad breaks: if an ad break event was created for the live stream, the DVR session contains the ad segments as they appear in the live stream.
- Permissive: the playback steps make the Cloud Storage bucket publicly readable and allow CORS `GET` / `HEAD` from `https://shaka-player-demo.appspot.com`; use a disposable bucket for the demo. For a CDN the source points to the Media CDN quickstart (https://docs.cloud.google.com/media-cdn/docs/quickstart); Media CDN is covered by `gcp-load-balancing`, bucket access by `gcp-storage`.
- The source's walkthrough has no stop or clean-up step; for stopping a channel see https://docs.cloud.google.com/livestream/docs/how-to/create-channels#stop_channel. Try the walkthrough in a disposable project first.
- The channel create, start and DVR session create calls return an LRO; see https://docs.cloud.google.com/livestream/docs/how-to/manage-long-running-operations.
- The get response in the source (omitted) contains `name`, `createTime`, `startTime`, `updateTime`, `"state": "SUCCEEDED"`, `dvrManifests` (`manifestKey` and an `outputUri` such as `gs://BUCKET_NAME/dvr/DVR_SESSION_ID/main.m3u8`) and `dvrWindows`.
- The DVR create request keeps the source's query parameter spelling `dvr_session_id` (the clip create request uses `clipId`); no local Discovery document exists for Live Stream to check it.
- Omitted: the source's full input endpoint, channel and start requests (the channel body is the create-channels body with the two fragments above), PowerShell variants and the JSON responses of the other calls.
- Corrected from the official docs: the source writes `"retentionWindowDuration": { "seconds": 86400 }` (in the fragment and in its full channel request bodies). The REST reference gives `retentionWindowDuration` as `string (google.protobuf.Duration format)`, "A duration in seconds with up to nine fractional digits, ending with 's'" (https://docs.cloud.google.com/livestream/docs/reference/rest/v1/projects.locations.channels#RetentionConfig, retrieved 2026-11-28), and the source's create-channels page writes other Duration fields as strings (`"segmentDuration": "2s"`), so the value is `"86400s"` (24 hours).
- Corrected from the official docs: the source's CORS file sets `"origin": ["https://shaka-player-demo.appspot.com/"]`. An origin is a scheme, host and port only (RFC 6454) and the browser's `Origin` header carries no path or trailing slash; the Cloud Storage troubleshooting page says "the scheme, host, and port of the values must match exactly" (https://docs.cloud.google.com/storage/docs/troubleshooting, retrieved 2026-11-28), so the slash is dropped.
- Source: https://docs.cloud.google.com/livestream/docs/how-to/create-dvr-session (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [live-to-vod.md](./live-to-vod.md)
- [create-channel-clips.md](./create-channel-clips.md)

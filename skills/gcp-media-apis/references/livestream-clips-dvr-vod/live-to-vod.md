---
source: https://docs.cloud.google.com/livestream/docs/how-to/live-to-vod
---

# Create VOD clips from a live stream

How to create video on demand (VOD) clips from a live stream with the Live Stream API (REST `v1`). VOD clips (also known as channel clips) are made up of HLS manifest files and segment files saved from a live stream. Only HLS manifests are supported. The source walks through creating an input endpoint, creating a channel with `retentionConfig`, starting it, sending a test stream, creating and getting the clip and checking the bucket; this page keeps the clip-specific parts and points to the other pages for the repeated requests.

## Signature / Usage

### Prepare the input endpoint and the channel

Create an input endpoint and copy the `uri` field of its details as `INPUT_STREAM_URI` (https://docs.cloud.google.com/livestream/docs/how-to/create-input-endpoints). The sample channel generates an HLS live stream with a single, high-definition (1280x720) rendition: use the HLS request body shown on https://docs.cloud.google.com/livestream/docs/how-to/create-channels, adding the two fragments below, then start the channel (https://docs.cloud.google.com/livestream/docs/how-to/create-channels#start_channel).

To enable the creation of VOD clips, add the `retentionConfig` object to the channel configuration (fragment from the source):

Adapted (not in the official docs): `retentionWindowDuration` is written as the REST JSON Duration string `"86400s"` instead of the source's `{"seconds": 86400}` object.

```text
"retentionConfig": {
  "retentionWindowDuration": "86400s"
},
```

Specify a key for the manifest; the clip request refers to this key. Only HLS manifests are supported (fragment as written in the source):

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

### Create a VOD clip

Use `outputUri` for the location in which to save the clips and clip manifest file in Cloud Storage (the same bucket as the live stream manifest or a different bucket; a directory name can be appended, for example `my-bucket/vod-clip`). Use `clipManifests.manifestKey` for the manifest to save clips from (`manifest_hls` in the example channel). Use `outputType` for one of the supported clip output formats: `MANIFEST` (default) or `MP4`. Several time sections can be combined into one clip by adding `timeSlice` objects to the `slices` array. Example fragment from the source:

```text
"outputUri": "gs://my-bucket",
"clipManifests":[
  {
    "manifestKey": "manifest_hls"
  }
],
"slices":[
  {
    "timeSlice": {
      "markinTime": "2022-07-08T23:03:20.000Z",
      "markoutTime": "2022-07-08T23:04:20.000Z"
    }
  },
  {
    "timeSlice": {
      "markinTime": "2022-07-08T23:05:20.000Z",
      "markoutTime": "2022-07-08T23:06:20.000Z"
    }
  }
]
```

The full create request (`projects.locations.channels.clips.create`, `POST .../channels/CHANNEL_ID/clips?clipId=CLIP_ID`) and the get request (`projects.locations.channels.clips.get`) are the same as on [create-channel-clips.md](./create-channel-clips.md). The get response should contain `"state": "SUCCEEDED"`; the generated manifest is at the URI in `clipManifests.outputUri`, and its file name is the same as the parent channel's `manifests.fileName`.

### Play the clip (Shaka Player)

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

### Clip rules (from the source's "Note the following" list)

| Item | Rule |
|------|------|
| `slices` | Each clip must contain at least one `timeSlice` in `slices` |
| `clipManifests.manifestKey` | Must refer to a defined HLS manifest in the clip's parent channel; the URI of the generated clip manifest is returned in `clipManifests.outputUri`, in the path specified by the clip's `outputUri` field |
| `clipManifests` | Supports only one manifest per request; to generate multiple manifests for the same clip job, split the manifests into multiple clip job requests |
| Homogenous slices | Every element of `slices` must be of type `timeSlice` |
| `timeSlice` set | Non-overlapping and in chronological order; `markinTime` earlier than `markoutTime` in every `timeSlice` |
| Mark-in | If the latest `markinTime` of a clip is earlier than the channel start time or the start of the retention window, the mark-in time is set to the later of the two |
| Mark-out | If the latest `markoutTime` is later than the channel stop time, it is set to the channel stop time; if it is later than the current system wall clock time, it is set to the time that the API actually starts the clipping task |
| Max duration | `MANIFEST` output type: 24 hours; `MP4` output type: 6 hours |

### Supported regions

| Regions |
|---------|
| `us-central1`, `us-east1`, `us-east4`, `us-west1`, `us-west2`, `northamerica-northeast1`, `southamerica-east1`, `asia-east1`, `asia-east2`, `asia-south1`, `asia-northeast1`, `asia-southeast1`, `australia-southeast1`, `europe-north1`, `europe-west1`, `europe-west2`, `europe-west3`, `europe-west4` |

## Notes

- VOD clips vs DVR sessions (source): channel clips copy the clip manifest and segment files to a user-specified directory so they are not deleted when the retention window expires; only past content can be clipped (live clips and scheduling future clips are not supported); typical use is archiving a live stream as a VOD file indefinitely. DVR sessions save the DVR manifest in the same location as the live stream segments (no additional copying), the manifest is deleted along with the segments when the retention window expires, and they can cover past, current and future content; typical use is DVR capabilities for live events (join one hour late and view with a one hour lag).
- Retention window: "The retention window is limited to 30 days. After the retention window has passed, the live stream segment files and manifest file are automatically deleted from Cloud Storage. (The VOD clip manifest and its associated segment files are not automatically deleted.) You can't create VOD clips using deleted segments." The deletion process is asynchronous and may take up to 24 hours to complete. The retention window begins at the time the segment is created in Cloud Storage.
- Only the most recent 1000 clip job records per channel are available through `clips.get`; older records are removed. You must manage the generated clip files; the Live Stream API does not delete them from Cloud Storage.
- Input and channel IDs: 1-63 characters, begin and end with `[a-z0-9]`, and can contain dashes (-) between characters.
- Bucket contents: a top-level manifest named like the channel's `manifests.fileName` (for example `main.m3u8`), a directory per `muxStreams.key` (for example `mux_video_ts`) with a playlist (for example `index-1.m3u8`) and a `YYYYMMDDTHHMMSSZ` directory (for example `20220708T203309Z/`) with `segment-number.ts` files.
- Ad breaks: VOD clips do not contain ads; ad breakpoints are replaced by the tags `#EXT-X-CUE-OUT: AD_BREAK_DURATION` and `#EXT-X-CUE-IN`. Slates at the start or end of a clip are removed; slates within the stream, surrounded by live stream content, are retained.
- Permissive: the playback steps make the Cloud Storage bucket publicly readable and allow CORS `GET` / `HEAD` from `https://shaka-player-demo.appspot.com`; use a disposable bucket for the demo. For a CDN the source points to the Media CDN quickstart (https://docs.cloud.google.com/media-cdn/docs/quickstart); Media CDN is covered by `gcp-load-balancing`, bucket access by `gcp-storage`.
- The source's walkthrough has no stop or clean-up step; for stopping a channel see https://docs.cloud.google.com/livestream/docs/how-to/create-channels#stop_channel. Try the walkthrough in a disposable project first.
- The channel create, start and clip create calls return an LRO; see https://docs.cloud.google.com/livestream/docs/how-to/manage-long-running-operations.
- Omitted: the source's full input endpoint, channel, start, clip create and clip get requests (repeated on the pages linked above), PowerShell variants and the JSON responses of each call.
- Corrected from the official docs: the source writes `"retentionWindowDuration": { "seconds": 86400 }` (in the fragment and in its full channel request bodies). The REST reference gives `retentionWindowDuration` as `string (google.protobuf.Duration format)`, "A duration in seconds with up to nine fractional digits, ending with 's'" (https://docs.cloud.google.com/livestream/docs/reference/rest/v1/projects.locations.channels#RetentionConfig, retrieved 2026-11-28), and the source's create-channels page writes other Duration fields as strings (`"segmentDuration": "2s"`), so the value is `"86400s"` (24 hours).
- Corrected from the official docs: the source's CORS file sets `"origin": ["https://shaka-player-demo.appspot.com/"]`. An origin is a scheme, host and port only (RFC 6454) and the browser's `Origin` header carries no path or trailing slash; the Cloud Storage troubleshooting page says "the scheme, host, and port of the values must match exactly" (https://docs.cloud.google.com/storage/docs/troubleshooting, retrieved 2026-11-28), so the slash is dropped.
- Source: https://docs.cloud.google.com/livestream/docs/how-to/live-to-vod (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-channel-clips.md](./create-channel-clips.md)
- [create-dvr-session.md](./create-dvr-session.md)

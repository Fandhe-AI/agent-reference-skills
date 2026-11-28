---
source: https://docs.cloud.google.com/transcoder/docs/concepts/overview
---

# Transcoder API Overview

Technical overview of the Transcoder API: features, limits, terminology and concepts. The API is a REST and RPC API for submitting, monitoring and managing transcoding jobs in Google Cloud. Media assets are uploaded to Cloud Storage first, and the API saves the resulting media back to Cloud Storage after a job is processed.

The service is designed for asynchronous work. It does not provide strong guarantees around the timing of job processing and is therefore unsuitable for interactive applications where a user waits for the result.

## Signature / Usage

### Create a job with the default template

The source page has no code block. The snippet below is the gcloud form of creating a job; by default the API applies the preset template `preset/web-hd` to populate the job configuration.

```bash
gcloud transcoder jobs create \
  --input-uri="gs://STORAGE_BUCKET_NAME/STORAGE_INPUT_VIDEO" \
  --location=LOCATION \
  --output-uri="gs://STORAGE_BUCKET_NAME/STORAGE_OUTPUT_FOLDER/"
```

### Features

- Output in different container formats: MPEG-4 (MP4), Dynamic Adaptive Streaming over HTTP (DASH, also known as MPEG-DASH) and HTTP Live Streaming (HLS).
- Output at different bitrates and resolutions, including audio-only output.
- Conversion to a high dynamic range (HDR) format.
- Programmatic enhancement: crop video dimensions; insert overlay images or animations.
- Low-level encoding parameters, such as the bitrate; remixing existing media with comprehensive edit lists.
- Job mode: low-latency interactive mode or batch mode.
- Audio loudness normalization (`Audio.lufs`), output encryption for digital rights management and content protection, ad keyframes for video player clients, thumbnails from a generated spritesheet of video frames, and job templates to save and reuse configurations.

### Job modes

- Interactive (default): job processing starts as soon as possible, with more granular control over which jobs run first. The concurrent job count quota controls how many jobs run concurrently; after it is reached, any jobs you try to start are rejected.
- Batch: for many jobs whose processing latency is less critical. You can set a job processing priority (`batch_mode_priority`). Jobs with the same priority are put in a first-in, first-out queue with job state `PENDING` and move to `RUNNING` when executed. The batch pending job count quota controls how many jobs are queued (after it is reached, jobs you try to start are rejected); the batch concurrent job count quota controls how many run concurrently.
- Both modes can be used at the same time; one mode does not have priority over the other.

## Options / Props

### Supported containers for content encryption

| Streaming protocol | Container | DRM system | Encryption scheme |
|---|---|---|---|
| HLS | TS | ClearKey | aes128 |
| HLS | TS | FairPlay | sampleAes |
| HLS | fMP4 | FairPlay | mpegCenc cbcs only |
| MPEG-DASH | fMP4 | Widevine | mpegCenc cenc or cbcs |
| MPEG-DASH | fMP4 | PlayReady | mpegCenc cenc or cbcs |

### Limits per transcoding job

| Limit | Value |
|---|---|
| Maximum input width | 4096 px |
| Maximum input height | 4096 px |
| Maximum output width | 4096 px |
| Maximum output height | 2160 px |
| Total output size | 400 GB |
| Maximum `EditList` duration | 24 hours |
| Maximum number of video streams | 70 |
| Maximum number of audio streams | 50 |
| Maximum number of text streams | 50 |
| Maximum number of mux streams | 100 |
| Maximum number of manifests | 100 |
| Maximum number of spritesheets | 10 |

## Notes

- Source: https://docs.cloud.google.com/transcoder/docs/concepts/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/transcoder/docs/transcode-video
- Default template `preset/web-hd` outputs: `manifest.m3u8` (primary HLS playlist referencing `media-hd.m3u8` with segment `media-hd0000000000.ts` and `media-sd.m3u8` with segment `media-sd0000000000.ts`), `manifest.mpd` (MPEG-DASH playlist referencing `audio-only0000000000.m4s`, `video-only-hd0000000000.m4s` and `video-only-sd0000000000.m4s`), `sd.mp4` (standalone standard definition video) and `hd.mp4` (standalone high definition video). You can create your own job templates and specify them when creating jobs.
- Job: the basic unit of work, processed asynchronously in a region. Its lifecycle is prepare (download, analyze, validate inputs), transcode, and package (stitch, multiplex, upload outputs to Cloud Storage). The job state is updated; errors are reported in the `error` field.
- Job configuration: settings such as edit lists and where to insert ad break tags in an output manifest; reusable as job templates in a Google Cloud region.
- Container: a wrapper describing the relationship between the components of a multiplexed stream; the API defines it with `MuxStreams`, and each container includes `ElementaryStreams` (encodings of the video, audio and caption text tracks). Elementary streams must be packaged before mapping and sharing them to different output formats.
- Manifest: configured with a file name, a list of multiplexed streams and a type, which must be either HLS or MPEG-DASH.
- Edit list: a sequence of edits as a timeline for the output; an edit atom defines the start and end offsets of stream segments; audio and text atoms map an elementary stream to an edit list.
- Ad break: the API supports an ad break keyframe in the job configuration; it does not insert or play ads or stop media playback; video player clients handle the keyframe.
- Entropy encoding: CAVLC or CABAC. Rate control mode: CRF (constant quality; for archival) or VBR (reduces file size; for streaming). Preprocessing configuration: cropping or padding before transcoding. Text stream: closed captions or subtitles. ABR ladder: the set of bitrates, resolutions and codecs for the same content.
- Access control is based on IAM; see [access-control.md](./access-control.md).
- Cloud Storage is covered by `gcp-storage`; IAM in general by `gcp-foundation`.

## Related

- [transcode-video.md](./transcode-video.md)
- [before-you-begin.md](./before-you-begin.md)
- [access-control.md](./access-control.md)
- [create-pub-sub.md](./create-pub-sub.md)

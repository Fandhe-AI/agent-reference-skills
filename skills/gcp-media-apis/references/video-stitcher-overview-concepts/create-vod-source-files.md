---
source: https://docs.cloud.google.com/video-stitcher/docs/create-vod-source-files
---

# Create VOD Source Files

If you do not have your own video-on-demand (VOD) asset, you can optionally use the Transcoder API to create a VOD manifest and segment files for the Video Stitcher API. The manifest is used as the source URI in a VOD config. Both DASH and HLS formats are supported.

## Signature / Usage

### Transcoder API job config (excerpt)

The source gives one ad-hoc Transcoder API job config that writes HLS (`manifest.m3u8`) and DASH (`manifest.mpd`) output with individual segments. The following is an excerpt of it: the last mux stream (`audio_only`) and the `manifests` list. Left out before it: the start of the object (`config`, `inputs`, `output`, `editList`), the `elementaryStreams` list and the other nine `muxStreams` entries; their values are listed in Notes. Left out after it: the closing braces of `config` and of the whole object. The full config is on the source page.

```text
      {
        "key":"audio_only",
        "container":"fmp4",
        "elementaryStreams":[
          "audio_stereo"
        ],
        "segmentSettings":{
          "segmentDuration":"6s",
          "individualSegments":true
        }
      }
    ],
    "manifests":[
      {
        "type":"HLS",
        "fileName":"manifest.m3u8",
        "muxStreams":[
          "media_hd",
          "media_sd",
          "media_sd_low"
        ]
      },
      {
        "type":"DASH",
        "fileName":"manifest.mpd",
        "muxStreams":[
          "video_only_hd",
          "video_only_sd",
          "video_only_sd_low",
          "audio_only"
        ]
      }
    ]
```

## Notes

- Make sure `individualSegments` is set to `true` in the job config.
- Left-out part of the job config: `inputs` has one input with `"key":"input0"` and `"uri":"gs://STORAGE_BUCKET_NAME/STORAGE_INPUT_VIDEO"`; `output.uri` is `gs://STORAGE_BUCKET_NAME/STORAGE_OUTPUT_FOLDER/`; `editList` has one atom `atom0` with inputs `input0`.
- Left-out `elementaryStreams`: `video_hd` (`h264`, `heightPixels` 720, `widthPixels` 1280, `bitrateBps` 5000000), `video_sd` (`h264`, `heightPixels` 432, `widthPixels` 768, `bitrateBps` 1100000), `video_sd_low` (`h264`, `heightPixels` 360, `widthPixels` 640, `bitrateBps` 365000), all with `pixelFormat` `yuv420p` and `frameRate` 25; `audio_stereo` (`audioStream`, `codec` `aac`, `bitrateBps` 64000, `channelCount` 2, `channelLayout` `fl`, `fr`, `sampleRateHertz` 48000).
- Left-out `muxStreams`: `hd`, `sd`, `sd_low` (container `mp4`, each video stream with `audio_stereo`), `media_hd`, `media_sd`, `media_sd_low` (container `ts`, each video stream with `audio_stereo`), `video_only_hd`, `video_only_sd`, `video_only_sd_low` (container `fmp4`, video only). Every mux stream has `segmentSettings` with `"segmentDuration":"6s"` and `"individualSegments":true`.
- You need to enable the Transcoder API in your project. See https://docs.cloud.google.com/transcoder/docs/how-to/before-you-begin and https://docs.cloud.google.com/transcoder/docs/how-to/jobs#create_jobs_ad_hoc
- The job config is submitted to the Transcoder API; the Transcoder API is covered in the same `gcp-media-apis` skill. Running the job starts a Transcoder API job; try it in a disposable project first.
- Source: https://docs.cloud.google.com/video-stitcher/docs/create-vod-source-files (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-vod-configs.md](./create-vod-configs.md)
- [before-you-begin.md](./before-you-begin.md)

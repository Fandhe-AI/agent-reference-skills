---
source: https://docs.cloud.google.com/livestream/docs/how-to/livestream-configurations
---

# Live Stream Configurations: Multiple Bitrate Streams

During channel creation you can create advanced channel configurations that support multiple bitrates, resolutions, and frame rates. This page holds the multiple bitrate example of the live stream configurations page; the other features of that page are in [livestream-configurations.md](./livestream-configurations.md).

## Signature / Usage

### Multiple bitrate streams (channel creation)

The following configuration includes two `muxStream`s in the output, one at 360p with a frame rate of 30 FPS (`mux_video_360p30`) and another at 720p with a frame rate of 60 FPS (`mux_video_720p60`). It also supports multiple audio bitrates. See the recommended bitrates in [best-practices.md](./best-practices.md).

```json
{
  "inputAttachments":[
    {
      "key":"input-primary",
      "input": "projects/PROJECT_NUMBER/locations/LOCATION/inputs/INPUT_ID"
    }
  ],
  "output":{
    "uri": "gs://BUCKET_NAME"
  },
  "elementaryStreams": [
    {
      "key": "es_video_720p60",
      "videoStream": {
        "h264": {
          "profile": "high",
          "heightPixels": 720,
          "widthPixels": 1280,
          "bitrateBps": 5500000,
          "frameRate": 60
        }
      }
    },
    {
      "key": "es_video_360p30",
      "videoStream": {
        "h264": {
          "profile": "high",
          "heightPixels": 360,
          "widthPixels": 640,
          "bitrateBps": 400000,
          "frameRate": 30
        }
      }
    },
    {
      "key": "es_audio_160k",
      "audioStream": {
        "codec": "aac",
        "channelCount": 2,
        "bitrateBps": 160000
      }
    },
    {
      "key": "es_audio_64k",
      "audioStream": {
        "codec": "aac",
        "channelCount": 2,
        "bitrateBps": 64000
      }
    }
  ],
  "muxStreams": [
    {
      "key": "mux_video_720p60",
      "elementaryStreams": [
        "es_video_720p60"
      ],
      "segmentSettings": {
        "segmentDuration": "2s"
      }
    },
    {
      "key": "mux_video_360p30",
      "elementaryStreams": [
        "es_video_360p30"
      ],
      "segmentSettings": {
        "segmentDuration": "2s"
      }
    },
    {
      "key": "mux_audio_160k",
      "elementaryStreams": [
        "es_audio_160k"
      ],
      "segmentSettings": {
        "segmentDuration": "2s"
      }
    },
    {
      "key": "mux_audio_64k",
      "elementaryStreams": [
        "es_audio_64k"
      ],
      "segmentSettings": {
        "segmentDuration": "2s"
      }
    }
  ],
  "manifests": [
    {
      "key": "manifest_dash",
      "fileName": "main.mpd",
      "type": "DASH",
      "muxStreams": [
        "mux_video_720p60",
        "mux_video_360p30",
        "mux_audio_160k",
        "mux_audio_64k"
      ],
      "maxSegmentCount": 5
    },
    {
      "key": "manifest_hls",
      "fileName": "main.m3u8",
      "type": "HLS",
      "muxStreams": [
        "mux_video_720p60",
        "mux_video_360p30",
        "mux_audio_160k",
        "mux_audio_64k"
      ],
      "maxSegmentCount": 5
    }
  ]
}
```

## Notes

- The configuration is specified during channel creation: https://docs.cloud.google.com/livestream/docs/how-to/create-channels
- Source: https://docs.cloud.google.com/livestream/docs/how-to/livestream-configurations (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [livestream-configurations.md](./livestream-configurations.md)
- [best-practices.md](./best-practices.md)

---
source: https://docs.cloud.google.com/livestream/docs/how-to/livestream-configurations
---

# Live Stream Configurations

How to configure settings during input endpoint or channel creation for live stream features such as IP allowlisting, multiple audio tracks, CEA-608/708 captions, and sprite sheets. The multiple bitrate streams example of the same source page is in [livestream-configurations-multiple-bitrates.md](./livestream-configurations-multiple-bitrates.md).

## Signature / Usage

### IP allowlisting (input endpoint creation)

Restrict access to input endpoints by specifying IP ranges the input stream should originate from, such as the encoder IP address. The video pipeline only accepts traffic from IP addresses in these ranges. The ranges must be in CIDR block format. Configure the `securityRules` field (https://docs.cloud.google.com/livestream/docs/reference/rest/v1/projects.locations.inputs#SecurityRule) in the `Input` resource:

```json
{
  "type": "RTMP_PUSH",
  "securityRules": {
    "ipRanges": ["1.2.3.4/32"]
  }
}
```

### Multiple audio tracks

If the input stream contains more than one audio track, use the `AudioMapping` object (https://docs.cloud.google.com/livestream/docs/reference/rest/v1/projects.locations.channels#AudioMapping) to select the track for each `AudioStream`.

Adapted (not in the official docs): removed the trailing commas that make the official JSON invalid and the leading `/` of the `input` resource name.

```json
{
  "inputAttachments": [
    {
      "key": "MY-INPUT",
      "input": "projects/PROJECT-ID/locations/LOCATION/inputs/MY-INPUT"
    }
  ],
  "output": {
    "uri": "gs://BUCKET_NAME/outputs/"
  },
  "elementaryStreams": [
    {
      "key": "es_video",
      "videoStream": {
        "h264": {
          "heightPixels": 720,
          "widthPixels": 1280,
          "bitrateBps": 3000000,
          "frameRate": 30
        }
      }
    },
    {
      "key": "es_first_audio",
      "audioStream": {
        "codec": "aac",
        "bitrateBps": 160000,
        "mapping": [
          {
            "inputKey": "MY-INPUT",
            "inputTrack": 1
          }
        ]
      }
    },
    {
      "key": "es_second_audio",
      "audioStream": {
        "codec": "aac",
        "bitrateBps": 160000,
        "mapping": [
          {
            "inputKey": "MY-INPUT",
            "inputTrack": 2
          }
        ]
      }
    }
  ],
  "muxStreams": [
    {
      "key": "mux_video",
      "elementaryStreams": ["es_video"]
    },
    {
      "key": "mux_first_audio",
      "elementaryStreams": ["es_first_audio"]
    },
    {
      "key": "mux_second_audio",
      "elementaryStreams": ["es_second_audio"]
    }
  ],
  "manifests": [
    {
      "key": "manifest_dash",
      "type": "DASH",
      "muxStreams": [
        "mux_video",
        "mux_first_audio",
        "mux_second_audio"
      ]
    }
  ]
}
```

### Passthrough CEA 608/708 captions

If the input streams contain CEA 608/708 captions, add this `textStream` to the `elementaryStreams` when creating a `Channel`. It embeds the captions in all output video streams and renditions.

```json
{
  "key": "captions",
  "textStream": {
    "codec": "cea608"
  }
}
```

### Sprite sheets

Configure the `spriteSheets` field in the `Channel` resource.

```json
{
  "spriteSheets": [
    {
      "format": "jpeg",
      "filePrefix": "sprite",
      "interval": "2s",
      "spriteWidthPixels": 320,
      "spriteHeightPixels": 240,
      "columnCount": 3,
      "rowCount": 3,
      "quality": 80
    }
  ]
}
```

## Notes

- Corrected from the official docs: the multiple-audio-tracks sample had five trailing commas before a closing `}` or `]`, which are invalid JSON: `"input": "/projects/PROJECT-ID/locations/LOCATION/inputs/MY-INPUT",`, `"elementaryStreams": ["es_video"],`, `"elementaryStreams": ["es_first_audio"],`, `"elementaryStreams": ["es_second_audio"],` and `"mux_second_audio",`. They were removed.
- Corrected from the official docs: the multiple-audio-tracks sample writes the input as `"input": "/projects/PROJECT-ID/locations/LOCATION/inputs/MY-INPUT"` with a leading `/`. The `InputAttachment.input` field is "The resource name of an existing input, in the form of: `projects/{project}/locations/{location}/inputs/{inputId}`" (https://docs.cloud.google.com/livestream/docs/reference/rest/v1/projects.locations.channels, retrieved 2026-11-28), and the multiple bitrate sample writes `projects/PROJECT_NUMBER/locations/LOCATION/inputs/INPUT_ID`, so the leading `/` was removed. The `PROJECT-ID` and `MY-INPUT` placeholders are kept as the source writes them.
- Shaka Player does not support the following for HLS streams with multiple audio tracks: alternate audio track playback with TS segments; secondary and alternate audio track selection with fMP4 segments.
- Input endpoint creation: https://docs.cloud.google.com/livestream/docs/how-to/create-input-endpoints; channel creation: https://docs.cloud.google.com/livestream/docs/how-to/create-channels
- Source: https://docs.cloud.google.com/livestream/docs/how-to/livestream-configurations (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [livestream-configurations-multiple-bitrates.md](./livestream-configurations-multiple-bitrates.md)
- [best-practices.md](./best-practices.md)
- [overview.md](./overview.md)
- [troubleshooting.md](./troubleshooting.md)

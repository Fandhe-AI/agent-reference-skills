---
source: https://transcoder.googleapis.com/$discovery/rest?version=v1
---

# Transcoder API message schemas (transcoder)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/transcoder/`.

### `AdBreak`

- Ad break.
- Version: v1

### `Aes128Encryption`

- Configuration for AES-128 encryption.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Animation`

- Animation types.
- Version: v1

### `AnimationEnd`

- End previous overlay animation from the video. Without `AnimationEnd`, the overlay object will keep the state of previous animation until the end of the video.
- Version: v1

### `AnimationFade`

- Display overlay object with fade animation.
- Version: v1

### `AnimationStatic`

- Display static overlay object.
- Version: v1

### `Audio`

- Audio preprocessing configuration.
- Version: v1

### `AudioMapping`

- The mapping for the JobConfig.edit_list atoms with audio EditAtom.inputs.
- Version: v1

### `AudioStream`

- Audio stream resource.
- Version: v1

### `BwdifConfig`

- Bob Weaver Deinterlacing Filter Configuration.
- Version: v1

### `Clearkey`

- Clearkey configuration.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Color`

- Color preprocessing configuration. \*\*Note:\*\* This configuration is not supported.
- Version: v1

### `Crop`

- Video cropping configuration for the input video. The cropped input video is scaled to match the output resolution.
- Version: v1

### `DashConfig`

- `DASH` manifest configuration.
- Version: v1

### `Deblock`

- Deblock preprocessing configuration. \*\*Note:\*\* This configuration is not supported.
- Version: v1

### `Deinterlace`

- Deinterlace configuration for input video.
- Version: v1

### `Denoise`

- Denoise preprocessing configuration. \*\*Note:\*\* This configuration is not supported.
- Version: v1

### `DrmSystems`

- Defines configuration for DRM systems in use.
- Version: v1

### `EditAtom`

- Edit atom.
- Version: v1

### `ElementaryStream`

- Encoding of an input file such as an audio, video, or text track. Elementary streams must be packaged before mapping and sharing between different output formats.
- Version: v1

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Encryption`

- Encryption settings.
- Version: v1

### `Fairplay`

- Fairplay configuration.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Fmp4Config`

- `fmp4` container configuration.
- Version: v1

### `H264CodecSettings`

- H264 codec settings.
- Version: v1

### `H264ColorFormatHLG`

- Convert the input video to a Hybrid Log Gamma (HLG) video.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `H264ColorFormatSDR`

- Convert the input video to a Standard Dynamic Range (SDR) video.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `H265CodecSettings`

- H265 codec settings.
- Version: v1

### `H265ColorFormatHDR10`

- Convert the input video to a High Dynamic Range 10 (HDR10) video.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `H265ColorFormatHLG`

- Convert the input video to a Hybrid Log Gamma (HLG) video.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `H265ColorFormatSDR`

- Convert the input video to a Standard Dynamic Range (SDR) video.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Image`

- Overlaid image.
- Version: v1

### `Input`

- Input asset.
- Version: v1

### `InputAttributes`

- Input attributes that provide additional information about the input asset.
- Version: v1

### `Job`

- Transcoding job resource.
- Version: v1

### `JobConfig`

- Job configuration
- Version: v1

### `JobTemplate`

- Transcoding job template resource.
- Version: v1

### `ListJobTemplatesResponse`

- Response message for `TranscoderService.ListJobTemplates`.
- Version: v1

### `ListJobsResponse`

- Response message for `TranscoderService.ListJobs`.
- Version: v1

### `Manifest`

- Manifest configuration.
- Version: v1

### `MpegCommonEncryption`

- Configuration for MPEG Common Encryption (MPEG-CENC).
- Version: v1

### `MuxStream`

- Multiplexing settings for output stream.
- Version: v1

### `NormalizedCoordinate`

- 2D normalized coordinates. Default: `{0.0, 0.0}`
- Version: v1

### `Output`

- Location of output file(s) in a Cloud Storage bucket.
- Version: v1

### `Overlay`

- Overlay configuration.
- Version: v1

### `Pad`

- Pad filter configuration for the input video. The padded input video is scaled after padding with black to match the output resolution.
- Version: v1

### `Playready`

- Playready configuration.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `PreprocessingConfig`

- Preprocessing configurations.
- Version: v1

### `PubsubDestination`

- A Pub/Sub destination.
- Version: v1

### `SampleAesEncryption`

- Configuration for SAMPLE-AES encryption.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `SecretManagerSource`

- Configuration for secrets stored in Google Secret Manager.
- Version: v1

### `SegmentSettings`

- Segment settings for `ts`, `fmp4` and `vtt`.
- Version: v1

### `SpriteSheet`

- Sprite sheet configuration.
- Version: v1

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### `TextMapping`

- The mapping for the JobConfig.edit_list atoms with text EditAtom.inputs.
- Version: v1

### `TextStream`

- Encoding of a text stream. For example, closed captions or subtitles.
- Version: v1

### `TrackDefinition`

- Track definition for the input asset.
- Version: v1

### `VideoStream`

- Video stream resource.
- Version: v1

### `Vp9CodecSettings`

- VP9 codec settings.
- Version: v1

### `Vp9ColorFormatHLG`

- Convert the input video to a Hybrid Log Gamma (HLG) video.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Vp9ColorFormatSDR`

- Convert the input video to a Standard Dynamic Range (SDR) video.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Widevine`

- Widevine configuration.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `YadifConfig`

- Yet Another Deinterlacing Filter Configuration.
- Version: v1

### Shape of `AdBreak`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "startTimeOffset": "string (google-duration)"
}
```

### Example `AdBreak` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "startTimeOffset": "0s"
}
```

## Options / Props

### `AdBreak` fields

| Field | Type | Description |
|---|---|---|
| `startTimeOffset` | string (google-duration) | Start time in seconds for the ad break, relative to the output file timeline. The default is `0s`. |

### `Animation` fields

| Field | Type | Description |
|---|---|---|
| `animationEnd` | AnimationEnd | End previous animation. |
| `animationFade` | AnimationFade | Display overlay object with fade animation. |
| `animationStatic` | AnimationStatic | Display static overlay object. |

### `AnimationEnd` fields

| Field | Type | Description |
|---|---|---|
| `startTimeOffset` | string (google-duration) | The time to end overlay object, in seconds. Default: 0 |

### `AnimationFade` fields

| Field | Type | Description |
|---|---|---|
| `endTimeOffset` | string (google-duration) | The time to end the fade animation, in seconds. Default: `start_time_offset` + 1s |
| `fadeType` | string enum | Required. Type of fade animation: `FADE_IN` or `FADE_OUT`. Values: `FADE_TYPE_UNSPECIFIED`, `FADE_IN`, `FADE_OUT`. |
| `startTimeOffset` | string (google-duration) | The time to start the fade animation, in seconds. Default: 0 |
| `xy` | NormalizedCoordinate | Normalized coordinates based on output video resolution. Valid values: `0.0`–`1.0`. `xy` is the upper-left coordinate of the overlay object. For example, use the x and y coordinates {0,0} to position the top-left corner of the overlay animation in the top-left corner of the output video. |

### `AnimationStatic` fields

| Field | Type | Description |
|---|---|---|
| `startTimeOffset` | string (google-duration) | The time to start displaying the overlay object, in seconds. Default: 0 |
| `xy` | NormalizedCoordinate | Normalized coordinates based on output video resolution. Valid values: `0.0`–`1.0`. `xy` is the upper-left coordinate of the overlay object. For example, use the x and y coordinates {0,0} to position the top-left corner of the overlay animation in the top-left corner of the output video. |

### `Audio` fields

| Field | Type | Description |
|---|---|---|
| `highBoost` | boolean | Enable boosting high frequency components. The default is `false`. \*\*Note:\*\* This field is not supported. |
| `lowBoost` | boolean | Enable boosting low frequency components. The default is `false`. \*\*Note:\*\* This field is not supported. |
| `lufs` | number (double) | Specify audio loudness normalization in loudness units relative to full scale (LUFS). Enter a value between -24 and 0 (the default), where: \* -24 is the Advanced Television Systems Committee (ATSC A/85) standard \* -23 is the EU R128 broadcast standard \* -19 is the prior standard for online mono audio \* -18 is the ReplayGain standard \* -16 is the prior standard for stereo audio \* -14 is the new online audio standard recommended by Spotify, as well as Amazon Echo \* 0 disables normalization |

### `AudioMapping` fields

| Field | Type | Description |
|---|---|---|
| `atomKey` | string | Required. The EditAtom.key that references the atom with audio inputs in the JobConfig.edit_list. |
| `gainDb` | number (double) | Audio volume control in dB. Negative values decrease volume, positive values increase. The default is 0. |
| `inputChannel` | integer (int32) | Required. The zero-based index of the channel in the input audio stream. |
| `inputKey` | string | Required. The Input.key that identifies the input file. |
| `inputTrack` | integer (int32) | Required. The zero-based index of the track in the input file. |
| `outputChannel` | integer (int32) | Required. The zero-based index of the channel in the output audio stream. |

### `AudioStream` fields

| Field | Type | Description |
|---|---|---|
| `bitrateBps` | integer (int32) | Required. Audio bitrate in bits per second. Must be between 1 and 10,000,000. |
| `channelCount` | integer (int32) | Number of audio channels. Must be between 1 and 6. The default is 2. |
| `channelLayout` | `array<string>` | A list of channel names specifying layout of the audio channels. This only affects the metadata embedded in the container headers, if supported by the specified format. The default is `["fl", "fr"]`. Supported channel names: - `fl` - Front left channel - `fr` - Front right channel - `sl` - Side left channel - `sr` - Side right channel - `fc` - Front center channel - `lfe` - Low frequency |
| `codec` | string | The codec for this audio stream. The default is `aac`. Supported audio codecs: - `aac` - `aac-he` - `aac-he-v2` - `mp3` - `ac3` - `eac3` - `vorbis` |
| `displayName` | string | The name for this particular audio stream that will be added to the HLS/DASH manifest. Not supported in MP4 files. |
| `languageCode` | string | The BCP-47 language code, such as `en-US` or `sr-Latn`. For more information, see https://www.unicode.org/reports/tr35/#Unicode_locale_identifier. Not supported in MP4 files. |
| `mapping` | `array<AudioMapping>` | The mapping for the JobConfig.edit_list atoms with audio EditAtom.inputs. |
| `sampleRateHertz` | integer (int32) | The audio sample rate in Hertz. The default is 48000 Hertz. |

### `BwdifConfig` fields

| Field | Type | Description |
|---|---|---|
| `deinterlaceAllFrames` | boolean | Deinterlace all frames rather than just the frames identified as interlaced. The default is `false`. |
| `mode` | string | Specifies the deinterlacing mode to adopt. The default is `send_frame`. Supported values: - `send_frame`: Output one frame for each frame - `send_field`: Output one frame for each field |
| `parity` | string | The picture field parity assumed for the input interlaced video. The default is `auto`. Supported values: - `tff`: Assume the top field is first - `bff`: Assume the bottom field is first - `auto`: Enable automatic detection of field parity |

### `Color` fields

| Field | Type | Description |
|---|---|---|
| `brightness` | number (double) | Control brightness of the video. Enter a value between -1 and 1, where -1 is minimum brightness and 1 is maximum brightness. 0 is no change. The default is 0. |
| `contrast` | number (double) | Control black and white contrast of the video. Enter a value between -1 and 1, where -1 is minimum contrast and 1 is maximum contrast. 0 is no change. The default is 0. |
| `saturation` | number (double) | Control color saturation of the video. Enter a value between -1 and 1, where -1 is fully desaturated and 1 is maximum saturation. 0 is no change. The default is 0. |

### `Crop` fields

| Field | Type | Description |
|---|---|---|
| `bottomPixels` | integer (int32) | The number of pixels to crop from the bottom. The default is 0. |
| `leftPixels` | integer (int32) | The number of pixels to crop from the left. The default is 0. |
| `rightPixels` | integer (int32) | The number of pixels to crop from the right. The default is 0. |
| `topPixels` | integer (int32) | The number of pixels to crop from the top. The default is 0. |

### `DashConfig` fields

| Field | Type | Description |
|---|---|---|
| `segmentReferenceScheme` | string enum | The segment reference scheme for a `DASH` manifest. The default is `SEGMENT_LIST`. Values: `SEGMENT_REFERENCE_SCHEME_UNSPECIFIED`, `SEGMENT_LIST`, `SEGMENT_TEMPLATE_NUMBER`. |

### `Deblock` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Enable deblocker. The default is `false`. |
| `strength` | number (double) | Set strength of the deblocker. Enter a value between 0 and 1. The higher the value, the stronger the block removal. 0 is no deblocking. The default is 0. |

### `Deinterlace` fields

| Field | Type | Description |
|---|---|---|
| `bwdif` | BwdifConfig | Specifies the Bob Weaver Deinterlacing Filter Configuration. |
| `yadif` | YadifConfig | Specifies the Yet Another Deinterlacing Filter Configuration. |

### `Denoise` fields

| Field | Type | Description |
|---|---|---|
| `strength` | number (double) | Set strength of the denoise. Enter a value between 0 and 1. The higher the value, the smoother the image. 0 is no denoising. The default is 0. |
| `tune` | string | Set the denoiser mode. The default is `standard`. Supported denoiser modes: - `standard` - `grain` |

### `DrmSystems` fields

| Field | Type | Description |
|---|---|---|
| `clearkey` | Clearkey | Clearkey configuration. |
| `fairplay` | Fairplay | Fairplay configuration. |
| `playready` | Playready | Playready configuration. |
| `widevine` | Widevine | Widevine configuration. |

### `EditAtom` fields

| Field | Type | Description |
|---|---|---|
| `endTimeOffset` | string (google-duration) | End time in seconds for the atom, relative to the input file timeline. When `end_time_offset` is not specified, the `inputs` are used until the end of the atom. |
| `inputs` | `array<string>` | List of Input.key values identifying files that should be used in this atom. The listed `inputs` must have the same timeline. |
| `key` | string | A unique key for this atom. Must be specified when using advanced mapping. |
| `startTimeOffset` | string (google-duration) | Start time in seconds for the atom, relative to the input file timeline. The default is `0s`. |

### `ElementaryStream` fields

| Field | Type | Description |
|---|---|---|
| `audioStream` | AudioStream | Encoding of an audio stream. |
| `key` | string | A unique key for this elementary stream. |
| `textStream` | TextStream | Encoding of a text stream. For example, closed captions or subtitles. |
| `videoStream` | VideoStream | Encoding of a video stream. |

### `Encryption` fields

| Field | Type | Description |
|---|---|---|
| `aes128` | Aes128Encryption | Configuration for AES-128 encryption. |
| `drmSystems` | DrmSystems | Required. DRM system(s) to use; at least one must be specified. If a DRM system is omitted, it is considered disabled. |
| `id` | string | Required. Identifier for this set of encryption options. |
| `mpegCenc` | MpegCommonEncryption | Configuration for MPEG Common Encryption (MPEG-CENC). |
| `sampleAes` | SampleAesEncryption | Configuration for SAMPLE-AES encryption. |
| `secretManagerKeySource` | SecretManagerSource | Keys are stored in Google Secret Manager. |

### `Fmp4Config` fields

| Field | Type | Description |
|---|---|---|
| `codecTag` | string | Optional. Specify the codec tag string that will be used in the media bitstream. When not specified, the codec appropriate value is used. Supported H265 codec tags: - `hvc1` (default) - `hev1` |

### `H264CodecSettings` fields

| Field | Type | Description |
|---|---|---|
| `allowOpenGop` | boolean | Specifies whether an open Group of Pictures (GOP) structure should be allowed or not. The default is `false`. |
| `aqStrength` | number (double) | Specify the intensity of the adaptive quantizer (AQ). Must be between 0 and 1, where 0 disables the quantizer and 1 maximizes the quantizer. A higher value equals a lower bitrate but smoother image. The default is 0. |
| `bFrameCount` | integer (int32) | The number of consecutive B-frames. Must be greater than or equal to zero. Must be less than H264CodecSettings.gop_frame_count if set. The default is 0. |
| `bPyramid` | boolean | Allow B-pyramid for reference frame selection. This may not be supported on all decoders. The default is `false`. |
| `bitrateBps` | integer (int32) | Required. The video bitrate in bits per second. The minimum value is 1,000. The maximum value is 800,000,000. |
| `crfLevel` | integer (int32) | Target CRF level. Must be between 10 and 36, where 10 is the highest quality and 36 is the most efficient compression. The default is 21. |
| `enableTwoPass` | boolean | Use two-pass encoding strategy to achieve better video quality. H264CodecSettings.rate_control_mode must be `vbr`. The default is `false`. |
| `entropyCoder` | string | The entropy coder to use. The default is `cabac`. Supported entropy coders: - `cavlc` - `cabac` |
| `frameRate` | number (double) | Required. The target video frame rate in frames per second (FPS). Must be less than or equal to 120. |
| `frameRateConversionStrategy` | string enum | Optional. Frame rate conversion strategy for desired frame rate. The default is `DOWNSAMPLE`. Values: `FRAME_RATE_CONVERSION_STRATEGY_UNSPECIFIED`, `DOWNSAMPLE`, `DROP_DUPLICATE`. |
| `gopDuration` | string (google-duration) | Select the GOP size based on the specified duration. The default is `3s`. Note that `gopDuration` must be less than or equal to `segmentDuration`, and `segmentDuration` must be divisible by `gopDuration`. |
| `gopFrameCount` | integer (int32) | Select the GOP size based on the specified frame count. Must be greater than zero. |
| `heightPixels` | integer (int32) | The height of the video in pixels. Must be an even integer. When not specified, the height is adjusted to match the specified width and input aspect ratio. If both are omitted, the input height is used. For portrait videos that contain horizontal ASR and rotation metadata, provide the height, in pixels, per the horizontal ASR. The API calculates the width per the horizontal ASR. The API detects any rotation metadata and swaps the requested height and width for the output. |
| `hlg` | H264ColorFormatHLG | Optional. HLG color format setting for H264. |
| `pixelFormat` | string | Pixel format to use. The default is `yuv420p`. Supported pixel formats: - `yuv420p` pixel format - `yuv422p` pixel format - `yuv444p` pixel format - `yuv420p10` 10-bit HDR pixel format - `yuv422p10` 10-bit HDR pixel format - `yuv444p10` 10-bit HDR pixel format - `yuv420p12` 12-bit HDR pixel format - `yuv422p12` 12-bit HDR pixel format - `yuv444p12` 12-bit HDR pixel format |
| `preset` | string | Enforces the specified codec preset. The default is `veryfast`. The available options are FFmpeg-compatible (https://trac.ffmpeg.org/wiki/Encode/H.264#Preset). Note that certain values for this field may cause the transcoder to override other fields you set in the `H264CodecSettings` message. |
| `profile` | string | Enforces the specified codec profile. The following profiles are supported: \* `baseline` \* `main` \* `high` (default) The available options are FFmpeg-compatible (https://trac.ffmpeg.org/wiki/Encode/H.264#Tune). Note that certain values for this field may cause the transcoder to override other fields you set in the `H264CodecSettings` message. |
| `rateControlMode` | string | Specify the mode. The default is `vbr`. Supported rate control modes: - `vbr` - variable bitrate - `crf` - constant rate factor |
| `sdr` | H264ColorFormatSDR | Optional. SDR color format setting for H264. |
| `tune` | string | Enforces the specified codec tune. The available options are FFmpeg-compatible (https://trac.ffmpeg.org/wiki/Encode/H.264#Tune). Note that certain values for this field may cause the transcoder to override other fields you set in the `H264CodecSettings` message. |
| `vbvFullnessBits` | integer (int32) | Initial fullness of the Video Buffering Verifier (VBV) buffer in bits. Must be greater than zero. The default is equal to 90% of H264CodecSettings.vbv_size_bits. |
| `vbvSizeBits` | integer (int32) | Size of the Video Buffering Verifier (VBV) buffer in bits. Must be greater than zero. The default is equal to H264CodecSettings.bitrate_bps. |
| `widthPixels` | integer (int32) | The width of the video in pixels. Must be an even integer. When not specified, the width is adjusted to match the specified height and input aspect ratio. If both are omitted, the input width is used. For portrait videos that contain horizontal ASR and rotation metadata, provide the width, in pixels, per the horizontal ASR. The API calculates the height per the horizontal ASR. The API detects any rotation metadata and swaps the requested height and width for the output. |

### `H265CodecSettings` fields

| Field | Type | Description |
|---|---|---|
| `allowOpenGop` | boolean | Specifies whether an open Group of Pictures (GOP) structure should be allowed or not. The default is `false`. |
| `aqStrength` | number (double) | Specify the intensity of the adaptive quantizer (AQ). Must be between 0 and 1, where 0 disables the quantizer and 1 maximizes the quantizer. A higher value equals a lower bitrate but smoother image. The default is 0. |
| `bFrameCount` | integer (int32) | The number of consecutive B-frames. Must be greater than or equal to zero. Must be less than H265CodecSettings.gop_frame_count if set. The default is 0. |
| `bPyramid` | boolean | Allow B-pyramid for reference frame selection. This may not be supported on all decoders. The default is `false`. |
| `bitrateBps` | integer (int32) | Required. The video bitrate in bits per second. The minimum value is 1,000. The maximum value is 800,000,000. |
| `crfLevel` | integer (int32) | Target CRF level. Must be between 10 and 36, where 10 is the highest quality and 36 is the most efficient compression. The default is 21. |
| `enableTwoPass` | boolean | Use two-pass encoding strategy to achieve better video quality. H265CodecSettings.rate_control_mode must be `vbr`. The default is `false`. |
| `frameRate` | number (double) | Required. The target video frame rate in frames per second (FPS). Must be less than or equal to 120. |
| `frameRateConversionStrategy` | string enum | Optional. Frame rate conversion strategy for desired frame rate. The default is `DOWNSAMPLE`. Values: `FRAME_RATE_CONVERSION_STRATEGY_UNSPECIFIED`, `DOWNSAMPLE`, `DROP_DUPLICATE`. |
| `gopDuration` | string (google-duration) | Select the GOP size based on the specified duration. The default is `3s`. Note that `gopDuration` must be less than or equal to `segmentDuration`, and `segmentDuration` must be divisible by `gopDuration`. |
| `gopFrameCount` | integer (int32) | Select the GOP size based on the specified frame count. Must be greater than zero. |
| `hdr10` | H265ColorFormatHDR10 | Optional. HDR10 color format setting for H265. |
| `heightPixels` | integer (int32) | The height of the video in pixels. Must be an even integer. When not specified, the height is adjusted to match the specified width and input aspect ratio. If both are omitted, the input height is used. For portrait videos that contain horizontal ASR and rotation metadata, provide the height, in pixels, per the horizontal ASR. The API calculates the width per the horizontal ASR. The API detects any rotation metadata and swaps the requested height and width for the output. |
| `hlg` | H265ColorFormatHLG | Optional. HLG color format setting for H265. |
| `pixelFormat` | string | Pixel format to use. The default is `yuv420p`. Supported pixel formats: - `yuv420p` pixel format - `yuv422p` pixel format - `yuv444p` pixel format - `yuv420p10` 10-bit HDR pixel format - `yuv422p10` 10-bit HDR pixel format - `yuv444p10` 10-bit HDR pixel format - `yuv420p12` 12-bit HDR pixel format - `yuv422p12` 12-bit HDR pixel format - `yuv444p12` 12-bit HDR pixel format |
| `preset` | string | Enforces the specified codec preset. The default is `veryfast`. The available options are FFmpeg-compatible (https://trac.ffmpeg.org/wiki/Encode/H.265). Note that certain values for this field may cause the transcoder to override other fields you set in the `H265CodecSettings` message. |
| `profile` | string | Enforces the specified codec profile. The following profiles are supported: \* 8-bit profiles \* `main` (default) \* `main-intra` \* `mainstillpicture` \* 10-bit profiles \* `main10` (default) \* `main10-intra` \* `main422-10` \* `main422-10-intra` \* `main444-10` \* `main444-10-intra` \* 12-bit profiles \* `main12` (default) \* `main12-intra` \* `main422-12` \* `main422-12-intra` \* `main444-12` \* `main444-12-intra` The available options are FFmpeg-compatible (https://x265.readthedocs.io/). Note that certain values for this field may cause the transcoder to override other fields you set in the `H265CodecSettings` message. |
| `rateControlMode` | string | Specify the mode. The default is `vbr`. Supported rate control modes: - `vbr` - variable bitrate - `crf` - constant rate factor |
| `sdr` | H265ColorFormatSDR | Optional. SDR color format setting for H265. |
| `tune` | string | Enforces the specified codec tune. The available options are FFmpeg-compatible (https://trac.ffmpeg.org/wiki/Encode/H.265). Note that certain values for this field may cause the transcoder to override other fields you set in the `H265CodecSettings` message. |
| `vbvFullnessBits` | integer (int32) | Initial fullness of the Video Buffering Verifier (VBV) buffer in bits. Must be greater than zero. The default is equal to 90% of H265CodecSettings.vbv_size_bits. |
| `vbvSizeBits` | integer (int32) | Size of the Video Buffering Verifier (VBV) buffer in bits. Must be greater than zero. The default is equal to `VideoStream.bitrate_bps`. |
| `widthPixels` | integer (int32) | The width of the video in pixels. Must be an even integer. When not specified, the width is adjusted to match the specified height and input aspect ratio. If both are omitted, the input width is used. For portrait videos that contain horizontal ASR and rotation metadata, provide the width, in pixels, per the horizontal ASR. The API calculates the height per the horizontal ASR. The API detects any rotation metadata and swaps the requested height and width for the output. |

### `Image` fields

| Field | Type | Description |
|---|---|---|
| `alpha` | number (double) | Target image opacity. Valid values are from `1.0` (solid, default) to `0.0` (transparent), exclusive. Set this to a value greater than `0.0`. |
| `resolution` | NormalizedCoordinate | Normalized image resolution, based on output video resolution. Valid values: `0.0`–`1.0`. To respect the original image aspect ratio, set either `x` or `y` to `0.0`. To use the original image resolution, set both `x` and `y` to `0.0`. |
| `uri` | string | Required. URI of the image in Cloud Storage. For example, `gs://bucket/inputs/image.png`. Only PNG and JPEG images are supported. |

### `Input` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | InputAttributes | Optional. Input Attributes. |
| `key` | string | A unique key for this input. Must be specified when using advanced mapping and edit lists. |
| `preprocessingConfig` | PreprocessingConfig | Preprocessing configurations. |
| `uri` | string | URI of the media. Input files must be at least 5 seconds in duration and stored in Cloud Storage (for example, `gs://bucket/inputs/file.mp4`). If empty, the value is populated from Job.input_uri. See Supported input and output formats (https://cloud.google.com/transcoder/docs/concepts/supported-input-and-output-formats). |

### `InputAttributes` fields

| Field | Type | Description |
|---|---|---|
| `trackDefinitions` | `array<TrackDefinition>` | Optional. A list of track definitions for the input asset. |

### `Job` fields

| Field | Type | Description |
|---|---|---|
| `batchModePriority` | integer (int32) | The processing priority of a batch job. This field can only be set for batch mode jobs. The default value is 0. This value cannot be negative. Higher values correspond to higher priorities for the job. |
| `config` | JobConfig | The configuration for this job. |
| `createTime` | string (google-datetime) | Output only. The time the job was created. |
| `endTime` | string (google-datetime) | Output only. The time the transcoding finished. |
| `error` | Status | Output only. An error object that describes the reason for the failure. This property is always present when ProcessingState is `FAILED`. |
| `fillContentGaps` | boolean | Optional. Insert silence and duplicate frames when timestamp gaps are detected in a given stream. |
| `inputUri` | string | Input only. Specify the `input_uri` to populate empty `uri` fields in each element of `Job.config.inputs` or `JobTemplate.config.inputs` when using template. URI of the media. Input files must be at least 5 seconds in duration and stored in Cloud Storage (for example, `gs://bucket/inputs/file.mp4`). See Supported input and output formats (https://cloud.google.com/transcoder/docs/concepts/supported-input-and-output-formats). |
| `labels` | `map<string, string>` | The labels associated with this job. You can use these to organize and group your jobs. |
| `mode` | string enum | The processing mode of the job. The default is `PROCESSING_MODE_INTERACTIVE`. Values: `PROCESSING_MODE_UNSPECIFIED`, `PROCESSING_MODE_INTERACTIVE`, `PROCESSING_MODE_BATCH`. |
| `name` | string | The resource name of the job. Format: `projects/{project_number}/locations/{location}/jobs/{job}` |
| `optimization` | string enum | Optional. The optimization strategy of the job. The default is `AUTODETECT`. Values: `OPTIMIZATION_STRATEGY_UNSPECIFIED`, `AUTODETECT`, `DISABLED`. |
| `outputUri` | string | Input only. Specify the `output_uri` to populate an empty `Job.config.output.uri` or `JobTemplate.config.output.uri` when using template. URI for the output file(s). For example, `gs://my-bucket/outputs/`. See Supported input and output formats (https://cloud.google.com/transcoder/docs/concepts/supported-input-and-output-formats). |
| `startTime` | string (google-datetime) | Output only. The time the transcoding started. |
| `state` | string enum | Output only. The current state of the job. Values: `PROCESSING_STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`. |
| `templateId` | string | Input only. Specify the `template_id` to use for populating `Job.config`. The default is `preset/web-hd`, which is the only supported preset. User defined JobTemplate: `{job_template_id}` |
| `ttlAfterCompletionDays` | integer (int32) | Job time to live value in days, which will be effective after job completion. Job should be deleted automatically after the given TTL. Enter a value between 1 and 90. The default is 30. |

### `JobConfig` fields

| Field | Type | Description |
|---|---|---|
| `adBreaks` | `array<AdBreak>` | List of ad breaks. Specifies where to insert ad break tags in the output manifests. |
| `editList` | `array<EditAtom>` | List of edit atoms. Defines the ultimate timeline of the resulting file or manifest. |
| `elementaryStreams` | `array<ElementaryStream>` | List of elementary streams. |
| `encryptions` | `array<Encryption>` | List of encryption configurations for the content. Each configuration has an ID. Specify this ID in the MuxStream.encryption_id field to indicate the configuration to use for that `MuxStream` output. |
| `inputs` | `array<Input>` | List of input assets stored in Cloud Storage. |
| `manifests` | `array<Manifest>` | List of output manifests. |
| `muxStreams` | `array<MuxStream>` | List of multiplexing settings for output streams. |
| `output` | Output | Output configuration. |
| `overlays` | `array<Overlay>` | List of overlays on the output video, in descending Z-order. |
| `pubsubDestination` | PubsubDestination | Destination on Pub/Sub. |
| `spriteSheets` | `array<SpriteSheet>` | List of output sprite sheets. Spritesheets require at least one VideoStream in the Jobconfig. |

### `JobTemplate` fields

| Field | Type | Description |
|---|---|---|
| `config` | JobConfig | The configuration for this template. |
| `labels` | `map<string, string>` | The labels associated with this job template. You can use these to organize and group your job templates. |
| `name` | string | The resource name of the job template. Format: `projects/{project_number}/locations/{location}/jobTemplates/{job_template}` |

### `ListJobTemplatesResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobTemplates` | `array<JobTemplate>` | List of job templates in the specified region. |
| `nextPageToken` | string | The pagination token. |
| `unreachable` | `array<string>` | List of regions that could not be reached. |

### `ListJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobs` | `array<Job>` | List of jobs in the specified region. |
| `nextPageToken` | string | The pagination token. |
| `unreachable` | `array<string>` | List of regions that could not be reached. |

### `Manifest` fields

| Field | Type | Description |
|---|---|---|
| `dash` | DashConfig | `DASH` manifest configuration. |
| `fileName` | string | The name of the generated file. The default is `manifest` with the extension suffix corresponding to the Manifest.type. |
| `muxStreams` | `array<string>` | Required. List of user supplied MuxStream.key values that should appear in this manifest. When Manifest.type is `HLS`, a media manifest with name MuxStream.key and `.m3u8` extension is generated for each element in this list. |
| `type` | string enum | Required. Type of the manifest. Values: `MANIFEST_TYPE_UNSPECIFIED`, `HLS`, `DASH`. |

### `MpegCommonEncryption` fields

| Field | Type | Description |
|---|---|---|
| `scheme` | string | Required. Specify the encryption scheme. Supported encryption schemes: - `cenc` - `cbcs` |

### `MuxStream` fields

| Field | Type | Description |
|---|---|---|
| `container` | string | The container format. The default is `mp4` Supported streaming formats: - `ts` - `fmp4`- the corresponding file extension is `.m4s` Supported standalone file formats: - `mp4` - `mp3` - `ogg` - `vtt` See also: Supported input and output formats (https://cloud.google.com/transcoder/docs/concepts/supported-input-and-output-formats) |
| `elementaryStreams` | `array<string>` | List of ElementaryStream.key values multiplexed in this stream. |
| `encryptionId` | string | Identifier of the encryption configuration to use. If omitted, output will be unencrypted. |
| `fileName` | string | The name of the generated file. The default is MuxStream.key with the extension suffix corresponding to the MuxStream.container. Individual segments also have an incremental 10-digit zero-padded suffix starting from 0 before the extension, such as `mux_stream0000000123.ts`. |
| `fmp4` | Fmp4Config | Optional. `fmp4` container configuration. |
| `key` | string | A unique key for this multiplexed stream. |
| `segmentSettings` | SegmentSettings | Segment settings for `ts`, `fmp4` and `vtt`. |

### `NormalizedCoordinate` fields

| Field | Type | Description |
|---|---|---|
| `x` | number (double) | Normalized x coordinate. |
| `y` | number (double) | Normalized y coordinate. |

### `Output` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | URI for the output file(s). For example, `gs://my-bucket/outputs/`. Must be a directory and not a top-level bucket. If empty, the value is populated from Job.output_uri. See Supported input and output formats (https://cloud.google.com/transcoder/docs/concepts/supported-input-and-output-formats). |

### `Overlay` fields

| Field | Type | Description |
|---|---|---|
| `animations` | `array<Animation>` | List of animations. The list should be chronological, without any time overlap. |
| `image` | Image | Image overlay. |

### `Pad` fields

| Field | Type | Description |
|---|---|---|
| `bottomPixels` | integer (int32) | The number of pixels to add to the bottom. The default is 0. |
| `leftPixels` | integer (int32) | The number of pixels to add to the left. The default is 0. |
| `rightPixels` | integer (int32) | The number of pixels to add to the right. The default is 0. |
| `topPixels` | integer (int32) | The number of pixels to add to the top. The default is 0. |

### `PreprocessingConfig` fields

| Field | Type | Description |
|---|---|---|
| `audio` | Audio | Audio preprocessing configuration. |
| `color` | Color | Color preprocessing configuration. |
| `crop` | Crop | Specify the video cropping configuration. |
| `deblock` | Deblock | Deblock preprocessing configuration. |
| `deinterlace` | Deinterlace | Specify the video deinterlace configuration. |
| `denoise` | Denoise | Denoise preprocessing configuration. |
| `pad` | Pad | Specify the video pad filter configuration. |

### `PubsubDestination` fields

| Field | Type | Description |
|---|---|---|
| `topic` | string | The name of the Pub/Sub topic to publish job completion notification to. For example: `projects/{project}/topics/{topic}`. |

### `SecretManagerSource` fields

| Field | Type | Description |
|---|---|---|
| `secretVersion` | string | Required. The name of the Secret Version containing the encryption key in the following format: `projects/{project}/secrets/{secret_id}/versions/{version_number}` Note that only numbered versions are supported. Aliases like "latest" are not supported. |

### `SegmentSettings` fields

| Field | Type | Description |
|---|---|---|
| `individualSegments` | boolean | Required. Create an individual segment file. The default is `false`. |
| `segmentDuration` | string (google-duration) | Duration of the segments in seconds. The default is `6.0s`. Note that `segmentDuration` must be greater than or equal to `gopDuration`, and `segmentDuration` must be divisible by `gopDuration`. |

### `SpriteSheet` fields

| Field | Type | Description |
|---|---|---|
| `columnCount` | integer (int32) | The maximum number of sprites per row in a sprite sheet. The default is 0, which indicates no maximum limit. |
| `endTimeOffset` | string (google-duration) | End time in seconds, relative to the output file timeline. When `end_time_offset` is not specified, the sprites are generated until the end of the output file. |
| `filePrefix` | string | Required. File name prefix for the generated sprite sheets. Each sprite sheet has an incremental 10-digit zero-padded suffix starting from 0 before the extension, such as `sprite_sheet0000000123.jpeg`. |
| `format` | string | Format type. The default is `jpeg`. Supported formats: - `jpeg` |
| `interval` | string (google-duration) | Starting from `0s`, create sprites at regular intervals. Specify the interval value in seconds. |
| `quality` | integer (int32) | The quality of the generated sprite sheet. Enter a value between 1 and 100, where 1 is the lowest quality and 100 is the highest quality. The default is 100. A high quality value corresponds to a low image data compression ratio. |
| `rowCount` | integer (int32) | The maximum number of rows per sprite sheet. When the sprite sheet is full, a new sprite sheet is created. The default is 0, which indicates no maximum limit. |
| `spriteHeightPixels` | integer (int32) | Required. The height of sprite in pixels. Must be an even integer. To preserve the source aspect ratio, set the SpriteSheet.sprite_height_pixels field or the SpriteSheet.sprite_width_pixels field, but not both (the API will automatically calculate the missing field). For portrait videos that contain horizontal ASR and rotation metadata, provide the height, in pixels, per the horizontal ASR. The API calculates the width per the horizontal ASR. The API detects any rotation metadata and swaps the requested height and width for the output. |
| `spriteWidthPixels` | integer (int32) | Required. The width of sprite in pixels. Must be an even integer. To preserve the source aspect ratio, set the SpriteSheet.sprite_width_pixels field or the SpriteSheet.sprite_height_pixels field, but not both (the API will automatically calculate the missing field). For portrait videos that contain horizontal ASR and rotation metadata, provide the width, in pixels, per the horizontal ASR. The API calculates the height per the horizontal ASR. The API detects any rotation metadata and swaps the requested height and width for the output. |
| `startTimeOffset` | string (google-duration) | Start time in seconds, relative to the output file timeline. Determines the first sprite to pick. The default is `0s`. |
| `totalCount` | integer (int32) | Total number of sprites. Create the specified number of sprites distributed evenly across the timeline of the output media. The default is 100. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `TextMapping` fields

| Field | Type | Description |
|---|---|---|
| `atomKey` | string | Required. The EditAtom.key that references atom with text inputs in the JobConfig.edit_list. |
| `inputKey` | string | Required. The Input.key that identifies the input file. |
| `inputTrack` | integer (int32) | Required. The zero-based index of the track in the input file. |

### `TextStream` fields

| Field | Type | Description |
|---|---|---|
| `codec` | string | The codec for this text stream. The default is `webvtt`. Supported text codecs: - `srt` - `ttml` - `cea608` - `cea708` - `webvtt` |
| `displayName` | string | The name for this particular text stream that will be added to the HLS/DASH manifest. Not supported in MP4 files. |
| `languageCode` | string | The BCP-47 language code, such as `en-US` or `sr-Latn`. For more information, see https://www.unicode.org/reports/tr35/#Unicode_locale_identifier. Not supported in MP4 files. |
| `mapping` | `array<TextMapping>` | The mapping for the JobConfig.edit_list atoms with text EditAtom.inputs. |

### `TrackDefinition` fields

| Field | Type | Description |
|---|---|---|
| `detectLanguages` | boolean | Optional. Whether to automatically detect the languages present in the track. If true, the system will attempt to identify all the languages present in the track and populate the languages field. |
| `detectedLanguages` | `array<string>` | Output only. A list of languages detected in the input asset, represented by a BCP 47 language code, such as "en-US" or "sr-Latn". For more information, see https://www.unicode.org/reports/tr35/#Unicode_locale_identifier. This field is only populated if the detect_languages field is set to true. |
| `inputTrack` | integer (int32) | The input track. |
| `languages` | `array<string>` | Optional. A list of languages spoken in the input asset, represented by a BCP 47 language code, such as "en-US" or "sr-Latn". For more information, see https://www.unicode.org/reports/tr35/#Unicode_locale_identifier. |

### `VideoStream` fields

| Field | Type | Description |
|---|---|---|
| `h264` | H264CodecSettings | H264 codec settings. |
| `h265` | H265CodecSettings | H265 codec settings. |
| `vp9` | Vp9CodecSettings | VP9 codec settings. |

### `Vp9CodecSettings` fields

| Field | Type | Description |
|---|---|---|
| `bitrateBps` | integer (int32) | Required. The video bitrate in bits per second. The minimum value is 1,000. The maximum value is 480,000,000. |
| `crfLevel` | integer (int32) | Target CRF level. Must be between 10 and 36, where 10 is the highest quality and 36 is the most efficient compression. The default is 21. \*\*Note:\*\* This field is not supported. |
| `frameRate` | number (double) | Required. The target video frame rate in frames per second (FPS). Must be less than or equal to 120. |
| `frameRateConversionStrategy` | string enum | Optional. Frame rate conversion strategy for desired frame rate. The default is `DOWNSAMPLE`. Values: `FRAME_RATE_CONVERSION_STRATEGY_UNSPECIFIED`, `DOWNSAMPLE`, `DROP_DUPLICATE`. |
| `gopDuration` | string (google-duration) | Select the GOP size based on the specified duration. The default is `3s`. Note that `gopDuration` must be less than or equal to `segmentDuration`, and `segmentDuration` must be divisible by `gopDuration`. |
| `gopFrameCount` | integer (int32) | Select the GOP size based on the specified frame count. Must be greater than zero. |
| `heightPixels` | integer (int32) | The height of the video in pixels. Must be an even integer. When not specified, the height is adjusted to match the specified width and input aspect ratio. If both are omitted, the input height is used. For portrait videos that contain horizontal ASR and rotation metadata, provide the height, in pixels, per the horizontal ASR. The API calculates the width per the horizontal ASR. The API detects any rotation metadata and swaps the requested height and width for the output. |
| `hlg` | Vp9ColorFormatHLG | Optional. HLG color format setting for VP9. |
| `pixelFormat` | string | Pixel format to use. The default is `yuv420p`. Supported pixel formats: - `yuv420p` pixel format - `yuv422p` pixel format - `yuv444p` pixel format - `yuv420p10` 10-bit HDR pixel format - `yuv422p10` 10-bit HDR pixel format - `yuv444p10` 10-bit HDR pixel format - `yuv420p12` 12-bit HDR pixel format - `yuv422p12` 12-bit HDR pixel format - `yuv444p12` 12-bit HDR pixel format |
| `profile` | string | Enforces the specified codec profile. The following profiles are supported: \* `profile0` (default) \* `profile1` \* `profile2` \* `profile3` The available options are WebM-compatible (https://www.webmproject.org/vp9/profiles/). Note that certain values for this field may cause the transcoder to override other fields you set in the `Vp9CodecSettings` message. |
| `rateControlMode` | string | Specify the mode. The default is `vbr`. Supported rate control modes: - `vbr` - variable bitrate |
| `sdr` | Vp9ColorFormatSDR | Optional. SDR color format setting for VP9. |
| `widthPixels` | integer (int32) | The width of the video in pixels. Must be an even integer. When not specified, the width is adjusted to match the specified height and input aspect ratio. If both are omitted, the input width is used. For portrait videos that contain horizontal ASR and rotation metadata, provide the width, in pixels, per the horizontal ASR. The API calculates the height per the horizontal ASR. The API detects any rotation metadata and swaps the requested height and width for the output. |

### `YadifConfig` fields

| Field | Type | Description |
|---|---|---|
| `deinterlaceAllFrames` | boolean | Deinterlace all frames rather than just the frames identified as interlaced. The default is `false`. |
| `disableSpatialInterlacing` | boolean | Disable spacial interlacing. The default is `false`. |
| `mode` | string | Specifies the deinterlacing mode to adopt. The default is `send_frame`. Supported values: - `send_frame`: Output one frame for each frame - `send_field`: Output one frame for each field |
| `parity` | string | The picture field parity assumed for the input interlaced video. The default is `auto`. Supported values: - `tff`: Assume the top field is first - `bff`: Assume the bottom field is first - `auto`: Enable automatic detection of field parity |

## Notes

- Generated from the Discovery document(s) v1 of `transcoder` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/transcoder.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261028) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/transcoder.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Adapted from the Discovery document: the descriptions of `gopDuration` and `segmentDuration` contain links with in-page anchors written for the official reference page (`#SegmentSettings`, `#videostream`); they are written as the code span alone, without the link.
- Source: https://transcoder.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)

---
source: https://docs.cloud.google.com/livestream/docs/troubleshooting
---

# Live Stream API Troubleshooting

How to resolve Live Stream API specific issues: input streams that are rejected, and output files missing from the Cloud Storage bucket. For generic Google API errors, see the Cloud APIs Errors page (https://docs.cloud.google.com/apis/design/errors).

## Signature / Usage

### Input stream rejected

If your encoder sends an input stream to an input endpoint but the connection keeps getting rejected, check for these issues:

- **Invalid input endpoint URI**: check that the encoder sends the input stream to an input endpoint URI with the correct IP address and `STREAM-ID` (https://docs.cloud.google.com/livestream/docs/reference/rest/v1/projects.locations.inputs#Input.FIELDS.uri).
- **Input is not attached to a channel**: create a new channel with the input endpoint. To check that the input endpoint is attached, get the channel details and look for the name of the input endpoint in the `inputAttachments` field.
- **Inactive channel**: check that the channel's `streamingState` is `AWAITING_INPUT`. If it is `STOPPED`, start the channel.
- **Another encoder already connected with the same input endpoint**: only one connection is accepted at a time per input endpoint URI. If the channel is already in `STREAMING` state, create a separate input endpoint and channel for the second input stream, or stop the first input stream before sending another one to the same input endpoint.
- **Encoder IP address is not in the allowed IP ranges**: get the details of the input endpoint and check the `securityRules` field. If there are specified `ipRanges`, make sure your encoder has a valid IP address in those IP ranges.

An input endpoint with `securityRules.ipRanges` set looks like this (snippet taken from the live stream configurations page):

```json
{
  "type": "RTMP_PUSH",
  "securityRules": {
    "ipRanges": ["1.2.3.4/32"]
  }
}
```

### Missing output files in the Cloud Storage bucket

If your encoder is successfully sending an input stream but no output files appear in the Cloud Storage bucket, check for these issues:

- **Incorrect Cloud Storage bucket**: get the channel details and check the `output.uri` field for the correct Cloud Storage bucket URI.
- **Invalid input video/audio codecs**: make sure your encoder is only sending H264 video and AAC audio codecs.
- **Cloud Storage permission denied**: by default the Live Stream API creates a service account that can access Cloud Storage buckets in the same Google Cloud project that hosts the Live Stream API resources. Make sure the service account has sufficient permissions. Output file creation may fail if the output bucket is in a different Google Cloud project from Live Stream API resources such as the channel and input endpoint, or if the default permissions are revoked from the service account.
- **Missing audio tracks**: the video pipeline waits for all audio tracks to arrive before processing begins. Get the channel details and make sure your encoder is sending all audio tracks configured in the `ElementaryStream.audioStream.mapping` (`AudioMapping`, https://docs.cloud.google.com/livestream/docs/reference/rest/v1/projects.locations.channels#audiomapping) field.

## Notes

- Snippet taken from https://docs.cloud.google.com/livestream/docs/how-to/livestream-configurations (the source page has no code block).
- The source links to the channel steps in https://docs.cloud.google.com/livestream/docs/how-to/create-channels (get channel details, start channel) and the input endpoint steps in https://docs.cloud.google.com/livestream/docs/how-to/create-input-endpoints.
- Permissions and the service account are described in [access-control.md](./access-control.md); Cloud Storage itself is covered by the `gcp-storage` skill.
- Source: https://docs.cloud.google.com/livestream/docs/troubleshooting (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [livestream-configurations.md](./livestream-configurations.md)
- [logging.md](./logging.md)
- [access-control.md](./access-control.md)

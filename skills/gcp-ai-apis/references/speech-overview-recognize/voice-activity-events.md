---
source: https://docs.cloud.google.com/speech-to-text/docs/voice-activity-events
---

# Voice Activity Events

Voice activity events tell you in real time when speech start or end is detected in a stream, and Speech-to-Text can also close the stream automatically based on voice activity. They are only available for `StreamingRecognize` gRPC requests.

## Signature / Usage

### Speech Activity Begin

Sent when speech has started.

```json
{
  "speechEventType": "SPEECH_ACTIVITY_BEGIN",
  "speechEventOffset": "1.070s"
}
```

### Speech Activity End

Sent when speech has ended.

```json
{
  "speechEventType": "SPEECH_ACTIVITY_END",
  "speechEventOffset": "1.070s"
}
```

## Notes

- Enable voice activity responses by setting the `enable_voice_activity_events` flag to true under `streaming_features`.
- Enable voice activity timeouts by setting values on the `voice_activity_timeout` message in `streaming_features`. Voice activity timeouts must be greater than 500ms and less than 60s; speech begin and end timeouts can be set independently.
- Speech begin timeout: the stream is closed automatically if speech has not started before the timeout period. Once a `SPEECH_ACTIVITY_START` event has been detected and returned, the timeout is canceled for the duration of the stream.
- Speech end timeout: the stream is closed automatically if no further speech is detected within the timeout duration after a `SPEECH_ACTIVITY_END` event. Once a `SPEECH_ACTIVITY_START` event has been detected and returned, the timeout is canceled and starts again once a `SPEECH_ACTIVITY_END` event is sent.
- Events are usually returned before the transcription results for the corresponding segment, and can be sent for audio that produces empty transcription results. If the stream is closed before speech ends, no `SPEECH_ACTIVITY_END` event is sent.
- Time elapsed is measured by the bytes of audio sent in requests, not server time. Very large audio chunks or very rapid successive requests reduce timeout measurement accuracy. The size limit for audio chunks is 15360 bytes per request.
- Source inconsistency: the event type is shown as `SPEECH_ACTIVITY_BEGIN` in the examples but the timeout text refers to `SPEECH_ACTIVITY_START`.
- Source inconsistency: this page gives 15360 bytes per request as the audio chunk size limit, while the streaming recognition page ([streaming-recognize.md](./streaming-recognize.md)) gives a 25 KB limit on audio sent in the requests of a stream.
- Source: https://docs.cloud.google.com/speech-to-text/docs/voice-activity-events (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [streaming-recognize.md](./streaming-recognize.md)
- [overview.md](./overview.md)

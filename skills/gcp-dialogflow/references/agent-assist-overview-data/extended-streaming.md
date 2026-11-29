---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/extended-streaming
---

# Extended streaming

Preview. Extended streaming streams audio content to Dialogflow and streams human agent suggestions back. It reduces the need for half-closing at conversation turns by extending the connection timeout to three minutes; the Dialogflow API automatically sends the final transcripts and Agent Assist suggestions back to the stream, and you only restart the stream if it times out.

## Signature / Usage

Extended streaming only supports the Agent Assist conversation stage. Call the `streamingAnalyzeContent` method and set the following fields:

- `StreamingAnalyzeContentRequest.audio_config.audio_encoding`: `AUDIO_ENCODING_LINEAR_16` or `AUDIO_ENCODING_MULAW`
- `enable_extended_streaming`: `true`

The first `streamingAnalyzeContent` request prepares the stream and sets your audio configuration; in subsequent requests you send audio bytes. As long as you continue to send audio you keep receiving suggestions; the stream closes automatically once Agent Assist detects that utterances have stopped.

The source has no code example. The following excerpt is the `analyze_content_audio_stream` call inside the `while not terminate:` loop of the voice transcription sample's `main()` (the surrounding loop, response handling and helper modules are left out); it streams audio through `StreamingAnalyzeContent` and does not set `enable_extended_streaming`.

```python
                    responses = participant_management.analyze_content_audio_stream(
                        conversation_id=conversation_id,
                        participant_id=participant_id,
                        sample_rate_herz=SAMPLE_RATE,
                        stream=stream,
                        timeout=RESTART_TIMEOUT,
                        language_code="en-US",
                        single_utterance=False,
                        # Uncomment to process multiple utterances detected in the audio stream
                        # individually instead of stitching together to form a single utterance.
                        # output_multiple_utterances=True,
                    )
```

## Notes

- Launch stage: Preview, subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support.
- You must configure a Speech-to-Text model that supports single utterance.
- Streaming is supported by the RPC API and client libraries only.
- Streaming automatically times out after three minutes. If your conversation lasts longer than three minutes, you can handle the timeout by closing and re-opening the stream.
- Restart the stream (which includes resending the initial audio configuration) when the stream is broken (stopped when it wasn't supposed to), when your audio data is approaching the automatic timeout at 3 minutes, or when you received a re-tryable error. You can retry up to three times.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/transcription
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/extended-streaming (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [transcription.md](./transcription.md)
- [transcription-with-chirp3.md](./transcription-with-chirp3.md)
- [bidi-stream-api.md](./bidi-stream-api.md)

---
source: https://docs.cloud.google.com/speech-to-text/docs/best-practices
---

# Speech-to-Text Best Practices

Recommendations on how to provide speech data to the Speech-to-Text API for efficiency, accuracy and reasonable response times.

## Signature / Usage

Describe the audio accurately in the request. For codecs with a header, `auto_decoding_config` chooses the sampling rate automatically; for headerless codecs use `explicit_decoding_config` in `RecognitionConfig`. A quickstart request using `auto_decoding_config`:

```bash
echo "{
  \"config\": {
    \"auto_decoding_config\": {},
    \"language_codes\": [\"en-US\"],
    \"model\": \"long\"
  },
  \"content\": \"$(base64 -w 0 /full/path/to/audio/file.wav | sed 's/+/-/g; s/\//_/g')\"
}" > /tmp/data.txt
```

## Options / Props

| For optimal results... | If possible, avoid... |
|---|---|
| Capture audio with a sampling rate of 16,000 Hz or higher. | Lower sampling rates may reduce accuracy. However, avoid re-sampling. For example, in telephony the native rate is commonly 8000 Hz, which is the rate that should be sent to the service. |
| Use a lossless codec to record and transmit audio. `FLAC` or `LINEAR16` is recommended. | Using mp3, mp4, m4a, mu-law, a-law or other lossy codecs during recording or transmission may reduce accuracy. If your audio is already in an encoding not supported by the API, transcode it to lossless `FLAC` or `LINEAR16`. If your application must use a lossy codec to conserve bandwidth, we recommend the `AMR_WB` or `OGG_OPUS` codecs, in that preferred order. |
| The recognizer is designed to ignore background voices and noise without additional noise-canceling. However, for optimal results, position the microphone as close to the user as possible, particularly when background noise is present. | Excessive background noise and echoes may reduce accuracy, especially if a lossy codec is also used. |
| If you are capturing audio from more than one person, and each person is recorded on a separate channel, send each channel separately to get the best recognition results. However, if all speakers are mixed in a single channel recording, send the recording as is. | Multiple people talking at the same time, or at different volumes may be interpreted as background noise and ignored. |
| Use word and phrase hints to add names and terms to the vocabulary and to boost the accuracy for specific words and phrases. | The recognizer has a very large vocabulary, however terms and proper names that are out-of-vocabulary will not be recognized. |

## Notes

- Sampling rate: if possible, set the sampling rate of the audio source to 16000 Hz. For headerless codecs, use `explicit_decoding_config` in `RecognitionConfig` to set `sample_rate_hertz` to match the native sample rate of the audio source (instead of re-sampling); for codecs with a header, use `auto_decoding_config` to automatically choose the correct sampling rate.
- Frame size (streaming): any frame size is acceptable; larger frames are more efficient but add latency; a 100-millisecond frame size is recommended as a good tradeoff between latency and efficiency.
- Audio preprocessing: position the microphone as close as possible to the person that is speaking, particularly when background noise is present; avoid audio clipping; do not use automatic gain control (AGC); disable all noise reduction processing; listen to some sample audio (it should sound clear, without distortion or unexpected noise).
- Request configuration: a `RecognitionConfig` that describes the correct `sampleRateHertz` and `encoding`, and a `Recognizer` with the correct `language_codes` and `model`, result in the most accurate transcription and billing for your request.
- Noise-reduction signal processing applied before sending audio typically reduces recognition accuracy; the service is designed to handle noisy audio.
- Snippet taken from https://docs.cloud.google.com/speech-to-text/docs/quickstarts/transcribe-api (the page has no code of its own).
- The quickstart source does not state which operating systems support `base64 -w 0`.
- If results are still unexpected, see https://docs.cloud.google.com/speech-to-text/docs/support.
- Source: https://docs.cloud.google.com/speech-to-text/docs/best-practices (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/speech-to-text/docs/quickstarts/transcribe-api (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [encoding.md](./encoding.md)
- [multi-channel.md](./multi-channel.md)
- [streaming-recognize.md](./streaming-recognize.md)
- [transcribe-api.md](./transcribe-api.md)

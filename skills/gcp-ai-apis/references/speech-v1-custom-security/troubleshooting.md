---
source: https://docs.cloud.google.com/speech-to-text/docs/troubleshooting
---

# Speech-to-Text Troubleshooting

Troubleshooting steps for authentication, empty responses, timeouts, low transcript quality, permission, argument and quota errors in Cloud Speech-to-Text.

## Signature / Usage

### Inspect audio metadata with ffprobe

```text
$ ffprobe commercial_mono.wav
[...]
Input #0, wav, from 'commercial_mono.wav':
  Duration: 00:00:35.75, bitrate: 128 kb/s
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 8000 Hz, 1 channels, s16, 128 kb/s
```

The file has 8,000 Hz, one channel and LINEAR16 encoding (s16); use this in `RecognitionConfig`.

### Play audio with SoX

```bash
play audio.flac
```

LINEAR16 files have no header (16-bit, signed-integer, little-endian):

```bash
play --channels=1 --bits=16 --rate=16000 --encoding=signed-integer \
--endian=little audio.raw
```

MULAW files have no header and often use a lower sample rate:

```bash
play --channels=1 --rate=8000 --encoding=u-law audio.raw
```

### Convert to FLAC with SoX

```bash
sox audio.wav --channels=1 --bits=16 audio.flac
sox audio.ogg --channels=1 --bits=16 audio.flac
sox audio.au --channels=1 --bits=16 audio.flac
sox audio.aiff --channels=1 --bits=16 audio.flac
```

Raw stereo, 16-bit, signed, little-endian at 16,000 Hz to FLAC:

```bash
sox --channels=2 --bits=16 --rate=16000 --encoding=signed-integer \
--endian=little audio.raw --channels=1 --bits=16 audio.flac
```

## Notes

- Cannot authenticate: Cloud STT uses Application Default Credentials (ADC); the credentials must be available in the context that calls the API (for example, ADC set up in a terminal may not be visible to code run in an IDE debugger). See https://docs.cloud.google.com/docs/authentication/provide-credentials-adc.
- Empty response (such as an empty `{}` JSON response): commonly incorrect audio metadata in `RecognitionConfig` (or `StreamingRecognitionConfig`), or the audio itself. Get the metadata with `ffprobe`, play the file with SoX, check that encoding, sample rate and channels match the request, convert to FLAC if needed, and run the Quickstart or a sample application with the supplied sample audio before switching to your file.
- `LongRunningRecognize` or `BatchRecognize` returns `TimeoutError: Operation did not complete within the designated timeout`: the request did not complete in the specified timeout; this is not a transcription failure, the results are not ready yet. Send the transcription to a Cloud Storage bucket or extend the timeout in the request.
- `StreamingRecognize` returns `Timeout Error: Long duration elapsed without audio. Audio should be sent close to real time`: if no new chunk arrives every few seconds, the connection is closed; decrease the time between audio chunks.
- `StreamingRecognize` returns `409 Max duration of 5 minutes reached for stream`: the streaming limit is five minutes of audio; close the stream and open a new one when getting close to the limit.
- Short utterances (**Yes**, **No**, **Next**) missing: test other models, add speech adaptation and boost missing words, and with streaming input try `single_utterance=true`.
- Consistently misrecognized words (for example **a** recognized as **8**): test other models, add speech adaptation and boost (class tokens boost whole sets such as digit sequences or addresses), increase `max_alternatives` and choose the first alternative that matches the format you want; post-processing might be necessary.
- Mixed or multi-language input is not supported: Speech-to-Text can transcribe only one language per request.
- Random numbers or hallucinated words during silence or music with Chirp models: the source's solution is to enable Denoiser and SNR-filtering (it links the Chirp 2 page, https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2#denoiser_and_snr-filtering_details) and try different SNR thresholds. For `chirp_3` this applies to streaming only: the Chirp 3 page says "For `chirp_3`, `denoiser_config` applies only to `Speech.StreamingRecognize` and has no effect on `Recognize` or `BatchRecognize`." and "The denoiser doesn't remove background human voices." For `chirp_3` with `Recognize` or `BatchRecognize`, the same note says "For noisy 8 kHz telephony audio, send 16 kHz audio or denoise upstream." The note continues "You can also use `ENDPOINTING_SENSITIVITY_STANDARD` or `ENDPOINTING_SENSITIVITY_SHORT` to reduce unintended transcriptions."; that setting is for streaming only: `endpointing_sensitivity` is a field of `StreamingRecognitionFeatures` ("Optional. Endpointing sensitivity for this stream.", googleapis `google/cloud/speech/v2/cloud_speech.proto` at commit `b2f57f3efafac433fc1f50b4aaf128bb117f6a47`), and the Chirp 3 page lists it for streaming and real-time applications. See [chirp-3.md](../speech-models-adaptation/chirp-3.md) (https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3, retrieved 2026-11-28).
- `Permission denied to access GCS object BUCKET-PATH` (`PROJECT-ID@gcp-sa-speech.iam.gserviceaccount.com does not have storage.buckets.get access`): provide permission for the Speech-to-Text service account `service-PROJECT_NUMBER@gcp-sa-speech.iam.gserviceaccount.com` to access the file in the `BUCKET-PATH` bucket (see [overview.md](../speech-overview-recognize/overview.md) for granting it access to Cloud Storage files in another project).
- Corrected from the official docs: the Solution reads "Provide permission for PROJECT_ID@gcp-sa-speech.iam.gserviceaccount.com to access file in BUCKET-PATH bucket."; the Speech-to-Text overview and the encryption setup page give the service account email address as `service-PROJECT_NUMBER@gcp-sa-speech.iam.gserviceaccount.com` (https://docs.cloud.google.com/speech-to-text/docs/overview and https://docs.cloud.google.com/speech-to-text/docs/set-up-encryption, retrieved 2026-11-28). The error message is quoted as printed.
- `400` `INVALID_ARGUMENT` "Request contains an invalid argument.": check the arguments against the API documentation and make sure the selected endpoint matches the location in the request or resource.
- `RESOURCE_EXHAUSTED: Resource has been exhausted (e.g. check quota)`: request a quota adjustment (https://docs.cloud.google.com/docs/quotas/help/request_increase).
- `INVALID_ARGUMENT: Request audio can be a maximum of 10485760 bytes.`: decrease the size of the audio chunks sent; the source recommends 100 ms chunks for best latency and to avoid the audio limit.
- No Cloud Logging from Speech-to-Text: data logging is disabled by default; enable it at project level (https://docs.cloud.google.com/speech-to-text/docs/enable-data-logging).
- Model choice: short-form models (such as `latest_short` and `command_and_search`) suit short audio and return as soon as they detect silence; long-form models are less sensitive to silence as the end of audio.
- Source inconsistency: the page lists `latest_short, phone_call, video and default` as long-form models although it lists `latest_short` as short-form two sentences earlier; and its encoding step says to compare the audio with the parameters sent in `RecognitionConfig`, then to change `"sampleRateHertz"` in `InitialRecognizeRequest`. Copied as printed.
- The `ffprobe` example prints `[...]` as an elision in the output; the Speech UI (https://console.cloud.google.com/speech) can be used to try configurations.
- Distance: quota increases and ADC setup in general belong to `gcp-foundation`.
- Omitted: the error output blocks (summarized in the Notes above) and the expected SoX listing for a FLAC file.
- Source: https://docs.cloud.google.com/speech-to-text/docs/troubleshooting (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [speech-to-text-requests.md](./speech-to-text-requests.md)
- [iam.md](./iam.md)

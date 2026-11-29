---
source: https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3
---

# Chirp 3: Transcription (Speech-to-Text V2)

Chirp 3 is the latest generation of Google's multilingual Automatic Speech Recognition (ASR)-specific generative models, with enhanced accuracy and speed beyond previous Chirp models, plus diarization and automatic language detection. Chirp 3: Transcription is exclusively available within the Speech-to-Text API V2; the model identifier is `chirp_3`. It requires a regional or multi-regional API endpoint such as `us-speech.googleapis.com`.

## Signature / Usage

### Synchronous recognition

```python
import os

from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech
from google.api_core.client_options import ClientOptions

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
REGION = "us"

def transcribe_sync_chirp3(
   audio_file: str
) -> cloud_speech.RecognizeResponse:
   """Transcribes an audio file using the Chirp 3 model of Google Cloud Speech-to-Text V2 API.
   Args:
       audio_file (str): Path to the local audio file to be transcribed.
           Example: "resources/audio.wav"
   Returns:
       cloud_speech.RecognizeResponse: The response from the Speech-to-Text API containing
       the transcription results.
   """

   # Instantiates a client
   client = SpeechClient(
       client_options=ClientOptions(
           api_endpoint=f"{REGION}-speech.googleapis.com",
       )
   )

   # Reads a file as bytes
   with open(audio_file, "rb") as f:
       audio_content = f.read()

   config = cloud_speech.RecognitionConfig(
       auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
       language_codes=["en-US"],
       model="chirp_3",
   )

   request = cloud_speech.RecognizeRequest(
       recognizer=f"projects/{PROJECT_ID}/locations/{REGION}/recognizers/_",
       config=config,
       content=audio_content,
   )

   # Transcribes the audio into text
   response = client.recognize(request=request)

   for result in response.results:
       print(f"Transcript: {result.alternatives[0].transcript}")

   return response
```

### Batch recognition with speaker diarization

```python
import os

from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech
from google.api_core.client_options import ClientOptions

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
REGION = "us"

def transcribe_batch_chirp3(
   audio_uri: str,
) -> cloud_speech.BatchRecognizeResults:
   """Transcribes an audio file from a Google Cloud Storage URI using the Chirp 3 model of Google Cloud Speech-to-Text V2 API.
   Args:
       audio_uri (str): The Google Cloud Storage URI of the input
         audio file. E.g., gs://[BUCKET]/[FILE]
   Returns:
       cloud_speech.RecognizeResponse: The response from the
         Speech-to-Text API containing the transcription results.
   """

   # Instantiates a client.
   client = SpeechClient(
       client_options=ClientOptions(
           api_endpoint=f"{REGION}-speech.googleapis.com",
       )
   )

   config = cloud_speech.RecognitionConfig(
       auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
       language_codes=["en-US"],  # Use "auto" to detect language.
       model="chirp_3",
       features=cloud_speech.RecognitionFeatures(
           # Enable diarization by setting empty diarization configuration.
           diarization_config=cloud_speech.SpeakerDiarizationConfig(),
       ),
   )

   file_metadata = cloud_speech.BatchRecognizeFileMetadata(uri=audio_uri)

   request = cloud_speech.BatchRecognizeRequest(
       recognizer=f"projects/{PROJECT_ID}/locations/{REGION}/recognizers/_",
       config=config,
       files=[file_metadata],
       recognition_output_config=cloud_speech.RecognitionOutputConfig(
           inline_response_config=cloud_speech.InlineOutputConfig(),
       ),
   )

   # Creates audio transcription job.
   operation = client.batch_recognize(request=request)

   print("Waiting for transcription job to complete...")
   response = operation.result(timeout=120)

   for result in response.results[audio_uri].transcript.results:
       print(f"Transcript: {result.alternatives[0].transcript}")
       print(f"Detected Language: {result.language_code}")
       print(f"Speakers per word: {result.alternatives[0].words}")

   return response.results[audio_uri].transcript
```

### Streaming with the denoiser

The source block indents every line by one space; the common indentation is removed here.

```python
import os

from google.api_core.client_options import ClientOptions
from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
REGION = "us"

def transcribe_streaming_chirp3_denoiser(
    audio_file: str,
) -> list[cloud_speech.StreamingRecognizeResponse]:
    """Streams an audio file to Chirp 3 with the denoiser enabled."""
    client = SpeechClient(
        client_options=ClientOptions(
            api_endpoint=f"{REGION}-speech.googleapis.com",
        )
    )

    recognition_config = cloud_speech.RecognitionConfig(
        auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
        language_codes=["en-US"],
        model="chirp_3",
        denoiser_config=cloud_speech.DenoiserConfig(
            denoise_audio=True,
            snr_threshold=0.0,
        ),
    )
    config_request = cloud_speech.StreamingRecognizeRequest(
        recognizer=f"projects/{PROJECT_ID}/locations/{REGION}/recognizers/_",
        streaming_config=cloud_speech.StreamingRecognitionConfig(
            config=recognition_config,
        ),
    )

    def requests():
        yield config_request
        with open(audio_file, "rb") as f:
            while chunk := f.read(4096):
                yield cloud_speech.StreamingRecognizeRequest(audio=chunk)

    responses_iterator = client.streaming_recognize(requests=requests())
    responses = []
    for response in responses_iterator:
        responses.append(response)
        for result in response.results:
            if result.is_final:
                print(f"Transcript: {result.alternatives[0].transcript}")
    return responses
```

## Options / Props

### Model

| Model | Model identifier |
|---|---|
| Chirp 3 | `chirp_3` |

### API methods

| API version | API method | Support |
|---|---|---|
| V2 | `Speech.StreamingRecognize` (good for streaming and real-time audio) | Supported |
| V2 | `Speech.Recognize` (good for audio shorter than one minute) | Supported |
| V2 | `Speech.BatchRecognize` (good for long audio 1 minute to 1 hour in general, but up to 20 minutes with word-level timestamp enabled) | Supported |

### Features

| Feature | Description | Launch stage |
|---|---|---|
| Automatic punctuation | Automatically generated by the model and can be optionally disabled. | GA |
| Automatic capitalization | Automatically generated by the model and can be optionally disabled. | GA |
| Utterance-level timestamps | Automatically generated by the model. Available only in `Speech.StreamingRecognize` | GA |
| Speaker diarization | Automatically identifies the different speakers in a single-channel audio sample. Available in `Speech.Recognize` and `Speech.BatchRecognize`. | GA |
| Speech adaptation (biasing) | Provides prompt-based phrase hints to improve recognition accuracy for specific terms or proper nouns. | GA |
| Word-level timestamps | Generates timestamps for each transcribed word when enabled, which might slightly reduce transcription accuracy. Available in `Speech.Recognize` and `Speech.BatchRecognize`, and unsupported in `Speech.StreamingRecognize`. | GA |
| Language-agnostic audio transcription | Automatically infers and transcribes in the most prevalent language. | GA |
| Custom prompt | Provides customized transcription formatting instructions to the model. | Preview |

Chirp 3 doesn't support the following features:

| Feature | Description |
|---|---|
| Word-level confidence scores | The API returns a value, but it isn't truly a confidence score. |

## Notes

- `chirp_3` is not available on the `global` endpoint; use a regional or multi-regional endpoint (`us-speech.googleapis.com`; the endpointing sample comments also name `eu` and regions such as `asia-southeast1`). Supported locations, locales and features: https://docs.cloud.google.com/speech-to-text/docs/speech-to-text-supported-languages (filter by `chirp_3`) and the Locations API https://docs.cloud.google.com/speech-to-text/docs/locations
- Diarization works in `Recognize` and `BatchRecognize`, not in `StreamingRecognize`; it also works with `auto` language detection if the spoken language supports diarization.
- Language-agnostic transcription: set `language_codes=["auto"]`. Language-restricted: for example `["en-US", "fr-FR"]` focuses the model on the most probable languages.
- Large, untargeted `PhraseSet` lists can degrade general accuracy and increase unintended transcriptions during silence or noise; keep lists focused on rare terms. See [adaptation-model.md](./adaptation-model.md).
- For `chirp_3`, `denoiser_config` applies only to `Speech.StreamingRecognize` and has no effect on `Recognize` or `BatchRecognize`. The denoiser doesn't remove background human voices. For noisy 8 kHz telephony audio, send 16 kHz audio or denoise upstream; `ENDPOINTING_SENSITIVITY_STANDARD` or `ENDPOINTING_SENSITIVITY_SHORT` can also reduce unintended transcriptions. `endpointing_sensitivity` is a field of `StreamingRecognitionFeatures` ("Optional. Endpointing sensitivity for this stream.", googleapis `google/cloud/speech/v2/cloud_speech.proto` at commit `b2f57f3efafac433fc1f50b4aaf128bb117f6a47`), so it applies to `StreamingRecognize` only, not to `Recognize` or `BatchRecognize`.
- Model adaptation constraints (Chirp 3 applies adaptation phrases through the model prompt): a request can include up to 1,000 total phrases across all inline and referenced `PhraseSet` resources; exceeding 1,000 phrases returns an `INVALID_ARGUMENT` error. Chirp 3 ignores numeric `boost` values on `PhraseSet` and `Phrase` entries (if provided, values must still be in the valid `0` to `20` range).
- Denoiser (`denoiser_config` on `RecognitionConfig`): set `denoise_audio=true` to reduce non-speech background noise such as music, rain, or traffic; set `snr_threshold` to a value greater than `0.0` to skip audio segments with a low signal-to-noise ratio (`0.0` disables threshold filtering).
- Endpointing sensitivity (`endpointing_sensitivity`, for streaming and real-time applications): `ENDPOINTING_SENSITIVITY_STANDARD` (default) balances latency and accuracy and is optimized for most use cases, including long-form dictation and natural conversation; `ENDPOINTING_SENSITIVITY_SHORT` is optimized for short utterances such as single sentences or commands and responds faster than standard; `ENDPOINTING_SENSITIVITY_SUPERSHORT` is optimized for very short commands or single words ("Yes", "No", "Stop"), offers the lowest latency, finalizes immediately upon detecting the end of speech, and is recommended only where speed is critical and utterances are brief.
- Endpointing: increasing sensitivity to minimize latency might "cut off" a user who pauses briefly while speaking.
- Custom prompt (Preview) is set with `RecognitionFeatures(custom_prompt_config=CustomPromptConfig(custom_prompt=...))`; the source shows a Python sample (formatting examples such as capitalizing special words or a date format) that is not copied here.
- The source also shows streaming, auto-detect, language-restricted, adaptation and endpointing Python samples and Google Cloud console steps, which are omitted.
- Source: https://docs.cloud.google.com/speech-to-text/docs/models/chirp-3 (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [chirp-2.md](./chirp-2.md)
- [transcription-model.md](./transcription-model.md)
- [adaptation-model.md](./adaptation-model.md)
- [multiple-languages.md](./multiple-languages.md)

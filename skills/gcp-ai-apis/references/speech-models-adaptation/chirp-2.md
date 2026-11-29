---
source: https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2
---

# Chirp 2: Transcription and Speech Translation (Speech-to-Text V2)

Chirp 2 is Google's multilingual ASR-specific model that improves on the original Chirp model in accuracy and speed and adds word-level timestamps, model adaptation, and speech translation. It is exclusively available within the Speech-to-Text API V2; the model identifier is `chirp_2`.

## Signature / Usage

### Denoiser and SNR-filtering

Adapted (not in the official docs): the `denoiser_config` dictionary keys are quoted strings, because the source's unquoted `denoise_audio` / `snr_threshold` are undefined Python names (`NameError`).

```python
import os

from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech
from google.api_core.client_options import ClientOptions

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")

def transcribe_sync_chirp2_with_timestamps(
    audio_file: str
) -> cloud_speech.RecognizeResponse:
    """Transcribes an audio file using the Chirp 2 model of Google Cloud Speech-to-Text V2 API, providing word-level timestamps for each transcribed word.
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
            api_endpoint="us-central1-speech.googleapis.com",
        )
    )

    # Reads a file as bytes
    with open(audio_file, "rb") as f:
        audio_content = f.read()

    config = cloud_speech.RecognitionConfig(
        auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
        language_codes=["en-US"],
        model="chirp_2",
        denoiser_config={
            "denoise_audio": True,
            # Medium snr threshold
            "snr_threshold": 20.0,
        }
    )

    request = cloud_speech.RecognizeRequest(
        recognizer=f"projects/{PROJECT_ID}/locations/us-central1/recognizers/_",
        config=config,
        content=audio_content,
    )

    # Transcribes the audio into text
    response = client.recognize(request=request)

    for result in response.results:
        print(f"Transcript: {result.alternatives[0].transcript}")

    return response
```

## Options / Props

### Model and API methods

| Model | Model identifier |
|---|---|
| Chirp 2 | `chirp_2` |

| Model | Model identifier | Language support |
|---|---|---|
| `V2` | `Speech.StreamingRecognize` (good for streaming and real-time audio) | Limited\* |
| `V2` | `Speech.Recognize` (good for short audio \< 1 min) | On par with Chirp |
| `V2` | `Speech.BatchRecognize` (good for long audio 1 min to 8 hrs) | On par with Chirp |

### Regional availability

| Google Cloud Zone | Launch Readiness |
|---|---|
| `us-central1` | Private GA |
| `europe-west4` | Private GA |
| `asia-southeast1` | Private GA |

### `StreamingRecognize` languages

| Language | BCP-47 Code |
|---|---|
| Chinese (Simplified, China) | `cmn-Hans-CN` |
| Chinese (Traditional, Taiwan) | `cmn-Hant-TW` |
| Chinese, Cantonese (Traditional Hong Kong) | `yue-Hant-HK` |
| English (Australia) | `en-AU` |
| English (India) | `en-IN` |
| English (United Kingdom) | `en-GB` |
| English (United States) | `en-US` |
| French (Canada) | `fr-CA` |
| French (France) | `fr-FR` |
| German (Germany) | `de-DE` |
| Italian (Italy) | `it-IT` |
| Japanese (Japan) | `ja-JP` |
| Korean (South Korea) | `ko-KR` |
| Portuguese (Brazil) | `pt-BR` |
| Spanish (Spain) | `es-ES` |
| Spanish (United States) | `es-US` |

### Speech translation to English

| Source -> Target Language | Source -> Target Language Code |
|---|---|
| Arabic (Egypt) -> English | `ar-EG` -> `en-US` |
| Arabic (Gulf) -> English | `ar-x-gulf` -> `en-US` |
| Arabic (Levant) -> English | `ar-x-levant` -> `en-US` |
| Arabic (Maghrebi) -> English | `ar-x-maghrebi` -> `en-US` |
| Catalan (Spain) -> English | `ca-ES` -> `en-US` |
| Welsh (United Kingdom) -> English | `cy-GB` -> `en-US` |
| German (Germany) -> English | `de-DE` -> `en-US` |
| Spanish (Latin America) -> English | `es-419` -> `en-US` |
| Spanish (Spain) -> English | `es-ES` -> `en-US` |
| Spanish (United States) -> English | `es-US` -> `en-US` |
| Estonian (Estonia) -> English | `et-EE` -> `en-US` |
| French (Canada) -> English | `fr-CA` -> `en-US` |
| French (France) -> English | `fr-FR` -> `en-US` |
| Persian (Iran) -> English | `fa-IR` -> `en-US` |
| Indonesian (Indonesia) -> English | `id-ID` -> `en-US` |
| Italian (Italy) -> English | `it-IT` -> `en-US` |
| Japanese (Japan) -> English | `ja-JP` -> `en-US` |
| Latvian (Latvia) -> English | `lv-LV` -> `en-US` |
| Mongolian (Mongolia) -> English | `mn-MN` -> `en-US` |
| Dutch (Netherlands) -> English | `nl-NL` -> `en-US` |
| Portuguese (Brazil) -> English | `pt-BR` -> `en-US` |
| Russian (Russia) -> English | `ru-RU` -> `en-US` |
| Slovenian (Slovenia) -> English | `sl-SI` -> `en-US` |
| Swedish (Sweden) -> English | `sv-SE` -> `en-US` |
| Tamil (India) -> English | `ta-IN` -> `en-US` |
| Turkish (Turkey) -> English | `tr-TR` -> `en-US` |
| Chinese (Simplified, China) -> English | `cmn-Hans-CN` -> `en-US` |

### Speech translation from English

| Source -> Target Language | Source -> Target Language Code |
|---|---|
| English -> Arabic (Egypt) | `en-US` -> `ar-EG` |
| English -> Arabic (Gulf) | `en-US` -> ar-`x-gulf` |
| English -> Arabic (Levant) | `en-US` -> ar-`x-levant` |
| English -> Arabic (Maghrebi) | `en-US` -> ar-`x-maghrebi` |
| English -> Catalan (Spain) | `en-US` -> `ca-ES` |
| English -> Welsh (United Kingdom) | `en-US` -> `cy-GB` |
| English -> German (Germany) | `en-US` -> `de-DE` |
| English -> Estonian (Estonia) | `en-US` -> `et-EE` |
| English -> Persian (Iran) | `en-US` -> `fa-IR` |
| English -> Indonesian (Indonesia) | `en-US` -> `id-ID` |
| English -> Japanese (Japan) | `en-US` -> `ja-JP` |
| English -> Latvian (Latvia) | `en-US` -> `lv-LV` |
| English -> Mongolian (Mongolia) | `en-US` -> `mn-MN` |
| English -> Slovenian (Slovenia) | `en-US` -> `sl-SI` |
| English -> Swedish (Sweden) | `en-US` -> `sv-SE` |
| English -> Tamil (India) | `en-US` -> `ta-IN` |
| English -> Turkish (Turkey) | `en-US` -> `tr-TR` |
| English -> Chinese (Simplified, China) | `en-US` -> `cmn-Hans-CN` |

### Features

| Feature | Description |
|---|---|
| Automatic punctuation | Automatically generated by the model and can be optionally disabled. |
| Automatic capitalization | Automatically generated by the model and can be optionally disabled. |
| Speech adaptation (Biasing) | Provide hints to the model in the form of simple words or phrases to improve recognition accuracy for specific terms or proper nouns. Class tokens or custom classes are not supported. |
| Word-timings (Timestamps) | Automatically generated by the model and can be optionally enabled. It is possible that transcrption quality and speed will degrade slightly. |
| Profanity filter | Detect profane words and return only the first letter followed by asterisks in the transcript (for example, f\*\*\*). |
| Language-agnostic audio transcription | The model automatically infers the spoken language in your audio file and transcribes in the most prevalent language. |
| Language-specific translation | The model automatically translates from the spoken language to the target language. |
| Forced normalization | If defined in the request body, the API will perform string replacements on specific terms or phrases, ensuring consistency in the transcription. |
| Word-level confidence scores | The API returns a value, but it isn't truly a confidence score. In the case of translation, confidence scores are not returned. |
| Denoiser and SNR-filtering | Denoise the audio before sending it to the model. Filter out audio segments if the SNR is lower than the specified threshold. |

Chirp 2 does not support the following features:

| Feature | Description |
|---|---|
| Diarization | Not supported |
| Language Detection | Not supported |

### Recommended SNR threshold values

| Denoise audio | SNR threshold | Speech sensitivity |
|---|---|---|
| true | 10.0 | high |
| true | 20.0 | medium |
| true | 40.0 | low |
| true | 100.0 | very low |
| false | 0.5 | high |
| false | 1.0 | medium |
| false | 2.0 | low |
| false | 5.0 | very low |

## Notes

- Source inconsistency: the feature table lists "Language-agnostic audio transcription" as supported, while the unsupported table lists "Language Detection" as "Not supported". Both are copied as written.
- Regional availability and per-model language support change; the source points to the Locations API https://docs.cloud.google.com/speech-to-text/docs/locations and the language list https://docs.cloud.google.com/speech-to-text/docs/speech-to-text-supported-languages (`BatchRecognize` offers the most extensive language support).
- Speech translation language support is not symmetrical: A to B may be available while B to A is not.
- `snr_threshold`: a reasonable value can be set from `0` - `1000`; `0` means don't filter anything, `1000` means filter everything; a higher value requires louder speech relative to background noise. The denoiser cannot remove background human voices. For voice-only use set `denoise_audio=true` to increase the sensitivity of SNR-filtering; to avoid transcribing background speech consider `denoise_audio=false` with a lower threshold.
- Corrected from the official docs: the denoiser sample's `denoiser_config` dictionary used the unquoted keys `denoise_audio: True,` and `snr_threshold: 20.0,`, which are undefined Python names (`NameError`); the keys are now the strings `"denoise_audio"` and `"snr_threshold"`. The function name `transcribe_sync_chirp2_with_timestamps` is kept as the source writes it.
- The `API methods` table header (`Model | Model identifier | Language support`) is copied as the source writes it; its rows hold the API version and method. `*` refers to the source's note that the latest list of supported languages and features for each transcription model is available through the locations API.
- The source's speech translation sample (`translate_sync_chirp2`) is omitted: it sets `language_codes=["fr-FR"]` and `translation_config=cloud_speech.TranslationConfig(target_language="fr-FR")`, a `fr-FR` -> `fr-FR` pair that is not in the supported translation pairs above, and the source does not say which pair was intended. Translation is configured with `TranslationConfig(target_language=...)` on `RecognitionConfig` with `model="chirp_2"`.
- The source also shows streaming, synchronous, batch, language-agnostic, word-level timestamp and model adaptation Python samples and Google Cloud console steps (all using `us-central1-speech.googleapis.com`), which are omitted. `chirp_3` is the later generation: see [chirp-3.md](./chirp-3.md).
- Source: https://docs.cloud.google.com/speech-to-text/docs/models/chirp-2 (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [chirp-3.md](./chirp-3.md)
- [transcription-model.md](./transcription-model.md)
- [adaptation-model.md](./adaptation-model.md)

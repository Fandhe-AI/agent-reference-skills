---
source: https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models
---

# Custom Speech-to-Text Models Overview

Preview. Custom Speech-to-Text models fine-tune a Conformer-based base model with your domain-specific audio and text to improve recognition in difficult acoustic conditions, accents or unusual vocabulary. They are trained, evaluated and deployed in a no-code environment (Google Cloud console and API) and used through the Speech-to-Text V2 API.

## Signature / Usage

Workflow: prepare and upload training data to Cloud Storage, train a new custom model, deploy and manage it using endpoints, then use and evaluate it. Snippet taken from https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/use-model (inference against a deployed endpoint):

```python
from google.api_core import client_options
from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech

def quickstart_v2(
    project_id: str,
    audio_file: str,
) -> cloud_speech.RecognizeResponse:
    """Transcribe an audio file."""
    # Instantiates a client
    client = SpeechClient(
    client_options=client_options.ClientOptions(
      api_endpoint="us-east1-speech.googleapis.com"
    )
  )

    # Reads a file as bytes
    with open(audio_file, "rb") as f:
        content = f.read()

    config = cloud_speech.RecognitionConfig(
        auto_decoding_config=cloud_speech.AutoDetectDecodingConfig(),
        language_codes=["en-US"],
        model="projects/custom-models-walkthrough/locations/us-east1/endpoints/quantum-computing-lectures-custom-model-prod-endpoint",
    )
    request = cloud_speech.RecognizeRequest(
        recognizer=f"projects/custom-models-walkthrough/locations/us-east1/recognizers/_",
        config=config,
        content=content,
    )

    # Transcribes the audio into text
    response = client.recognize(request=request)

    for result in response.results:
        print(f"Transcript: {result.alternatives[0].transcript}")

    return response

```

## Options / Props

### Supported languages for training

| Language | BCP-47 | Base model |
|---|---|---|
| German (Germany) | de-DE | `latest_long` |
| English (Australia) | en-AU | `latest_long` |
| English (United Kingdom) | en-GB | `latest_long` |
| English (India) | en-IN | `latest_long` |
| English (United States) | en-US | `latest_long` |
| Spanish (United States) | es-US | `latest_long` |
| Spanish (Spain) | es-ES | `latest_long` |
| French (Canada) | fr-CA | `latest_long` |
| French (France) | fr-FR | `latest_long` |
| Hindi (India) | hi-IN | `latest_long` |
| Italian (Italy) | it-IT | `latest_long` |
| Japanese (Japan) | ja-JP | `latest_long` |
| Korean (South Korea) | ko-KR | `latest_long` |
| Dutch (Netherlands) | nl-NL | `latest_long` |
| Portuguese (Brazil) | pt-BR | `latest_long` |
| Portuguese (Portugal) | pt-PT | `latest_long` |

### Regions

| Base model | Google Cloud Region | Supported tasks |
|---|---|---|
| `latest_long` | `us-east1` | **Training** and **Deployment** |
| `latest_long` | `europe-west4` | **Training** and **Deployment** |

## Notes

- Preview: subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- Data: minimum 100 audio-hours of training data, either audio-only or audio with the corresponding text transcript as ground-truth, plus a separate dataset of at least 10 audio-hours of validation data with the corresponding text transcript as ground-truth.
- For training you can provide audio only; for evaluation you must provide audio and reference transcriptions.
- After a successful training you can deploy the model in an endpoint with one click and use it through the Speech-to-Text V2 API for inference and benchmarking.
- Quota: each project should have enough default quota for multiple concurrent training jobs; request more if needed. Each serving endpoint has a theoretical limit of 20 queries per second (QPS); request additional serving quota for higher throughput.
- Costs in a typical model lifecycle: training is charged for the number of model-training hours (proportional to the audio-hours in the training dataset; as a rule, training takes a tenth of the number of audio-hours in the dataset), deployment for each hour a model is deployed on an endpoint, and inference for the number of streamed seconds of audio, in alignment with general Cloud Speech-to-Text billing. Prices are not copied; see https://cloud.google.com/speech-to-text/pricing.
- Source: https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/use-model

## Related

- [prepare-data.md](./prepare-data.md)
- [train-model.md](./train-model.md)
- [deploy-model.md](./deploy-model.md)
- [use-model.md](./use-model.md)
- [evaluate-model.md](./evaluate-model.md)

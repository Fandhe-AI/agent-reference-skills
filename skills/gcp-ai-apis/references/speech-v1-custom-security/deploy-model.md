---
source: https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/deploy-model
---

# Deploy and Manage Custom Speech Model Endpoints

Preview. To use a trained Custom Speech-to-Text model in production or benchmarking you deploy it through a dedicated endpoint in a region of your choice. You automatically get programmatic access through a recognizer object, used directly through the V2 API or in the Google Cloud console.

## Signature / Usage

Using the deployed endpoint through the V2 API. Snippet taken from https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/use-model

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

## Notes

- Preview: subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support.
- Create an endpoint (**Endpoints** tab of **Custom Models**, **New Endpoint**): define a name (a unique identifier for the endpoint resource, used to invoke the custom model for inference), the region where the model is deployed (if the model was trained in a different region, a new model copy is created automatically) and the trained custom speech model to expose.
- Deployment completes after a few moments; the endpoint is then ready for inference and benchmarking. Endpoint state and the associated model are shown in the **Endpoints** tab.
- Delete an endpoint (**Endpoints** tab, expand options, **Delete**): make sure no traffic is routed through it, because deleting it stops it from serving requests. Try this in a disposable project first.
- Screenshots are omitted; the source has no code for this page.
- Source: https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/deploy-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/use-model

## Related

- [train-model.md](./train-model.md)
- [use-model.md](./use-model.md)
- [evaluate-model.md](./evaluate-model.md)

---
source: https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/use-model
---

# Use Custom Speech Models

Preview. After a Custom Speech-to-Text model is deployed through a dedicated endpoint, it is available through a recognizer object in the Speech-to-Text V2 API or the console. The model must be **Active** and the endpoint **Deployed**.

## Signature / Usage

Example project `custom-models-walkthrough`, custom model `quantum-computing-lectures-custom-model`, endpoint `quantum-computing-lectures-custom-model-prod-endpoint` in region `us-east1`:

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
- In the sample, `model` is the endpoint resource (`projects/custom-models-walkthrough/locations/us-east1/endpoints/quantum-computing-lectures-custom-model-prod-endpoint`), the client uses `api_endpoint="us-east1-speech.googleapis.com"`, and the recognizer is `projects/custom-models-walkthrough/locations/us-east1/recognizers/_`.
- If you create a recognizer object in a different region than the one the endpoint was created in, the request fails.
- Source inconsistency: the source calls the sample "the batch transcription request", but it calls `client.recognize` with inline `content`.
- The sample passes `project_id` but hard-codes the walkthrough project in the resource names; replace them with your own project, region and endpoint.
- Source: https://docs.cloud.google.com/speech-to-text/docs/custom-speech-models/use-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-model.md](./deploy-model.md)
- [evaluate-model.md](./evaluate-model.md)
- [migration.md](./migration.md)

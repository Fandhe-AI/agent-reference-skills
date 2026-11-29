---
source: https://docs.cloud.google.com/translate/docs/detect-language
---

# Detecting the language of text

Shows how to detect the language of input text with Cloud Translation. The examples are the Advanced (v3) form: a `POST` to the `detectLanguage` method returns a list of detected languages with confidence.

## Signature / Usage

Complete the Cloud Translation setup first (project, enabled API, authentication).

### Request URL

```text
POST https://translation.googleapis.com/v3/projects/PROJECT_NUMBER_OR_ID/locations/global:detectLanguage
```

### Request body and call (REST)

```json
{
   "content":"Доктор Ватсон, иди сюда!"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER_OR_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://translation.googleapis.com/v3/projects/PROJECT_NUMBER_OR_ID/locations/global:detectLanguage"
```

Response:

```json
{
  "languages": [
    {
      "languageCode": "ru",
      "confidence": 1
    }
  ]
}
```

### Python

```python
from google.cloud import translate


def detect_language(
    project_id: str = "YOUR_PROJECT_ID",
) -> translate.DetectLanguageResponse:
    """Detecting the language of a text string.

    Args:
        project_id: The GCP project ID.

    Returns:
        The detected language of the text.
    """
    client = translate.TranslationServiceClient()

    location = "global"

    parent = f"projects/{project_id}/locations/{location}"

    # Detail on supported types can be found here:
    # https://cloud.google.com/translate/docs/supported-formats
    response = client.detect_language(
        content="Hello, world!",
        parent=parent,
        mime_type="text/plain",  # mime types: text/plain, text/html
    )

    # Display list of detected languages sorted by detection confidence.
    # The most probable language is first.
    for language in response.languages:
        # The language detected
        print(f"Language code: {language.language_code}")
        # Confidence of detection result for this language
        print(f"Confidence: {language.confidence}")

    return response
```

## Notes

- In the response, `languageCode` provides the language code of the language detected; `confidence` is a range from 0 to 1, where 1 is 100% confident.
- `project-id` works as well as the project number in the URL, but the project number is preferred going forward.
- The client library samples list the detected languages sorted by detection confidence; the most probable language is first. `mime_type` can be `text/plain` or `text/html`.
- Client library samples use Application Default Credentials. For `locations`, the Java sample comments list supported locations as `global`, a glossary location, or a model location, with glossaries hosted in `us-central1` and custom models in the location of the model (`us-central1`).
- The source also shows Go, Java and Node.js samples, PowerShell, and C#, PHP and Ruby pointers. The source page offers an Advanced / Basic version switch; only the Advanced version is in the retrieved copy.
- Source: https://docs.cloud.google.com/translate/docs/detect-language (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [translate-text.md](./translate-text.md)
- [api-overview.md](./api-overview.md)

---
source: https://docs.cloud.google.com/translate/docs/translate-text
---

# Translating text

Shows how to translate sample text with both the Basic (v2) and Advanced (v3) editions of Cloud Translation. Both give access to the standard Neural Machine Translation (NMT) model and the Translation LLM. Basic gives straightforward, immediate access; Advanced is optimized for customization and long-form content, and also offers custom models, document translation and glossaries. Model selection, the Translation LLM through the Basic API and transliteration are on [translate-text-models-transliteration.md](./translate-text-models-transliteration.md).

## Signature / Usage

Complete the Cloud Translation setup first (project, enabled API, authentication).

### Advanced text translation (REST)

```text
POST https://translation.googleapis.com/v3/projects/PROJECT_NUMBER_OR_ID:translateText
```

```json
{
  "sourceLanguageCode": "en",
  "targetLanguageCode": "ru",
  "contents": ["Dr. Watson, come here!", "Bring me some coffee!"]
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER_OR_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://translation.googleapis.com/v3/projects/PROJECT_NUMBER_OR_ID:translateText"
```

### Advanced text translation (Python)

```python
import os

# Import the Google Cloud Translation library.
from google.cloud import translate_v3

PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT")


def translate_text(
    text: str = "YOUR_TEXT_TO_TRANSLATE",
    source_language_code: str = "en-US",
    target_language_code: str = "fr",
) -> translate_v3.TranslationServiceClient:
    """Translate Text from a Source language to a Target language.
    Args:
        text: The content to translate.
        source_language_code: The code of the source language.
        target_language_code: The code of the target language.
            For example: "fr" for French, "es" for Spanish, etc.
            Find available languages and codes here:
            https://cloud.google.com/translate/docs/languages#neural_machine_translation_model
    """

    # Initialize Translation client.
    client = translate_v3.TranslationServiceClient()
    parent = f"projects/{PROJECT_ID}/locations/global"

    # MIME type of the content to translate.
    # Supported MIME types:
    # https://cloud.google.com/translate/docs/supported-formats
    mime_type = "text/plain"

    # Translate text from the source to the target language.
    response = client.translate_text(
        contents=[text],
        parent=parent,
        mime_type=mime_type,
        source_language_code=source_language_code,
        target_language_code=target_language_code,
    )

    # Display the translation for the text.
    # For example, for "Hello! How are you doing today?":
    # Translated text: Bonjour comment vas-tu aujourd'hui?
    for translation in response.translations:
        print(f"Translated text: {translation.translated_text}")

    return response
```

### Basic text translation (REST)

```text
POST https://translation.googleapis.com/language/translate/v2
```

Adapted (not in the official docs): `q` is an array (`["..."]`) instead of a bare string, because `q` is a repeated (`"type": "array"`) field of `TranslateTextRequest` in the `translate` `v2` Discovery document.

```json
{
  "q": ["The Great Pyramid of Giza (also known as the Pyramid of Khufu or the Pyramid of Cheops) is the oldest and largest of the three pyramids in the Giza pyramid complex."],
  "source": "en",
  "target": "es",
  "format": "text"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER_OR_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://translation.googleapis.com/language/translate/v2"
```

## Notes

- Advanced input can be plain text or HTML. Only the text between tags is translated; the output keeps the (untranslated) HTML tags, with the translated text between them to the extent possible. Other markup such as XML is not supported and the result is undefined.
- Source and target languages are identified by ISO-639 codes. Multiple strings can be sent in `contents`; the `translations` array in the response lists the translations in the same order as the corresponding source array (the source's sample response for the request above is `"Доктор Ватсон, иди сюда!"` and `"Принеси мне кофе!"`, shown with trailing commas, so it is not reproduced as JSON).
- `PROJECT_NUMBER_OR_ID` is the numeric or alphanumeric ID of your Google Cloud project. The Advanced example uses the access token of a service account set up for the project with the Google Cloud CLI (see the Setup page).
- Basic (v2) supports only standard NMT and standard LLM models, not customized models; by default it uses the Google NMT model. Cloud Translation previously offered a Phrase-Based Machine Translation (PBMT) model (also known as the `base` model); if you specify it, the NMT model is used instead. Customized models, glossaries and document translation need Advanced (v3).
- Corrected from the official docs: the Basic request body has `"q": "The Great Pyramid of Giza (also known as the Pyramid of Khufu or the Pyramid of Cheops) is the oldest and largest of the three pyramids in the Giza pyramid complex.",` (a string for a repeated field).
- The source also shows PowerShell, Go, Java and Node.js (Advanced and Basic) variants, a Basic Python sample (`google.cloud.translate_v2`), and C#, PHP and Ruby pointers.
- Source: https://docs.cloud.google.com/translate/docs/translate-text (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [translate-text-models-transliteration.md](./translate-text-models-transliteration.md)
- [detect-language.md](./detect-language.md)
- [translation-llm.md](./translation-llm.md)
- [migrate-to-v3.md](./migrate-to-v3.md)
- [api-overview.md](./api-overview.md)

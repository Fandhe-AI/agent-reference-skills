---
source: https://docs.cloud.google.com/translate/docs/translation-llm
---

# Translation LLM (TLLM) model

TLLM is Google's latest state-of-the-art translation model, a Large Language Model that provides the highest available quality of translation. It achieves significantly better MetricX and COMET scores on difficult workloads compared to other translation models. It supports customization as well as the more lightweight Adaptive Translation. Its model ID is `general/translation-llm`.

## Signature / Usage

Access needs a Google Cloud project with the Cloud Translation - Basic API or Cloud Translation - Advanced API enabled and credentials for authenticated calls. For client libraries, v3 is required for Cloud Translation - Advanced API features. In the examples, `PROJECT_ID` is the project ID and `REGION_NAME` is the technical name of the Google Cloud region where the operation runs (such as `us-central1`); languages use ISO-639 codes.

### Text translation REST example (Advanced, v3)

Adapted (not in the official docs): a missing comma after `"sourceLanguageCode": "en"` is added; the source JSON is invalid without it.

```json
{
  "contents": ["This is text that I would like to have translated.",
               "It can include up to 1024 strings."],
  "mimeType": "text/plain",
  "sourceLanguageCode": "en",
  "targetLanguageCode": "it",
  "model": "projects/PROJECT_ID/locations/REGION_NAME/models/general/translation-llm"
}
```

Adapted (not in the official docs): the request URL names the same location as the `model` (`locations/REGION_NAME`); the source calls `projects/PROJECT_ID:translateText`, which is a global call.

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://translation.googleapis.com/v3/projects/PROJECT_ID/locations/REGION_NAME:translateText"
```

The response from the source:

```json
{
  "translations": [
    {
      "translatedText": "Este es el texto que me gustaría traducir.",
      "model": "projects/PROJECT_ID/locations/REGION_NAME/models/general/translation-llm"
    },
    {
      "translatedText": "Puede incluir hasta 1024 cadenas.",
      "model": "projects/PROJECT_ID/locations/REGION_NAME/models/general/translation-llm"
    }
  ]
}
```

### Text translation REST example (Basic, v2)

Use the Basic (V2) REST API to call the standard `Translation LLM` model. An API key is required for authentication.

```bash
curl -X POST \
     -H "Content-Type: application/json; charset=utf-8" \
     -d '{
       "q": ["The old lighthouse stood on the edge of the cliff."],
       "target": "es",
       "model": "projects/PROJECT_ID/locations/REGION_NAME/models/general/translation-llm"
     }' \
     "https://translation.googleapis.com/language/translate/v2?key=YOUR_API_KEY"
```

### Text translation Python example

```python
from google.cloud import translate_v3

def translate():

  response = translate_v3.TranslationServiceClient().translate_text(
      contents=["Life is short.",
                  "Art is long."],
      target_language_code='fr',
      source_language_code='en',
      parent=f"projects/PROJECT_ID/locations/REGION_NAME",
      model=f"projects/PROJECT_ID/locations/REGION_NAME/models/general/translation-llm"
  )

  print(response)

  return response

translate()
```

## Notes

- Source inconsistency: the request in the source sets `"targetLanguageCode": "it"`, but its sample response shows Spanish text; treat the sample output as illustrative.
- The Basic example sends an API key in the URL query as the source writes it; restrict the key and keep it out of source control.
- Corrected from the official docs: the source curl command posts to `"https://translation.googleapis.com/v3/projects/PROJECT_ID:translateText"` while the body names `projects/PROJECT_ID/locations/REGION_NAME/models/general/translation-llm`. In the Discovery document `translate.v3.json`, the `parent` of `projects.translateText` says "For global calls, use `projects/{project-number-or-id}/locations/global` or `projects/{project-number-or-id}`.", and the migration page says all resources in a single Advanced request must have the same location, so the URL uses `projects/PROJECT_ID/locations/REGION_NAME`, as the Python sample's `parent` does.
- Corrected from the official docs: the source request JSON had `"sourceLanguageCode": "en"` directly followed by the next line `"targetLanguageCode": "it",` with no comma between them. The source shows the request as an indented (unfenced) block.
- `contents` takes an array of strings; the source sample text says "It can include up to 1024 strings."
- Omitted: the source's Python sample output (a protobuf text dump, not JSON, with HTML-escaped `L&#39;art est long.`).
- Adaptive Translation and customization of TLLM are covered on separate pages (https://docs.cloud.google.com/translate/docs/advanced/adaptive-translation); they are not part of this page.
- Source: https://docs.cloud.google.com/translate/docs/translation-llm (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [translate-text.md](./translate-text.md)
- [overview.md](./overview.md)
- [api-overview.md](./api-overview.md)

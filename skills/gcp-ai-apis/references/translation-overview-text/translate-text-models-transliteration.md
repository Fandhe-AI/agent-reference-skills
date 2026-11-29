---
source: https://docs.cloud.google.com/translate/docs/translate-text
---

# Translating text with a specific model and transliteration

Model selection for text translation with Cloud Translation: the standard Translation LLM through the Basic (v2) API, a specific (for example custom) model through the Advanced (v3) `translateText` method, and transliteration of romanized text (Preview).

## Signature / Usage

### Translation LLM with Cloud Translation - Basic API

To use the standard `Translation LLM` model in the Basic API, pass its full resource name in the `model` parameter.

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

### Translate text using a specific model (REST)

Specify the model with the `model` field. The example uses a custom model with model ID `1395675701985363739`.

Adapted (not in the official docs): the `contents` string literal is joined onto one line, because the source splits it across two lines, which is not valid JSON.

```json
{
  "model": "projects/PROJECT_ID/locations/LOCATION/models/1395675701985363739",
  "sourceLanguageCode": "en",
  "targetLanguageCode": "ru",
  "contents": ["Dr. Watson, please discard your trash. You've shared unsolicited email with me. Let's talk about spam and importance ranking in a confidential mode."]
}
```

```text
POST https://translation.googleapis.com/v3/projects/PROJECT_ID/locations/LOCATION:translateText
```

### Transliteration (Preview)

Set `transliteration_config` on the `translateText` method; send only romanized text.

Adapted (not in the official docs): `contents` is an array (`["SOURCE_TEXT"]`) instead of the bare string `"SOURCE_TEXT"`, because `contents` is a repeated string field in the v3 Discovery document.

```json
{
  "source_language_code": "SOURCE_LANGUAGE",
  "target_language_code": "TARGET_LANGUAGE",
  "contents": ["SOURCE_TEXT"],
  "mime_type": "text/plain",
  "transliteration_config": { "enable_transliteration": true}
}
```

```text
POST https://translation.googleapis.com/v3/projects/PROJECT_NUMBER_OR_ID/locations/LOCATION:translateText
```

## Notes

- Model IDs from the source: `general/translation-llm` for the Translation LLM; `models/translation-llm-custom/{model-id}` for a custom Translation LLM (Public Preview); a custom model by its ID (the example uses `1395675701985363739`). A custom model must exist in the project you're using; `LOCATION` is the region where the custom model is located, such as `us-central1`. The model ID of a custom model comes from the list of models in the Google Cloud console or from the API response when you train the model.
- The Basic API accepts only standard NMT and standard LLM models; pass the full resource name of the standard `Translation LLM` model in `model`. The Basic example sends an API key in the URL query (`?key=YOUR_API_KEY`) as the source writes it; restrict the key and keep it out of source control.
- Transliteration is Preview, subject to the "Pre-GA Offerings Terms" ("as is", might have limited support). Considerations: a limited number of languages (see the **Transliteration** column on https://docs.cloud.google.com/translate/docs/languages); the MIME type must be `text/plain` (HTML is not supported); only the default standard model is supported (custom models aren't); lower default content quota (https://docs.cloud.google.com/translate/quotas). Include only romanized text: if you mix romanized and non-romanized text, consistent and proper translations are not ensured. `SOURCE_LANGUAGE` is optional.
- Corrected from the official docs: the custom-model request body splits one string across two lines (`"contents": ["Dr. Watson, please discard your trash. You've shared unsolicited email with me.` followed by `Let's talk about spam and importance ranking in a confidential mode."]`), which is not valid JSON.
- Corrected from the official docs: the transliteration request body has `"contents": "SOURCE_TEXT",` (a string); `contents` is a repeated (`"type": "array"`) field of `TranslateTextRequest` in the `translate` `v3` Discovery document.
- The source also shows `curl` / PowerShell calls and responses for these requests, and Go, Java, Node.js and Python samples for custom-model translation.
- Source: https://docs.cloud.google.com/translate/docs/translate-text (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [translate-text.md](./translate-text.md)
- [translation-llm.md](./translation-llm.md)
- [endpoints.md](./endpoints.md)

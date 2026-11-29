---
source: https://docs.cloud.google.com/translate/docs/advanced/adaptive-translation
---

# Adaptive Translation (reference sentence pairs)

Adaptive translation tailors a Cloud Translation - Advanced (v3) response to example translations you provide. Examples come either from a dataset (Cloud Translation automatically selects the five reference sentences most similar to the source sentence) or from `referenceSentencePairs` in the request (all of them are used, up to five pairs). This page covers the requirements and requests with reference sentence pairs; the dataset flow is in [adaptive-translation-datasets.md](./adaptive-translation-datasets.md). The input can be plain text or HTML; HTML tags are not translated and are kept in the output.

## Signature / Usage

### Translate with reference sentence pairs

Put pairs in `referenceSentencePairs`, inside `referenceSentenceConfig`. See the [adaptiveMtTranslate](https://docs.cloud.google.com/translate/docs/reference/rest/v3/projects.locations/adaptiveMtTranslate) method.

```text
POST https://translation.googleapis.com/v3/projects/PROJECT_ID/locations/LOCATION:adaptiveMtTranslate
```

Adapted (not in the official docs): the placeholder values are quoted, the missing comma after the `referenceSentenceConfig` object is added (the source body is not valid JSON), and the second pair's `targetSentence` is `REFERENCE_TARGET_1_2` instead of `REFERENCE_SOURCE_1_2`, as in the source's Python sample.

```json
{
  "referenceSentenceConfig": {
    "referenceSentencePairLists": [
      {
        "referenceSentencePairs": [{
          "sourceSentence": "REFERENCE_SOURCE_1_1",
          "targetSentence": "REFERENCE_TARGET_1_1"
        },
        {
          "sourceSentence": "REFERENCE_SOURCE_1_2",
          "targetSentence": "REFERENCE_TARGET_1_2"
        }]
      }
    ],
    "sourceLanguageCode": "SOURCE_LANGUAGE",
    "targetLanguageCode": "TARGET_LANGUAGE"
  },
  "content": ["SOURCE_TEXT"],
  "mimeType": "MIME_TYPE"
}
```

Save the body as `request.json`, then:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER_OR_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://translation.googleapis.com/v3/projects/PROJECT_ID/locations/LOCATION:adaptiveMtTranslate"
```

```json
{
  "translations": [
    {
      "translatedText": "TRANSLATED_TEXT"
    }
  ],
  "languageCode": "TARGET_LANGUAGE"
}
```

Adapted (not in the official docs): the source Python sample is not valid Python (`reference_sentence_config=[` holds `"key": value` pairs, and commas are missing). `reference_sentence_config` is written as a dict whose `reference_sentence_pair_lists` is a list of dicts, each with a `reference_sentence_pairs` list, which is the array shape of `ReferenceSentenceConfig.referenceSentencePairLists` and `ReferenceSentencePairList.referenceSentencePairs` in the `translate` v3 Discovery document; the missing commas are added.

```python
def adaptive_mt_translate():
  # Create a client
  client = translate.TranslationServiceClient()
  # Initialize the request
  request = translate.AdaptiveMtTranslateRequest(
    parent="projects/PROJECT_ID/locations/LOCATION",
    reference_sentence_config={
      "reference_sentence_pair_lists": [
        {
          "reference_sentence_pairs": [
            {
              "source_sentence": 'REFERENCE_SOURCE_1_1',
              "target_sentence": 'REFERENCE_TARGET_1_1'
            },
            {
              "source_sentence": 'REFERENCE_SOURCE_1_2',
              "target_sentence": 'REFERENCE_TARGET_1_2'
            }
          ]
        }
      ],
      "source_language_code": 'SOURCE_LANGUAGE',
      "target_language_code": 'TARGET_LANGUAGE'
    },
    content=["SOURCE_TEXT"]
  )
  # Make the request
  response = client.adaptive_mt_translate(request)
  # Handle the response
  print(response)
```

## Notes

- Data requirements (datasets and the console): example translations in a TSV or TMX file, as sentence pairs in your intended source and target languages. At least 5 sentence pairs and no more than 10,000 pairs if you use the console, no more than 30,000 pairs if you use the API. A segment pair can be at most 512 characters (total).
- Limitations: you can translate to only one target language at a time. Adaptive translation has limits on the number of input and output characters (Quotas page, Adaptive translation section). The API has a limit of one QPS per project.
- Check that your source and target languages are supported by adaptive translation (Supported languages page, adaptive translation section).
- `MIME_TYPE` (optional): the format of the source text, such as `text/html` or `text/plain`; by default `text/plain`. Cloud Translation API does not support input text that uses other markup languages such as XML; the result is undefined.
- Console: you select a local or Cloud Storage file with example translations; Cloud Translation doesn't store your imported data (use the API for persistent datasets). The sliders set Temperature (degree of randomness in token selection) and Number of examples (examples from your source data used to prompt the LLM); Compare with NMT model also returns the default Google NMT translation. No text beyond the output character limit is returned.
- Source inconsistency: the source lists `text/html` as a `mimeType` value, while the `translate` v3 Discovery description of `AdaptiveMtTranslateRequest.mimeType` says "Currently only text/plain is supported." The reference-pairs request in the source omits `dataset`, which Discovery marks as "Required." Both are kept as the source writes them.
- Corrected from the official docs: the source REST body had `"targetSentence": REFERENCE_SOURCE_1_2`, unquoted placeholders such as `"sourceSentence": REFERENCE_SOURCE_1_1,` and no comma after the `referenceSentenceConfig` object; its Python sample had `reference_sentence_config=[` followed by `"reference_sentence_pair_lists": [` and `"source_sentence": 'REFERENCE_SOURCE_1_1'` without a trailing comma.
- The source's Python samples use `translate` without showing its import.
- The `x-goog-user-project` header and the `PROJECT_ID` / `PROJECT_NUMBER_OR_ID` placeholders are kept as the source writes them.
- The source also shows Java and Node.js samples (the Node.js sample is not valid JavaScript as written: properties without separating commas and `} const [response] = ...`), PowerShell commands and console steps.
- Source: https://docs.cloud.google.com/translate/docs/advanced/adaptive-translation (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [adaptive-translation-datasets.md](./adaptive-translation-datasets.md)
- [custom-translations.md](./custom-translations.md)
- [translate-documents.md](./translate-documents.md)

---
source: https://docs.cloud.google.com/translate/docs/advanced/translate-documents
---

# Translate Documents (Document Translation, batch)

Batch Document Translation (Cloud Translation - Advanced, `v3`) translates multiple files into multiple languages in a single request and returns a long-running operation. You can specify a particular translation model for each language. Supported formats and online requests are in [translate-documents.md](./translate-documents.md).

## Signature / Usage

### Translate multiple documents

Each input configuration is a pointer to a file in a Cloud Storage bucket.

```text
POST https://translation.googleapis.com/v3/projects/PROJECT_NUMBER_OR_ID/locations/LOCATION:batchTranslateDocument
```

The source body sets `source_language_code`, `target_language_codes` (an array), `input_configs` (one `gcsSource.inputUri` entry per input file) and `output_config.gcsDestination.outputUriPrefix`; the same body with the optional `models` and `glossaries` maps is shown in the last section below.

Save the body as `request.json`, then:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER_OR_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://translation.googleapis.com/v3/projects/PROJECT_NUMBER_OR_ID/locations/LOCATION:batchTranslateDocument"
```

The response contains the ID of a long-running operation (`BatchTranslateDocumentMetadata`, `state` `RUNNING`).

```python
from google.cloud import translate_v3beta1 as translate


def batch_translate_document(
    input_uri: str,
    output_uri: str,
    project_id: str,
    timeout: int = 180,
) -> translate.BatchTranslateDocumentResponse:
    """Batch translate documents.

    Args:
        input_uri: Google Cloud Storage location of the input document.
        output_uri: Google Cloud Storage location of the output document.
        project_id: The GCP project ID.
        timeout: The timeout for this request.

    Returns:
        Translated document response
    """
    client = translate.TranslationServiceClient()

    # The ``global`` location is not supported for batch translation
    location = "us-central1"

    # Google Cloud Storage location for the source input. This can be a single file
    # (for example, ``gs://translation-test/input.docx``) or a wildcard
    # (for example, ``gs://translation-test/*``).
    # Supported file types: https://cloud.google.com/translate/docs/supported-formats
    gcs_source = {"input_uri": input_uri}

    batch_document_input_configs = {
        "gcs_source": gcs_source,
    }
    gcs_destination = {"output_uri_prefix": output_uri}
    batch_document_output_config = {"gcs_destination": gcs_destination}
    parent = f"projects/{project_id}/locations/{location}"

    # Supported language codes: https://cloud.google.com/translate/docs/language
    operation = client.batch_translate_document(
        request={
            "parent": parent,
            "source_language_code": "en-US",
            "target_language_codes": ["fr-FR"],
            "input_configs": [batch_document_input_configs],
            "output_config": batch_document_output_config,
        }
    )

    print("Waiting for operation to complete...")
    response = operation.result(timeout)

    print(f"Total Pages: {response.total_pages}")

    return response
```

### Translate and convert a native PDF to DOCX

Add `format_conversions` to the batch body (same URL as above). Only native PDF files are translated and converted to DOCX; other inputs keep their type (for example PPTX stays PPTX). Scanned PDF files cannot be included in a conversion request: the request is rejected and no translations are done. The fragment below is the part the source adds to the batch body.

```text
  "format_conversions": {
    "application/pdf": "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
  }
```

### AutoML model or glossary per target language

If you specify a model or a glossary, you must specify the source language. You can specify up to 10 target languages with their own model and glossary. The `LOCATION` must match the region where your model, glossary, or both are located. Send the body to the same `:batchTranslateDocument` URL as above.

Adapted (not in the official docs): the request goes to `:batchTranslateDocument` (the source shows `:translateDocument`), `target_language_codes` is a JSON array instead of the string `"[TARGET_LANGUAGE, ...]"`, and the two `...` elisions are removed (add one `models` / `glossaries` entry per target language).

```json
{
  "source_language_code": "SOURCE_LANGUAGE",
  "target_language_codes": ["TARGET_LANGUAGE"],
  "input_configs": [
    {
      "gcsSource": {
        "inputUri": "gs://INPUT_FILE_PATH"
      }
    }
  ],
  "output_config": {
    "gcsDestination": {
      "outputUriPrefix": "gs://OUTPUT_FILE_PREFIX"
    }
  },
  "models": {
    "TARGET_LANGUAGE": "projects/MODEL_PROJECT_ID/locations/MODEL_LOCATION/models/MODEL_ID"
  },
  "glossaries": {
    "TARGET_LANGUAGE": {
      "glossary": "projects/GLOSSARY_PROJECT_ID/locations/MODEL_LOCATION/glossaries/GLOSSARY_ID"
    }
  }
}
```

## Notes

- Batch limits: up to 100 files per request, with a total content size of up to 1 GB or 100 million Unicode codepoints, whichever limit is hit first.
- If you specify a model for some target languages and not others, the Google-managed model is used for the unspecified languages; if you specify a glossary for some target languages, no glossary is used for the unspecified languages.
- PDF to DOCX conversion is available for batch translations on native PDF files only. If you regularly translate a mix of scanned and native PDFs, the source recommends separate Cloud Storage buckets so the scanned-PDF bucket can be excluded from conversion requests.
- Required permissions: for requests that require Cloud Storage access, such as batch Document Translation, you might require Cloud Storage permissions to read input files or send output files to a bucket; to read input files you need at least read object permissions (`roles/storage.objectViewer`) on the bucket. Cloud Storage itself is covered by the `gcp-storage` skill.
- Batch Python sample: the `global` location is not supported for batch translation (the sample uses `us-central1`); the sample uses the `translate_v3beta1` client as the source writes it.
- Corrected from the official docs: the batch model / glossary example showed `POST https://translation.googleapis.com/v3/projects/PROJECT_NUMBER_OR_ID/locations/LOCATION:translateDocument` and `"target_language_codes": "[TARGET_LANGUAGE, ...]",`. The `translate` v3 Discovery document defines `models`, `glossaries` and the array `targetLanguageCodes` only on `BatchTranslateDocumentRequest`, the body of `translate.projects.locations.batchTranslateDocument` (`v3/projects/{projectsId}/locations/{locationsId}:batchTranslateDocument`), and the source's own response for this request is a `BatchTranslateDocumentMetadata` operation.
- The glossary path in that body uses `MODEL_LOCATION` although the source also defines `GLOSSARY_LOCATION`; it is kept as the source writes it.
- The source also shows the batch request bodies with `...` elisions, the long-running operation response, a Node.js batch sample and PowerShell commands.
- Source: https://docs.cloud.google.com/translate/docs/advanced/translate-documents (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [translate-documents.md](./translate-documents.md)
- [custom-translations.md](./custom-translations.md)
- [automl-upgrade.md](./automl-upgrade.md)

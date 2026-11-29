---
source: https://docs.cloud.google.com/translate/docs/advanced/translate-documents
---

# Translate Documents (Document Translation, online)

Cloud Translation - Advanced provides a Document Translation API for directly translating formatted documents such as PDF and DOCX while preserving the original formatting and layout. It supports online (synchronous, one file) and batch requests, and can use glossaries and AutoML Translation models. This page covers the supported formats and online requests; batch requests are in [translate-documents-batch.md](./translate-documents-batch.md). For plain text and HTML, see Translating text (v3).

## Signature / Usage

### Online: translate a document from Cloud Storage

If `source_language_code` is omitted, the language is detected and returned in `detectedLanguageCode`. If you don't specify the MIME type, it is determined from the input file's extension. The response also returns a byte stream.

```text
POST https://translation.googleapis.com/v3/projects/PROJECT_NUMBER_OR_ID/locations/LOCATION:translateDocument
```

The body is shown in a `text` fence because `IS_NATIVE` is an unquoted boolean placeholder (`true` or `false`).

```text
{
  "source_language_code": "SOURCE_LANGUAGE",
  "target_language_code": "TARGET_LANGUAGE",
  "document_input_config": {
    "gcsSource": {
      "inputUri": "gs://INPUT_FILE_PATH"
    }
  },
  "document_output_config": {
    "gcsDestination": {
      "outputUriPrefix": "gs://OUTPUT_FILE_PREFIX"
    }
  },
  "isTranslateNativePdfOnly": IS_NATIVE
}
```

Save the body as `request.json`, then:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER_OR_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://translation.googleapis.com/v3/projects/PROJECT_NUMBER_OR_ID/locations/LOCATION:translateDocument"
```

The response contains `documentTranslation.byteStreamOutputs`, `documentTranslation.mimeType` and the `model` used (`projects/PROJECT_NUMBER/locations/LOCATION/models/general/nmt` for the Google-managed model).

### Online: translate a document inline

The MIME type is required for inline documents (`document_input_config.content` is the byte stream). The source's REST body is the same as above with `document_input_config` set to `"mimeType": "MIME_TYPE"` and `"content": "INPUT_BYTE_STREAM"`. The Python sample sends a local PDF inline:

```python
from google.cloud import translate_v3beta1 as translate


def translate_document(
    project_id: str,
    file_path: str,
) -> translate.TranslationServiceClient:
    """Translates a document.

    Args:
        project_id: The GCP project ID.
        file_path: The path to the file to be translated.

    Returns:
        The translated document.
    """

    client = translate.TranslationServiceClient()
    location = "us-central1"
    parent = f"projects/{project_id}/locations/{location}"

    # Supported file types: https://cloud.google.com/translate/docs/supported-formats
    with open(file_path, "rb") as document:
        document_content = document.read()

    document_input_config = {
        "content": document_content,
        "mime_type": "application/pdf",
    }

    response = client.translate_document(
        request={
            "parent": parent,
            "target_language_code": "fr-FR",
            "document_input_config": document_input_config,
        }
    )

    # To output the translated document, uncomment the code below.
    # f = open('/tmp/output', 'wb')
    # f.write(response.document_translation.byte_stream_outputs[0])
    # f.close()

    # If not provided in the TranslationRequest, the translated file will only be returned through a byte-stream
    # and its output mime type will be the same as the input file's mime type
    print(
        f"Response: Detected Language Code - {response.document_translation.detected_language_code}"
    )

    return response
```

### Online: AutoML model or glossary

Add `model` and `glossary_config` to the online request body (same `:translateDocument` URL). If you specify a model or a glossary, you must specify the source language. The `LOCATION` must match the region where your model, glossary, or both are located. If the model or glossary is in a different project, you need the corresponding IAM permission.

The model is `"model": "projects/MODEL_PROJECT_ID/locations/MODEL_LOCATION/models/MODEL_ID"` and the glossary is `"glossary_config": {"glossary": "projects/GLOSSARY_PROJECT_ID/locations/MODEL_LOCATION/glossaries/GLOSSARY_ID"}`; the full request body is shown on [automl-upgrade.md](./automl-upgrade.md).

## Options / Props

### Supported file formats

| Input | Document MIME type | Output |
|---|---|---|
| DOC (text boxes are not translated) | `application/msword` | DOC, DOCX |
| DOCX (text boxes are not translated) | `application/vnd.openxmlformats-officedocument.wordprocessingml.document` | DOCX |
| PDF | `application/pdf` | PDF, DOCX |
| PPT | `application/vnd.ms-powerpoint` | PPT, PPTX |
| PPTX | `application/vnd.openxmlformats-officedocument.presentationml.presentation` | PPTX |
| XLS | `application/vnd.ms-excel` | XLS, XLSX |
| XLSX | `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` | XLSX |

## Notes

- Online limits: for PDFs, the file size can be up to 20 MB and up to 300 pages for native PDFs (requires `isTranslateNativePdfOnly` to be `true`); with `enableShadowRemovalNativePdf` enabled the limit is 20 pages; for scanned PDFs the limit is 20 pages. Other document types can be up to 20 MB with no page limit.
- The Cloud Storage request body is in a `text` fence because the source writes `"isTranslateNativePdfOnly": IS_NATIVE` with an unquoted boolean placeholder, which is not valid JSON until replaced with `true` or `false`.
- `isTranslateNativePdfOnly` (optional): if true, the page limit is increased to 300 pages for native PDF documents only; if false or unspecified, the scanned PDF page limit is used (20 pages).
- `enableShadowRemovalNativePdf`: can remove translated text overlaid on the source text (shadow text) in native PDFs; it increases latency and, for online translations, reduces the page limit to 20. You only know whether a document needs it after it has been translated. If it doesn't work, convert the PDF to an image and translate it as a scanned PDF.
- `enableRotationCorrection`: for scanned PDFs the source text must be oriented horizontally; this option orients the text before translation.
- PDF: native and scanned PDFs are supported, including right-to-left languages. Hyperlinks, font size and font color are preserved for native PDFs only (sync and batch). Scanned content inside a mixed PDF is not translated. Complex layouts (data tables, multi-column layouts, graphs with labels or legends) can lose formatting.
- DOCX / PPTX preserve layout better than PDF; translate in those formats, then convert to PDF.
- The online model / glossary body uses `MODEL_LOCATION` in the glossary path although the source also defines `GLOSSARY_LOCATION`; it is kept as the source writes it. The source's response for that request also returns `glossary_document_translation`.
- The Python sample uses the `translate_v3beta1` client as the source writes it.
- Document Translation is priced per page; see the Cloud Translation pricing page.
- The source also shows the inline REST body (with the `IS_NATIVE` placeholder), the full model and glossary REST body and its response, Node.js samples and PowerShell commands.
- Source: https://docs.cloud.google.com/translate/docs/advanced/translate-documents (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [translate-documents-batch.md](./translate-documents-batch.md)
- [adaptive-translation.md](./adaptive-translation.md)
- [custom-translations.md](./custom-translations.md)
- [automl-upgrade.md](./automl-upgrade.md)

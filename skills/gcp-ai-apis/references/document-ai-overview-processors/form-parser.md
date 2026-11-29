---
source: https://docs.cloud.google.com/document-ai/docs/form-parser
---

# Form Parser

Form Parser extracts key-value pairs (KVPs), tables, selection marks (like checkboxes), generic fields, and text to augment and automate document processing. Form Parser is pre-trained and cannot be up-trained.

## Signature / Usage

### When to consider Form Parser

- Dealing with structured forms: it excels at extracting KVPs from well-defined forms that look like conventional forms with labeled blanks to fill in, such as `name: __`. Its pre-trained model offers high accuracy for common fields like names, dates, and addresses.
- Flexible table extraction is needed: it extracts from simple (no cells that span rows or columns) tables that look like tables. No training is needed (nor possible). For trained table extraction, the custom extractor can be used with a parent field containing column (cell) child fields.
- Need efficiency: avoid building and maintaining extraction parsers, especially for high-volume and varied forms of extraction tasks.

### Data-extraction features

- KVP: a label or key and its corresponding data (a value). Use KVPs directly (if the keys are consistent) or build custom logic to resolve varied keys into consistent structured information.
- Generic entities: 11 fields out of the box: `email`, `phone`, `url`, `date_time`, `address`, `person`, `organization`, `quantity`, `price`, `id`, `page_number`.
- Text and layout: the latest OCR engine; includes embedded text from digital PDFs (v2.1 only) or text from images.
- Tables: detect and extract tables from images and PDFs.
- Checkboxes: a selection mark detector that extracts checkboxes from images and PDF output as KVP, using the text nearest the checkbox, with a `valueType` indicating whether it is filled or unfilled.

### Process a document

Create a Form Parser processor in the console Processor Gallery (see https://docs.cloud.google.com/document-ai/docs/create-processor), then send documents to it. Snippet taken from https://docs.cloud.google.com/document-ai/docs/enterprise-document-ocr (online processing request; request body saved in `request.json`):

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/processorVersions/PROCESSOR_VERSION:process"
```

## Notes

- Source: https://docs.cloud.google.com/document-ai/docs/form-parser (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Languages and regions: Form Parser 2.0 supports over 200 languages; feature support is provided in eight regions (see the regions page).
- Limitations: prior JPEG compressions for TIFF are unsupported (type of JPEG encapsulation defined by the TIFF version 6.0 specification); the checkbox model doesn't support parsing radio buttons, and some detected checkboxes might not have corresponding keys; the model doesn't reliably parse a KVP with an unfilled value, such as a blank form; KVP parsing on documents in certain languages may have lower quality than Latin languages.
- The source quickstart uses the console: create a processor named for example `quickstart-form-processor` in the region closest to you, then upload the sample `intake-form.pdf` (a sample handwritten medical intake form in a publicly accessible Cloud Storage bucket) with **Upload Test Document**.
- The twin has no code block; the `curl` snippet comes from the Enterprise Document OCR page. Placeholders are replaced by you.
- Processor type `FORM_PARSER_PROCESSOR`, versions `pretrained-form-parser-v1.0-2020-09-23`, `pretrained-form-parser-v2.0-2022-11-10` (recommended) and `pretrained-form-parser-v2.1-2023-06-26` (Release Candidate, Public Preview), and the online / batch page limits are in the processors list page. Source: https://docs.cloud.google.com/document-ai/docs/processors-list (retrieved 2026-11-28).
- Clean up: the source says to delete your processor and project if you don't need them, to avoid unnecessary Google Cloud charges. Try the quickstart in a disposable project first.

## Related

- [processors-list.md](./processors-list.md)
- [enterprise-document-ocr.md](./enterprise-document-ocr.md)
- [output.md](./output.md)

---
source: https://docs.cloud.google.com/document-ai/docs/overview
---

# Document AI Overview

Document AI is a document processing and understanding platform that takes unstructured data from documents and transforms it into structured data (specific fields, suitable for a database). Work is done by processors: each Google Cloud project creates its own processor instances, sends documents to the processor's prediction endpoint, and receives `Document` objects with the extracted, structured information.

## Signature / Usage

### Choose, create, train and call a processor

1. Choose a processor that is suitable for your use case (see the full processor and detail list).
2. Create a processor using the Google Cloud console or the Document AI API. Document AI creates a prediction endpoint where you can send your documents.
3. Train a processor with train and test data from scratch, or uptrain a new (pretrained) processor version on top of an existing one.
4. Send your documents for processing. Document AI returns one or more `Document` objects.

Snippet taken from https://docs.cloud.google.com/document-ai/docs/enterprise-document-ocr (online processing request, request body saved in `request.json`):

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/processorVersions/PROCESSOR_VERSION:process"
```

## Options / Props

### Which processor should I use?

| Category | Use case | Processor type |
|----------|----------|----------------|
| Digitize | Extract text and layout information from documents. | Enterprise Document OCR |
| Digitize | Analyze the scanned image quality (readability) of a document. | Enterprise Document OCR with image-quality analysis enabled |
| Digitize | Extract entities from a custom document that does not meet the custom processor criteria (see the Document AI quotas page). | |
| Extract | Extract tables or kvp from a structured form in a document. | Form Parser |
| Extract | Extract elements like text, tables, and lists in a document and return context aware chunks. | Gemini layout parser |
| Extract | Extract entities from a custom document that meets the custom processor criteria. | Create a custom extractor |
| Extract | Extract entities from a specialized document type. | A pretrained processor (Up-train to improve quality.) |
| Classify | Classify documents. | Create a Custom Classifier |
| Classify | Split documents. | Create a Custom Splitter |

## Notes

- Source: https://docs.cloud.google.com/document-ai/docs/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- With Document AI you can: digitize documents using OCR to get text, layout, and add-ons such as image quality detection (for readability) and deskewing (fully automatic); extract text and layout information from document files and normalize entities; identify key-value pairs (kvp) in structured forms and regular tables (for example `Name: Jill Smith` is a kvp); classify document types to drive downstream processes such as extraction and storage; split and classify documents by type (for example a PDF file with multiple real documents); prepare datasets for fine-tuning and model evaluations using auto-labeling, schema management, and dataset management (document and prediction review); integrate with Cloud Storage, BigQuery, and Agent Search to store, search, organize, govern, and analyze documents and metadata.
- Processor categories: Digitize (OCR); Extract (Custom extractor, Form Parser, layout parser, and pretrained parsers); Classify (Custom classifier and custom splitter).
- All processors can extract text and layout information.
- In the "Which processor should I use?" table, the source leaves the processor type empty for the Digitize row on custom documents that do not meet the custom processor criteria.
- The source says Document AI is built on top of products within Vertex AI with generative AI. Gemini models and the Gen AI SDK are covered by the `gcp-agent-platform` skill.
- The twin has no code block of its own; the `curl` snippet comes from the Enterprise Document OCR page (placeholders `LOCATION`, `PROJECT_ID`, `PROCESSOR_ID`, `PROCESSOR_VERSION` are replaced by you).
- Source diagrams (docai-overview-1 and docai-overview-2) are images and are not reproduced.
- Agent Search integration is covered by the `gcp-agent-search` skill, BigQuery by `gcp-bigquery`, Cloud Storage by `gcp-storage`.

## Related

- [processors-list.md](./processors-list.md)
- [pretrained-overview.md](./pretrained-overview.md)
- [enterprise-document-ocr.md](./enterprise-document-ocr.md)
- [form-parser.md](./form-parser.md)
- [output.md](./output.md)
- [deprecation.md](./deprecation.md)

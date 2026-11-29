---
source: https://docs.cloud.google.com/document-ai/docs/layout-parse-chunk
---

# Gemini layout parser (layout-aware parsing and chunking)

The Document AI layout parser converts unstructured content from complex files into structured, machine-readable information. It combines Google's OCR models with Gemini generative AI, understands the document structure (tables, figures, lists, headers and which paragraphs belong to which heading) and produces context-aware chunks for Search and Retrieval Augmented Generation (RAG). Standard OCR flattens documents and loses that structure.

## Signature / Usage

Primary use cases: document OCR (text and layout elements such as heading, header, footer, table structure and figures from PDF), high-fidelity Search and RAG (context-aware chunks), and structured data ingestion (parsed tables or image descriptions indexed into databases, for example BigQuery).

Pipeline stages:

- Parse and Structure: elements are organized into a tree in the `DocumentLayout` proto field, preserving the hierarchy.
- Annotate and Verbalize (Preview): Gemini verbalizes figures, charts and tables into textual descriptions.
- Chunk and Augment: semantically coherent chunks are augmented with context such as ancestral headings.

Snippet taken from https://docs.cloud.google.com/document-ai/docs/layout-parse-quickstart (the quickstart configures `ProcessOptions.layoutConfig` when making a batch processing request):

Adapted (not in the official docs): `enableTableAnnotation` / `enableImageAnnotation` are written as the JSON boolean `true`.

```text
       "processOptions": {
         "layoutConfig": {
           "enableTableAnnotation": true,
           "enableImageAnnotation": true,
           "chunkingConfig": {
             "chunkSize": "CHUNK_SIZE",
             "includeAncestorHeadings": "INCLUDE_ANCESTOR_HEADINGS_BOOLEAN"
           }
         }
       }
```

## Options / Props

### Processor versions

| Model version | Description | Release channel | Release date |
|---|---|---|---|
| `pretrained-layout-parser-v1.0-2024-06-03` | General availability version for document layout analysis. Default pre-trained processor version. | Stable | June 3, 2024 |
| `pretrained-layout-parser-v1.5-2025-08-25` | Preview version powered by Gemini 2.5 Flash LLM for better layout analysis on PDF files. For non-PDF files it behaves like the stable `pretrained-layout-parser-v1.0-2024-06-03`. | Release Candidate | August 25, 2025 |
| `pretrained-layout-parser-v1.5-pro-2025-08-25` | Preview version powered by Gemini 2.5 Pro LLM for better layout analysis on PDF files. Higher latency than v1.5. For non-PDF files it behaves like the stable `pretrained-layout-parser-v1.0-2024-06-03`. | Release Candidate | August 25, 2025 |
| `pretrained-layout-parser-v1.6-pro-2025-12-01` | Preview version powered by Gemini 3.0 Pro LLM. Uses the Vertex AI Gemini global endpoint; not compliant with Data Residency (DMZ) standards (requests in US and EU endpoints might route anywhere globally). | Release Candidate | December 1, 2025 |
| `pretrained-layout-parser-v1.6-2026-01-13` | Preview version powered by Gemini 3.0 Flash LLM. Uses the Vertex AI Gemini global endpoint; not compliant with Data Residency (DMZ) standards. | Release Candidate | January 13, 2026 |
| `pretrained-layout-parser-v3.1-lite-2026-08-11` | Preview version powered by Gemini 3.1 Flash Lite LLM. | Release Candidate | August 11, 2026 |
| `pretrained-layout-parser-v3.5-2026-07-09` | General availability version powered by Gemini 3.5 Flash LLM. | Stable | November 18, 2026 |

### Layout detection per file type

| File type | MIME Type | Detected elements | Limitations |
|---|---|---|---|
| HTML | `text/html` | paragraph, table, list, title, heading, page header, page footer | Parsing relies heavily on HTML tags, so CSS-based formatting might not be captured. |
| PDF | `application/pdf` | figure, paragraph, table, title, heading, page header, page footer | Tables spanning multiple pages might be split in two tables. |
| DOCX | `application/vnd.openxmlformats-officedocument.wordprocessingml.document` | paragraph, tables across multiple pages, list, title, heading elements | Nested tables are not supported. |
| PPTX | `application/vnd.openxmlformats-officedocument.presentationml.presentation` | paragraph, table, list, title, heading elements | Headings should be marked as such in the PowerPoint file to be identified accurately. Nested tables and hidden slides are not supported. |
| XLSX | `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` | tables within Excel spreadsheets, supporting `INT`, `FLOAT`, and `STRING` values | Multiple table detection is not supported. Hidden sheets, rows, or columns might impact detection. Files with up to 5 million cells can be processed. |
| XLSM | `application/vnd.ms-excel.sheet.macroenabled.12` | spreadsheet with macro enabled, supporting `INT`, `FLOAT`, and `STRING` values | Multiple table detection is not supported. Hidden sheets, rows, or columns might impact detection. |

## Notes

- Corrected from the official docs: the quickstart fragment writes `"enableTableAnnotation": "true"` and `"enableImageAnnotation": "true"` as strings; the Discovery document `documentai.v1beta3.json` types both `ProcessOptions.LayoutConfig` fields as booleans, so they are written `true`. Replace `INCLUDE_ANCESTOR_HEADINGS_BOOLEAN` together with its quotes by `true` or `false`.
- "Gemini layout parser" in these docs means the Gemini-based pretrained versions such as `pretrained-layout-parser-v1.5-2025-08-25` and `pretrained-layout-parser-v1.5-pro-2025-08-25`.
- Key capabilities: advanced table parsing (merged cells, intricate headers), reduced hallucinations (grounded in OCR of the actual document content), layout-aware chunking (chunks include ancestral headings and table headers), and layout annotation (images and tables annotated as descriptive text blocks).
- Support for PDF, HTML, DOCX, PPTX, XLSX and XLSM is GA and subject to charges; the other file types are offered without charge because they are in preview (see Document AI feature pricing). Prices are not copied here.
- To change the processor version, see "Manage processor versions". For a quota increase request (QIR) for the default processor quota, see "Manage your quota".
- Source inconsistency: this page lists XLSM (`application/vnd.ms-excel.sheet.macroenabled.12`) as a layout parser file type, but the Document AI file types page (https://docs.cloud.google.com/document-ai/docs/file-types, retrieved 2026-11-28) has no XLSM row.
- Source: https://docs.cloud.google.com/document-ai/docs/layout-parse-chunk (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Limitations: online processing has an input file size maximum of 20 MB for all file types and a maximum of 15 pages per PDF file; batch processing has a maximum single file size of 1 GB for PDF files and a maximum of 500 pages per PDF file.
- Next steps named by the source: the processors list, custom classifier, Enterprise Document OCR, and batch process documents samples.

## Related

- [layout-parse-quickstart.md](./layout-parse-quickstart.md)
- [file-types.md](./file-types.md)
- [regions.md](./regions.md)
- [send-request.md](./send-request.md)

---
source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/prepare-data
---

# Prepare Data for Ingesting

How to prepare unstructured and structured data for Gemini Enterprise (formerly Agentspace) data stores, by source (Cloud Storage, BigQuery, Google Drive, local JSON): supported formats, size limits, metadata file formats and BigQuery schemas.

## Signature / Usage

### Unstructured data: metadata file row formats (Cloud Storage)

The metadata file must be a JSON Lines or NDJSON file. Each row must follow one of these formats.

Using `jsonData`:

```text
{ "id": "<your-id>", "jsonData": "<JSON string>", "content": { "mimeType": "<application/pdf or text/html>", "uri": "gs://<your-gcs-bucket>/directory/filename.pdf" } }
```

Using `structData`:

```text
{ "id": "<your-id>", "structData": { <JSON object> }, "content": { "mimeType": "<application/pdf or text/html>", "uri": "gs://<your-gcs-bucket>/directory/filename.pdf" } }
```

### Unstructured data: example NDJSON metadata file

The first two lines use `jsonData` and the second two lines use `structData`.

Adapted (not in the official docs): the `content.uri` of `doc-2` and `doc-3` is `test_doc_2.pdf` and `test_doc_3.pdf`, matching the title and metadata URI on the same line (see Notes).

```text
{"id":"doc-0","jsonData":"{\"title\":\"test_doc_0\",\"uri\":\"https://test_doc_0.html\",\"description\":\"This document uses a blue color theme\",\"color_theme\":\"blue\"}","content":{"mimeType":"application/pdf","uri":"gs://test-bucket-12345678/test_doc_0.pdf"}}
{"id":"doc-1","jsonData":"{\"title\":\"test_doc_1\",\"uri\":\"https://test_doc_1.html\",\"description\":\"This document uses a green color theme\",\"color_theme\":\"green\"}","content":{"mimeType":"application/pdf","uri":"gs://test-bucket-12345678/test_doc_1.pdf"}}
{"id":"doc-2","structData":{"title":"test_doc_2","uri":"https://test_doc_2.html","description":"This document uses a red color theme","color_theme":"red"},"content":{"mimeType":"application/pdf","uri":"gs://test-bucket-12345678/test_doc_2.pdf"}}
{"id":"doc-3","structData":{"title":"test_doc_3","uri":"https://test_doc_3.html","description":"This is document uses a yellow color theme","color_theme":"yellow"},"content":{"mimeType":"application/pdf","uri":"gs://test-bucket-12345678/test_doc_3.pdf"}}
```

### Unstructured data: BigQuery metadata table schema

```json
[
  {
    "name": "id",
    "mode": "REQUIRED",
    "type": "STRING",
    "fields": []
  },
  {
    "name": "jsonData",
    "mode": "NULLABLE",
    "type": "STRING",
    "fields": []
  },
  {
    "name": "content",
    "type": "RECORD",
    "mode": "NULLABLE",
    "fields": [
      {
        "name": "mimeType",
        "type": "STRING",
        "mode": "NULLABLE"
      },
      {
        "name": "uri",
        "type": "STRING",
        "mode": "NULLABLE"
      }
    ]
  }
]
```

### Structured data with metadata: BigQuery schema

```json
[
  {
    "name": "id",
    "mode": "REQUIRED",
    "type": "STRING",
    "fields": []
  },
  {
    "name": "jsonData",
    "mode": "NULLABLE",
    "type": "STRING",
    "fields": []
  }
]
```

### Structured data: example NDJSON file (Cloud Storage)

Each line represents a document made up of a set of fields. To import this file with `dataSchema` `custom`, give each record a string ID field for `idField` (default `_id`), or set `AUTO_GENERATE_IDS` to `true` (IDs are then "generated based on the hash of the payload", so the numeric `id` is not the document ID). Not in the official docs: use `AUTO_GENERATE_IDS` `true` only for a one-time import; the payload hash "may not be consistent during multiple imports", so if you update records and import them again with `INCREMENTAL`, an updated record can get a new ID while the earlier copy stays, and records you will re-import need a persistent string ID field for `idField` (see the document ID paragraph before the import command on connect-cloud-storage.md); `ImportDocumentsRequest.idField` (`discoveryengine.v1`) says "The JSON field or the table column must be of string type".

```text
{"id": 10001, "title": "Hotel 1", "location": {"address": "1600 Amphitheatre Parkway, Mountain View, CA 94043"}, "available_date": "2024-02-10", "non_smoking": true, "rating": 3.7, "room_types": ["Deluxe", "Single", "Suite"]}
{"id": 10002, "title": "Hotel 2", "location": {"address": "Manhattan, New York, NY 10001"}, "available_date": "2023-07-10", "non_smoking": false, "rating": 5.0, "room_types": ["Deluxe", "Double", "Suite"]}
{"id": 10003, "title": "Hotel 3", "location": {"address": "Moffett Park, Sunnyvale, CA 94089"}, "available_date": "2023-06-24", "non_smoking": true, "rating": 2.5, "room_types": ["Double", "Penthouse", "Suite"]}
```

### Limits, formats and public sample data

- Unstructured data: search over documents in TXT, PDF, HTML, DOCX, PPTX, XLSX and XLSM formats; the source says "You can import up to 100,000 files at a time." (file size limits per type are in the table under Options / Props). Not in the official docs: for a v1 REST `documents:import` from Cloud Storage, `GcsSource.inputUris` (`discoveryengine.v1`) says "A request can contain at most 100 files (or 100,000 files if `data_schema` is `content`).", so the 100,000 applies to `dataSchema` `content` (each file is a document), while with `document` (metadata files that point to the documents) one request can match at most 100 metadata files. The table gives the source's general limits: "The following table lists the file size limits of each file type with different configurations" (`< 200 MB` for each type). Not in the official docs: a REST `documents:import` from Cloud Storage with `dataSchema` `content` has a lower per-file limit, given for `GcsSource.inputUris` (`discoveryengine.v1`): "Each file can be up to 2 GB (or 100 MB if `data_schema` is `content`)."; keep each file at 100 MB or less for that import. Sources: Cloud Storage, BigQuery, Google Drive.
- Structured data sources: BigQuery, Cloud Storage, local JSON data. Not in the official docs: the following limits of the source are for JSON imports from Cloud Storage (`dataSchema` `document` or `custom`), not for `csv`. The source: "Structured data in Cloud Storage must be in either JSON Lines or NDJSON format. Each file must be less than 2 GB, and each row of the file less than 1 MB. You can import up to 1,000 files in a single import request." CSV is a separate case: `GcsSource.dataSchema` (`discoveryengine.v1`) also has `csv`, "A CSV file with header conforming to the defined Schema of the data store. Each entry after the header is imported as a Document. This can only be used by the GENERIC Data Store vertical." (see `DATA_SCHEMA` on connect-cloud-storage.md). The official page text here gives no limits for CSV; the `GcsSource.inputUris` description, which does not depend on the schema except for `content`, says "A request can contain at most 100 files (or 100,000 files if `data_schema` is `content`). Each file can be up to 2 GB (or 100 MB if `data_schema` is `content`)." So for a v1 REST `documents:import` from Cloud Storage with any `dataSchema` other than `content` (JSON or CSV), one request can contain at most 100 files; the source's 1,000 files is kept above as written (see Notes).
- Public Cloud Storage folders with PDFs for testing: `gs://cloud-samples-data/gen-app-builder/search/alphabet-investor-pdfs`, `gs://cloud-samples-data/gen-app-builder/search/CUAD_v1`, `gs://cloud-samples-data/gen-app-builder/search/kaiser-health-surveys`, `gs://cloud-samples-data/gen-app-builder/search/stanford-cs-224`.
- Public Cloud Storage folders with NDJSON structured data: `gs://cloud-samples-data/gen-app-builder/search/kaggle_movies`, `gs://cloud-samples-data/gen-app-builder/search/austin_311`.

## Options / Props

### Unstructured data file limits

| File type | Default import |
|---|---|
| Text-based files such as HTML, TXT, JSON, XHTML, and XML | \< 200 MB |
| PPTX, DOCX, XLSX, and XLSM | \< 200 MB |
| PDF | \< 200 MB |

## Notes

- Non-searchable PDFs (scanned PDFs or text inside images): turn on the layout parser during data store creation. Searchable PDFs with mostly machine-readable text and many tables: consider OCR processing with the option for machine-readable text enabled. For RAG, turn on document chunking when you create the data store.
- The source: "You can import data from Cloud Storage with or without metadata using Google Cloud console, by the `ImportDocuments` method, or by streaming ingestion through CRUD methods." (API reference: `DocumentService`, `documents` REST resource). Separately: "Data import is recursive. That is, if there are folders within the bucket or folder that you specify, files within those folders are imported." Not in the official docs: the recursion applies to imports that name a Cloud Storage bucket or folder (the console import and `ImportDocuments`); the per-document CRUD methods do not list a bucket or prefix: `documents.create` ("Creates a Document.") and `documents.patch` ("Updates a Document.") take a single `Document` as the request body (`discoveryengine.v1`). Documents without metadata go directly into a bucket; the document ID is an example of metadata. The source says: "With `structData` you don't need to escape quotation marks that appear within quotation marks." Not in the official docs: this refers to the quotation marks of the metadata object itself, which `jsonData` holds as one JSON string (so each of its quotes is written `\"`), while `structData` holds it as a JSON object; a quotation mark inside a string value of `structData` still has to be escaped as `\"` like in any JSON string.
- Google Drive: syncing is supported for search; Google Identity must be set up as the identity provider in Gemini Enterprise.
- Structured BigQuery import: the schema is auto-detected; after import Google recommends editing it to map key properties such as titles. With the API you can provide your own schema as a JSON object. Importing with metadata ("enhanced structured data") needs an `id` field and a `jsonData` field; without metadata the `id` is generated.
- You can't import from BigQuery tables that have external data sources. Columns with flexible column names aren't imported.
- For custom embeddings see "Use custom embeddings" in the Agent Search documentation (Agent Search was formerly Vertex AI Search).
- Local JSON data can be uploaded directly with the API; Google recommends providing your own schema as a JSON object for better results.
- Blended search limitations (several data stores connected to one app): see "About connecting multiple data stores".
- The source twin writes the JSON Lines examples as indented blocks; they are tagged `text` here because a JSON Lines file with several lines or placeholders is not one valid JSON document.
- Corrected from the official docs: the source's `doc-2` line (title `test_doc_2`) has `"uri":"gs://test-bucket-12345678/test_doc_3.pdf"` and its `doc-3` line (title `test_doc_3`) has `"uri":"gs://test-bucket-12345678/test_doc_4.pdf"`.
- Corrected from the official docs: the source's sentence that `structData` needs no escaping of quotation marks within quotation marks is kept as a quote; it applies to the extra escaping of the whole object as a JSON string in `jsonData`, not to quotation marks inside string values, which JSON (RFC 8259) always requires to be escaped.
- Not in the official docs: the source requires JSON Lines or NDJSON for structured data in Cloud Storage, while connect-cloud-storage and `GcsSource.dataSchema` also allow a CSV file with a header (`csv`); the source's sentences are kept as a quote, limited to JSON imports, and the CSV conditions are given in a separate sentence.
- Source inconsistency (files per import request): the source allows "up to 1,000 files in a single import request" for structured data in Cloud Storage, while `GcsSource.inputUris` (`discoveryengine.v1` Discovery document) says "A request can contain at most 100 files (or 100,000 files if `data_schema` is `content`)." Both are kept as written. Which import path the source's 1,000 files applies to (console or API) is not confirmed in the official docs; for the v1 REST `documents:import` this page uses the Discovery limit of 100 files per request.
- Not in the official docs: the general per-type limit of the file size table (`< 200 MB`) and the `GcsSource.inputUris` limit for a `content` import through the API (100 MB per file) are told apart in the unstructured data line; the source page does not mention the 100 MB limit.
- `"structData": { <JSON object> }` is the source's text: `<JSON object>` stands for the members of the object, so the braces are written once (as in the example lines `"structData":{"title":"test_doc_2",...}`), not `{ { ... } }`. connect-cloud-storage.md writes the same field as `"structData": <JSON object>` as its source does, where `<JSON object>` is the whole object with its braces.
- Not in the official docs: the unstructured data line splits the source's "up to 100,000 files at a time" by `dataSchema` for the v1 REST import, as given by `GcsSource.inputUris`: 100,000 files with `content`, 100 metadata files with `document`.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261106; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/connectors/prepare-data (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [connect-cloud-storage.md](./connect-cloud-storage.md)
- [connect-bigquery.md](./connect-bigquery.md)
- [create-data-store.md](./create-data-store.md)

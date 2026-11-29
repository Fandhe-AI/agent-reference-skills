---
source: https://docs.cloud.google.com/document-ai/docs/layout-parse-quickstart
---

# Layout parser quickstart

Use the layout parser to extract elements from a document, such as text, tables, and lists: create a processor, test it in the console, then process a Cloud Storage document through REST or Python with image and table annotation and chunking enabled.

## Signature / Usage

### Create and test a processor (console)

Create a Layout parser processor from the console Processor Gallery (a name such as `quickstart-layout-processor`, in the region closest to you), optionally mark a default version with **Manage versions**, and test it with the sample document `Winnie_the_Pooh_3_Pages.pdf` through **Upload Test Document**; **Edit Layout Config** enables image or table annotation data.

### REST: process a document stored in Cloud Storage

This request enables image and table annotation by default. The URL pins the processor version `pretrained-layout-parser-v1.5-2025-08-25` and uses `v1beta3`.

```text
POST https://LOCATION-documentai.googleapis.com/v1beta3/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/processorVersions/pretrained-layout-parser-v1.5-2025-08-25:process
```

Adapted (not in the official docs): removed the trailing comma after `"includeAncestorHeadings": "INCLUDE_ANCESTOR_HEADINGS"` so that the body is valid JSON, and wrote `enableTableAnnotation` / `enableImageAnnotation` as the JSON boolean `true`.

```json
{
  "gcsDocument": {
    "gcsUri": "GCS_FILE_PATH",
    "mimeType": "MIME_TYPE"
  },
  "processOptions": {
    "layoutConfig": {
      "enableTableAnnotation": true,
      "enableImageAnnotation": true,
      "chunkingConfig": {
        "chunkSize": "CHUNK_SIZE",
        "includeAncestorHeadings": "INCLUDE_ANCESTOR_HEADINGS"
      }
    }
  }
}
```

Save the request body in `request.json`, then:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-documentai.googleapis.com/v1beta3/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/processorVersions/pretrained-layout-parser-v1.5-2025-08-25:process"
```

The source says you should receive a successful status code (2xx) and an empty response; in its "Review the output" section, a successful request returns a document object in JSON, and the most important field for Retrieval Augmented Generation (RAG) is `document.chunked_document.chunks`.

### Python

Install the client library `google-cloud-documentai`, then run the processor. This code enables image and table annotation by default.

Adapted (not in the official docs): added `from google.cloud import documentai`, which the sample uses but does not import, created the client with `ClientOptions(api_endpoint=f"{location}-documentai.googleapis.com")` so that it connects to the processor's location, and replaced `client.processor_path(...)` with `client.processor_version_path(...)`, because `processor_path` takes three arguments and the sample passes four.

```python
from google.api_core.client_options import ClientOptions
from google.cloud import documentai


def process_layout_parser(
    project_id: str, location: str, processor_id: str, gcs_uri: str, mime_type: str
):
    """
    Processes a document with the layout parser and prints chunk text.
    """
    # You must set the `api_endpoint` if you use a location other than "us".
    opts = ClientOptions(api_endpoint=f"{location}-documentai.googleapis.com")

    client = documentai.DocumentProcessorServiceClient(client_options=opts)

    # The full resource name of the processor
    processor_version_id = 'pretrained-layout-parser-v1.5-2025-08-25'
    name = client.processor_version_path(project_id, location, processor_id, processor_version_id)

    # Configure the Cloud Storage document
    gcs_document = documentai.GcsDocument(gcs_uri=gcs_uri, mime_type=mime_type)

    # Configure processing options for RAG
    # This enables annotation and context-aware chunking.
    process_options = documentai.ProcessOptions(
      # Process only specific pages
      layout_config=documentai.ProcessOptions.LayoutConfig(
          enable_table_annotation=True,
          enable_image_annotation=True,
          chunking_config=documentai.ProcessOptions.LayoutConfig.ChunkingConfig(
        chunk_size=1024,
        include_ancestor_headings=True,
          ),
      ),
  )

    # Build the request
    request = documentai.ProcessRequest(
        name=name,
        gcs_document=gcs_document,
        process_options=process_options,
    )

    # Process the document
    result = client.process_document(request=request)
    document = result.document

    print(f"Document processing complete.\n")

    print("--- RAG-Ready Chunks (with context) ---")
    for i, chunk in enumerate(document.chunked_document.chunks):
        print(f"\n--- Chunk {i} ---")

        # Print the chunk's content
        print(f"Text: {chunk.content}")
    return result
```

### Batch processing

Follow the batch processing instructions of the send request page and configure `ProcessOptions.layoutConfig` in the `batchProcess` request. The source's example of that part of the request body:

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

## Notes

- Source: https://docs.cloud.google.com/document-ai/docs/layout-parse-quickstart (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the REST body ended the `chunkingConfig` object with `"includeAncestorHeadings": "INCLUDE_ANCESTOR_HEADINGS",` (trailing comma).
- Corrected from the official docs: the Python sample starts at `def process_layout_parser(` without importing `documentai`, and calls `name = client.processor_path(project_id, location, processor_id, processor_version_id)`. In `google-cloud-documentai` 3.17.0 (PyPI, checked 2026-11-28), `DocumentProcessorServiceClient.processor_path` takes `project`, `location`, `processor`, and `processor_version_path` takes `project`, `location`, `processor`, `processor_version` (same in the `documentai_v1` and `documentai_v1beta3` clients of that package).
- Placeholders: `LOCATION` is your processor's location (the source gives `us` (United States) and `eu` (European Union) as examples). The REST and Python examples pin `pretrained-layout-parser-v1.5-2025-08-25`, and the Layout Parser table of the Document AI regions page lists v1.5 only in `europe-west4` and `us-central1` (`us` and `eu` list v1.0 only; `Global` lists v1.6 and v1.6 Pro): create the processor in `europe-west4` or `us-central1` for this version, or replace the version in the URL and in `processor_version_id` with one that your processor's region lists ([regions.md](./regions.md); https://docs.cloud.google.com/document-ai/docs/regions, retrieved 2026-11-28); `PROCESSOR_ID` is the ID of the processor; `MIME_TYPE`: layout parser supports `application/pdf` and `text/html` (as this page says); `GCS_FILE_PATH` is the file path for the Cloud Storage bucket with your document; `CHUNK_SIZE` (optional) is the chunk size, in tokens, to use when splitting documents (the batch section calls it the maximum chunk size); `INCLUDE_ANCESTOR_HEADINGS` / `INCLUDE_ANCESTOR_HEADINGS_BOOLEAN` (optional, boolean) is whether to include ancestor headings (the parents of subheadings in the original document) when splitting documents; up to two levels of headings can be included with a chunk.
- Corrected from the official docs: the REST body and the batch fragment write `"enableTableAnnotation": "true"` and `"enableImageAnnotation": "true"` as strings; the Discovery document `documentai.v1beta3.json` types both `ProcessOptions.LayoutConfig` fields as booleans, so they are written `true`. `chunkingConfig.includeAncestorHeadings` is also a boolean and `chunkSize` an integer there: replace `INCLUDE_ANCESTOR_HEADINGS` / `INCLUDE_ANCESTOR_HEADINGS_BOOLEAN` together with their quotes by `true` or `false`, and `CHUNK_SIZE` by a number. The Python sample passes native values (`True`, `1024`).
- Corrected from the official docs: the Python sample takes `location` but creates the client with `client = documentai.DocumentProcessorServiceClient()`, which uses the default endpoint, so a processor in another location such as `eu` does not match the endpoint. The sample above adds the endpoint in the same way as the send request page's Python sample (`from google.api_core.client_options import ClientOptions`, the comment `` # You must set the `api_endpoint` if you use a location other than "us". ``, `opts = ClientOptions(api_endpoint=f"{location}-documentai.googleapis.com")` and `client_options=opts`; https://docs.cloud.google.com/document-ai/docs/send-request, retrieved 2026-11-28).
- There's bounding box support only for version `pretrained-layout-parser-v1.0-2024-06-03`. The document view in the console is only available for the PDF file type.
- The source shows a full output sample for the third page of "Winnie the Pooh" (`document_layout` blocks with text blocks of types such as `header`, `paragraph`, `footer` and image blocks with `annotations`, plus `chunked_document.chunks`); it is omitted here.
- Clean up: the source says to delete your processor and project if you don't need them, to avoid unnecessary Google Cloud charges (console: Document AI, My Processors, More actions, Delete processor, enter the processor name). Try the quickstart in a disposable project first.
- Omitted: the notebook install line (it starts with `!`, so it is not a shell command) and the PowerShell variant.

## Related

- [layout-parse-chunk.md](./layout-parse-chunk.md)
- [send-request.md](./send-request.md)
- [regions.md](./regions.md)
- [file-types.md](./file-types.md)

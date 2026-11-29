---
source: https://docs.cloud.google.com/document-ai/docs/send-request
---

# Send a Document AI processing request (online and batch)

How to send a document to a Document AI processor. Online (synchronous) requests process a single document and return a `document` immediately. Batch (asynchronous) requests process multiple documents in a single request and return an operation that you can poll; when it finishes it contains a `BatchProcessMetadata` that points to the Cloud Storage bucket where the results are stored. The request code is the same for all processors; processors differ in the information they output. With the `v1` API version of Document AI or in the Google Cloud console you can send requests to a specific processor version; if you don't specify one, the default version is used.

## Signature / Usage

The request bodies below come from the source as templates: boolean and page-number placeholders (`skipHumanReview`, `BOOLEAN`, `INDIVIDUAL_PAGES`) are written without quotes, so the bodies are shown as `text`. Replace them with JSON values (for example `false`, the default for `skipHumanReview`) before sending.

### Online: process with a processor

```text
POST https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID:process
```

Adapted (not in the official docs): added the missing colon after `"individualPageSelector"`.

```text
{
  "skipHumanReview": skipHumanReview,
  "rawDocument": {
    "mimeType": "MIME_TYPE",
    "content": "IMAGE_CONTENT"
  },
  "fieldMask": "FIELD_MASK",
  "processOptions": {
    "individualPageSelector": {
      "pages": [INDIVIDUAL_PAGES]
    }
  }
}
```

Save the body in `request.json` and run:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID:process"
```

A successful request returns `200 OK` and a JSON `Document`.

### Online: process with a processor version

```text
POST https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/processorVersions/PROCESSOR_VERSION:process
```

```text
{
  "skipHumanReview": skipHumanReview,
  "rawDocument": {
    "mimeType": "MIME_TYPE",
    "content": "IMAGE_CONTENT"
  },
  "fieldMask": "FIELD_MASK"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/processorVersions/PROCESSOR_VERSION:process"
```

### Batch: start `batchProcess` on a processor

A `batchProcess` request starts a long-running operation and stores results in a Cloud Storage bucket.

```text
POST https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID:batchProcess
```

```text
{
  "inputDocuments": {
    "gcsPrefix": {
      "gcsUriPrefix": "INPUT_BUCKET_FOLDER"
    }
  },
  "documentOutputConfig": {
    "gcsOutputConfig": {
      "gcsUri": "OUTPUT_BUCKET_FOLDER",
      "fieldMask": "FIELD_MASK"
    }
  },
  "skipHumanReview": BOOLEAN
}
```

Instead of using `gcsPrefix` to include all the files in a Cloud Storage folder, you can use `documents` to list each file individually:

```text
  "inputDocuments": {
    "gcsDocuments": {
      "documents": [
        {
          "gcsUri": "gs://BUCKET/PATH/TO/DOCUMENT1.ext",
          "mimeType": "MIME_TYPE"
        },
        {
          "gcsUri": "gs://BUCKET/PATH/TO/DOCUMENT2.ext",
          "mimeType": "MIME_TYPE"
        }
      ]
    }
  }
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID:batchProcess"
```

The response is the operation name:

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID"
}
```

For a processor version, the source POSTs the same body to `https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/processorVersions/PROCESSOR_VERSION:batchProcess`.

### Batch: get the results

Send a `GET` request to the `operations` resource. `OPERATION_ID` is the last element of the operation name (for example `bc4e1d412863e626` in `projects/PROJECT_ID/locations/LOCATION/operations/bc4e1d412863e626`).

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     "https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID"
```

The response body contains an `Operation`. If the operation has completed successfully, its `metadata` field holds a `BatchProcessMetadata` with information about the processed documents (in the source sample: `"state": "SUCCEEDED"`, `"done": true`, and per-document `individualProcessStatuses[]` with `inputGcsSource` and `outputGcsDestination`).

## Notes

- Source: https://docs.cloud.google.com/document-ai/docs/send-request (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the online request body wrote `"individualPageSelector" {` (no colon).
- Placeholders: `LOCATION` is the processor's location, for example `us` (United States) or `eu` (European Union); `PROCESSOR_ID` is the ID of the processor; `PROCESSOR_VERSION` is a processor version identifier such as `pretrained-TYPE-vX.X-YYYY-MM-DD`, `stable` or `rc`; `skipHumanReview` / `BOOLEAN` is a boolean to disable human review, supported by Human-in-the-Loop processors only (`true` skips human review, `false` enables it (default)); `MIME_TYPE` is one of the valid MIME types (see the file types page); `IMAGE_CONTENT` is inline document content, for JSON the base64 encoding (ASCII string) of the binary data; `FIELD_MASK` is a comma-separated list of fully qualified `Document` field names, for example `text,entities,pages.pageNumber`; `INDIVIDUAL_PAGES` is a list of individual pages to process (alternatively use `fromStart` or `fromEnd`); `INPUT_BUCKET_FOLDER` and `OUTPUT_BUCKET_FOLDER` have the form `gs://bucket/directory/`, and the requesting user must have read permission on the input bucket and write permission on the output bucket.
- `rawDocument` carries the content as a base64 string. Alternatively specify `inlineDocument`, which is the same `Document` JSON format returned by Document AI, so requests can be chained (for example classify, then extract).
- If the batch input files are in a bucket in another project, you must provide access to that bucket first (cross-project file access setup).
- Batch processing allows a maximum of 1,000 files per request; with more documents, divide them into multiple batches. The Document AI Toolbox (a Python SDK) can create batches of documents from a Cloud Storage folder.
- The source's sample operation response shows `humanReviewStatus` with `"state": "ERROR"` and `"stateMessage": "Sharded document protos are not supported for human review."`.
- Human in the Loop (HITL) is listed with the deprecated date January 16, 2024 on the Document AI deprecations page. Source: https://docs.cloud.google.com/document-ai/docs/deprecation (retrieved 2026-11-28).
- Omitted: the PowerShell variants; the C#, Java, Node.js and Python online samples, the C#, Go, Java, Node.js and Python batch samples, and the Python Toolbox batching sample (the twin replaced identifiers in those code blocks with documentation URLs); a second batch Go sample and the batch Ruby sample (left out by code priority; REST covers the same request).

## Related

- [file-types.md](./file-types.md)
- [regions.md](./regions.md)
- [layout-parse-quickstart.md](./layout-parse-quickstart.md)

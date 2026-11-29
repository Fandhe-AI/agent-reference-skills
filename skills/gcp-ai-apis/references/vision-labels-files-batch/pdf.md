---
source: https://docs.cloud.google.com/vision/docs/pdf
---

# Vision API PDF / TIFF Document Text Detection (Offline)

The Vision API can detect and transcribe text from PDF and TIFF files stored in Cloud Storage. Requests use `files:asyncBatchAnnotate`, an offline (asynchronous) request whose status is available through `operations` resources. Output is written as JSON files to the Cloud Storage bucket you specify.

## Signature / Usage

### REST request

`POST https://vision.googleapis.com/v1/files:asyncBatchAnnotate`

```json
{
  "requests":[
    {
      "inputConfig": {
        "gcsSource": {
          "uri": "CLOUD_STORAGE_FILE_URI"
        },
        "mimeType": "application/pdf"
      },
      "features": [
        {
          "type": "FEATURE_TYPE"
        }
      ],
      "outputConfig": {
        "gcsDestination": {
          "uri": "CLOUD_STORAGE_BUCKET"
        },
        "batchSize": 1
      }
    }
  ]
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vision.googleapis.com/v1/files:asyncBatchAnnotate"
```

Response (a long-running operation):

```json
{
  "name": "projects/usable-auth-library/operations/1efec2285bd442df"
}
```

Poll the operation with `v1.operations`:

```text
GET https://vision.googleapis.com/v1/operations/operation-id
```

Adapted (not in the official docs): the source's poll command takes the token from `gcloud auth application-default print-access-token` (Application Default Credentials), while the request above uses `gcloud auth print-access-token`; it is changed to `gcloud auth print-access-token` so that both calls use the same gcloud CLI account.

```bash
curl -X GET -H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
https://vision.googleapis.com/v1/projects/project-id/locations/location-id/operations/1efec2285bd442df
```

Once the operation has completed, `state` shows as `DONE` and the results are written to the Cloud Storage file you specified (while it runs, `metadata.state` is `RUNNING`):

```json
{
  "name": "operations/1efec2285bd442df",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.vision.v1.OperationMetadata",
    "state": "DONE",
    "createTime": "2019-05-15T20:56:30.622473785Z",
    "updateTime": "2019-05-15T20:56:41.666379749Z"
  },
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.cloud.vision.v1.AsyncBatchAnnotateFilesResponse",
    "responses": [
      {
        "outputConfig": {
          "gcsDestination": {
            "uri": "gs://your-bucket-name/folder/"
          },
          "batchSize": 1
        }
      }
    ]
  }
}
```

### Python

```python
def async_detect_document(gcs_source_uri, gcs_destination_uri):
    """OCR with PDF/TIFF as source files on GCS"""
    import json
    import re
    from google.cloud import vision
    from google.cloud import storage

    # Supported mime_types are: 'application/pdf' and 'image/tiff'
    mime_type = "application/pdf"

    # How many pages should be grouped into each json output file.
    batch_size = 2

    client = vision.ImageAnnotatorClient()

    feature = vision.Feature(type_=vision.Feature.Type.DOCUMENT_TEXT_DETECTION)

    gcs_source = vision.GcsSource(uri=gcs_source_uri)
    input_config = vision.InputConfig(gcs_source=gcs_source, mime_type=mime_type)

    gcs_destination = vision.GcsDestination(uri=gcs_destination_uri)
    output_config = vision.OutputConfig(
        gcs_destination=gcs_destination, batch_size=batch_size
    )

    async_request = vision.AsyncAnnotateFileRequest(
        features=[feature], input_config=input_config, output_config=output_config
    )

    operation = client.async_batch_annotate_files(requests=[async_request])

    print("Waiting for the operation to finish.")
    operation.result(timeout=420)

    # Once the request has completed and the output has been
    # written to GCS, we can list all the output files.
    storage_client = storage.Client()

    match = re.match(r"gs://([^/]+)/(.+)", gcs_destination_uri)
    bucket_name = match.group(1)
    prefix = match.group(2)

    bucket = storage_client.get_bucket(bucket_name)

    # List objects with the given prefix, filtering out folders.
    blob_list = [
        blob
        for blob in list(bucket.list_blobs(prefix=prefix))
        if not blob.name.endswith("/")
    ]
    print("Output files:")
    for blob in blob_list:
        print(blob.name)

    # Process the first output file from GCS.
    # Since we specified batch_size=2, the first response contains
    # the first two pages of the input file.
    output = blob_list[0]

    json_string = output.download_as_bytes().decode("utf-8")
    response = json.loads(json_string)

    # The actual response for the first page of the input file.
    first_page_response = response["responses"][0]
    annotation = first_page_response["fullTextAnnotation"]

    # Here we print the full text from the first page.
    # The response contains more information:
    # annotation/pages/blocks/paragraphs/words/symbols
    # including confidence scores and bounding boxes
    print("Full text:\n")
    print(annotation["text"])

```

### gcloud

PDF:

```bash
gcloud ml vision detect-text-pdf gs://my_bucket/input_file  gs://my_bucket/out_put_prefix
```

TIFF:

```bash
gcloud ml vision detect-text-tiff gs://my_bucket/input_file  gs://my_bucket/out_put_prefix
```

### Multi-regional endpoint

REST (`REGION_ID` is `us` or `eu`; the request body and `curl` command are the same as above, with this URL):

```text
POST https://REGION_ID-vision.googleapis.com/v1/projects/PROJECT_ID/locations/REGION_ID/files:asyncBatchAnnotate
```

## Notes

- Request fields:
  - `inputConfig` replaces the `image` field used in other Vision API requests. `gcsSource.uri` is the Cloud Storage URI of the PDF or TIFF file (accessible to the user or service account making the request); `mimeType` is one of the accepted file types: `application/pdf` or `image/tiff`.
  - `FEATURE_TYPE`: `DOCUMENT_TEXT_DETECTION` or `TEXT_DETECTION`. Currently these are the only feature types available for offline (asynchronous) large batch file (PDF/TIFF) annotation.
  - `outputConfig.gcsDestination.uri`: a valid Cloud Storage URI. The bucket must be writeable by the user or service account making the request. The filename will be `output-x-to-y`, where `x` and `y` represent the PDF/TIFF page numbers included in that output file. If the file exists, its contents will be overwritten.
  - `outputConfig.batchSize`: how many pages of output should be included in each output JSON file.
- Limitations: the Vision API accepts PDF/TIFF files up to 2000 pages. Larger files will return an error.
- Authentication: API keys are not supported for `files:asyncBatchAnnotate` requests; use a service account. You can use an API key to query the status of the operation.
- This feature returns results with `normalizedVertices` [0,1] and not real pixel values (`vertices`).
- Multi-regional support applies only to the OCR feature (types `TEXT_DETECTION` or `DOCUMENT_TEXT_DETECTION`). Supported regions: `us` (USA country only) and `eu` (The European Union). Endpoints: `vision.googleapis.com` (global), `eu-vision.googleapis.com` and `us-vision.googleapis.com`. The client libraries access the global endpoint by default; the source's client-library endpoint samples are the same as on https://docs.cloud.google.com/vision/docs/ocr and are omitted here.
- Source: https://docs.cloud.google.com/vision/docs/pdf (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- PDF/TIFF is only available for files stored in Cloud Storage; response JSON is also saved to Cloud Storage. Pricing for PDF/TIFF text detection is at the `DOCUMENT_TEXT_DETECTION` or `TEXT_DETECTION` rate (see the Vision pricing page).
- The account used for authentication must have access to the Cloud Storage bucket that you specify for the output (`roles/editor` or `roles/storage.objectCreator` or above). `roles/editor` is a basic role that grants broad write access across the whole project, not only to the output bucket; the narrower `roles/storage.objectCreator` also meets the source's requirement.
- Source inconsistency: the first poll example uses `GET https://vision.googleapis.com/v1/operations/operation-id`, while the curl example uses `.../v1/projects/project-id/locations/location-id/operations/1efec2285bd442df`. Both URLs are copied as the source writes them.
- Corrected from the official docs: the poll command is written `curl -X GET -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \`, although the source's request command assumes that you have logged in to the gcloud CLI with your user account (`gcloud init` or `gcloud auth login`, or Cloud Shell) and uses `gcloud auth print-access-token`. The gcloud CLI 593.0.0 help says `gcloud auth application-default print-access-token` prints a token for the current Application Default Credential, which is set by `gcloud auth application-default login`, `gcloud auth login --cred-file=/path/to/cred/file --update-adc` or the `GOOGLE_APPLICATION_CREDENTIALS` environment variable, so the source's poll fails when ADC is not set up and runs as a different identity when ADC holds other credentials.
- When a coordinate value is 0, the coordinate is omitted in the JSON response (a full-image bounding poly appears as `[{},{"x": 1},{"x": 1,"y": 1},{"y": 1}]`).
- Output JSON is like an image's document text detection response (or text detection for `TEXT_DETECTION`) with the addition of a `context` field showing the location of the PDF or TIFF that was specified and the number of pages in the file. The full-file example is omitted because it contains `...` elisions.
- By default Cloud Vision stores and processes resources in a Global location, which means Cloud Vision doesn't guarantee that your resources will remain within a particular location or region. If you choose the European Union location, Google will store your data and process it only in the European Union.
- Online small-batch annotation of PDF/TIFF/GIF is on a separate page (Online small batch file annotation). For structured form parsing and entity extraction on scanned documents the source suggests Document AI (see the Document AI references of this skill).
- Try the Python and `curl` samples in a disposable project and bucket: the operation writes files (overwriting same-named outputs) and is billed.
- Omitted: the in-progress operation body, the regional `curl` command and the PowerShell, Go, Java and Node.js samples; C#, PHP and Ruby are only linked in the source.

## Related

- [batch.md](./batch.md)
- [labels.md](./labels.md)

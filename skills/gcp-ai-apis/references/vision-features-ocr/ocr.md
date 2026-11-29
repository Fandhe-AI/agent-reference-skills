---
source: https://docs.cloud.google.com/vision/docs/ocr
---

# Detect Text (OCR) with the Vision API

The Vision API provides two OCR annotation features: `TEXT_DETECTION` extracts text from any image (for example a street sign) and returns the whole string plus individual words with bounding boxes; `DOCUMENT_TEXT_DETECTION` is optimized for dense text and documents and returns page, block, paragraph, word and break information.

## Signature / Usage

### Detect text in a local image (gcloud)

```bash
gcloud ml vision detect-text ./path/to/local/file.jpg
```

### Detect text in a local image (REST)

Send the base64 string of the image as `image.content`. Replace `BASE64_ENCODED_IMAGE` and `PROJECT_ID`.

```text
POST https://vision.googleapis.com/v1/images:annotate
```

```json
{
  "requests": [
    {
      "image": {
        "content": "BASE64_ENCODED_IMAGE"
      },
      "features": [
        {
          "type": "TEXT_DETECTION"
        }
      ]
    }
  ]
}
```

Save the request body in `request.json`, then:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vision.googleapis.com/v1/images:annotate"
```

### Detect text in a local image (Python)

```python
def detect_text(path):
    """Detects text in the file."""
    from google.cloud import vision

    client = vision.ImageAnnotatorClient()

    with open(path, "rb") as image_file:
        content = image_file.read()

    image = vision.Image(content=content)

    response = client.text_detection(image=image)
    texts = response.text_annotations
    print("Texts:")

    for text in texts:
        print(f'\n"{text.description}"')

        vertices = [
            f"({vertex.x},{vertex.y})" for vertex in text.bounding_poly.vertices
        ]

        print("bounds: {}".format(",".join(vertices)))

    if response.error.message:
        raise Exception(
            "{}\nFor more info on error messages, check: "
            "https://cloud.google.com/apis/design/errors".format(response.error.message)
        )

```

### Detect text in a remote image (Cloud Storage or Web)

```bash
gcloud ml vision detect-text gs://cloud-samples-data/vision/ocr/sign.jpg
```

REST body (`CLOUD_STORAGE_IMAGE_URI` is a Cloud Storage object you can at least read, for example `gs://cloud-samples-data/vision/ocr/sign.jpg`):

```json
{
  "requests": [
    {
      "image": {
        "source": {
          "imageUri": "CLOUD_STORAGE_IMAGE_URI"
        }
       },
       "features": [
         {
           "type": "TEXT_DETECTION"
         }
       ]
    }
  ]
}
```

### Language hints (optional)

```json
{
  "requests": [
    {
      "image": {
        "source": {
          "imageUri": "IMAGE_URL"
        }
      },
      "features": [
        {
          "type": "DOCUMENT_TEXT_DETECTION"
        }
      ],
      "imageContext": {
        "languageHints": ["en-t-i0-handwrit"]
      }
    }
  ]
}
```

### Regional endpoint (REST)

Replace `REGION_ID` with `us` or `eu`, plus `CLOUD_STORAGE_IMAGE_URI` and `PROJECT_ID`; the request body is the same as for the remote image above.

```text
POST https://REGION_ID-vision.googleapis.com/v1/projects/PROJECT_ID/locations/REGION_ID/images:annotate
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://REGION_ID-vision.googleapis.com/v1/projects/PROJECT_ID/locations/REGION_ID/images:annotate"
```

### Regional endpoint (Python client library)

```python
from google.cloud import vision

client_options = {"api_endpoint": "eu-vision.googleapis.com"}

client = vision.ImageAnnotatorClient(client_options=client_options)
```

## Notes

- Asynchronous offline batch image annotation is supported for all features: up to 2000 image files, with response JSON files stored in a Cloud Storage bucket (https://docs.cloud.google.com/vision/docs/batch).
- `languageHints`: both OCR request types accept one or more hints; an empty value usually yields the best results because omitting it enables automatic language detection. Latin-alphabet languages need no hint. A wrong hint can be a significant hindrance. An error is returned if a specified language is not supported (https://cloud.google.com/vision/docs/languages). The format follows BCP47; `en-t-i0-handwrit` means "English transformed from handwriting".
- Zero coordinates are omitted in the JSON response: a bounding poly around a 100 x 100 pixel image is `[{},{"x": 100},{"x": 100,"y": 100},{"y": 100}]`.
- The sample response (`WAITING? PLEASE TURN OFF YOUR ENGINE`) is not reproduced here; it contains `textAnnotations` entries with `locale`, `description` and `boundingPoly.vertices`, and a `fullTextAnnotation` with `pages` and `text`.
- Multi-regional support applies only to the OCR feature (types `TEXT_DETECTION` or `DOCUMENT_TEXT_DETECTION`). Supported regions: `us` (USA country only) and `eu` (The European Union).
- By default Cloud Vision stores and processes resources in a Global location, which means Cloud Vision doesn't guarantee that your resources will remain within a particular location or region. If you choose the European Union location, Google will store your data and process it only in the European Union; you and your users can access the data from any location.
- Endpoints: the global API endpoint `vision.googleapis.com`, the European Union endpoint `eu-vision.googleapis.com` and the United States endpoint `us-vision.googleapis.com`. For the European Union the source lists these REST URLs; use the US endpoint with the same methods:
  - `https://eu-vision.googleapis.com/v1/projects/PROJECT_ID/locations/eu/images:annotate`
  - `https://eu-vision.googleapis.com/v1/projects/PROJECT_ID/locations/eu/images:asyncBatchAnnotate`
  - `https://eu-vision.googleapis.com/v1/projects/PROJECT_ID/locations/eu/files:annotate`
  - `https://eu-vision.googleapis.com/v1/projects/PROJECT_ID/locations/eu/files:asyncBatchAnnotate`
- The client libraries access the global API endpoint (`vision.googleapis.com`) by default; set the endpoint explicitly for regional processing, as in the Python sample above.
- Mobile apps: the source points to Firebase Machine Learning and ML Kit. Scanned documents: Document AI (see `fulltext-annotations.md` and the Document AI references of this skill).
- Remote images over HTTP / HTTPS: Google cannot guarantee the request will be completed; do not depend on externally-hosted images for production applications.
- The `PROJECT_ID` in `x-goog-user-project` is your Google Cloud project; the curl commands assume `gcloud init` / `gcloud auth login` or Cloud Shell.
- For a remote image in Python the source's `detect_text_uri(uri)` sets `image.source.image_uri = uri` instead of `vision.Image(content=content)`; the full function is omitted.
- Omitted: the Node.js local-file sample (it uses `await` at the top level of a script that loads the library with `require`, which does not run as written in a CommonJS script, and reads a `fileName` that is only defined in a commented-out line), and the source's Go, Java, PowerShell and Node.js (Cloud Storage and regional) samples; C#, PHP and Ruby are only linked.
- Source: https://docs.cloud.google.com/vision/docs/ocr (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [fulltext-annotations.md](./fulltext-annotations.md)
- [request.md](./request.md)
- [supported-files.md](./supported-files.md)
- [features-list.md](./features-list.md)

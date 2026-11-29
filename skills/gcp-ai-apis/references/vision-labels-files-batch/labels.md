---
source: https://docs.cloud.google.com/vision/docs/labels
---

# Vision API Label Detection

The Cloud Vision API can detect and extract information about entities in an image, across a broad group of categories. Labels can identify general objects, locations, activities, animal species, products, and more. Labels are returned in English only; the Cloud Translation API can translate English labels into other languages.

## Signature / Usage

### REST: local image (base64 content)

Send the base64 encoded image in the request body (`POST https://vision.googleapis.com/v1/images:annotate`). The body is shown as `text` because `RESULTS_INT` is an unquoted integer placeholder: replace it with an integer, or remove the `maxResults` line.

```text
{
  "requests": [
    {
      "image": {
        "content": "BASE64_ENCODED_IMAGE"
      },
      "features": [
        {
          "maxResults": RESULTS_INT,
          "type": "LABEL_DETECTION"
        }
      ]
    }
  ]
}
```

Save the body as `request.json` and run:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://vision.googleapis.com/v1/images:annotate"
```

### REST: remote image (Cloud Storage URI)

`CLOUD_STORAGE_IMAGE_URI` is the path to a valid image file in a Cloud Storage bucket (you must at least have read privileges to the file), for example `gs://cloud-samples-data/vision/label/setagaya.jpeg`. Send it with the same `curl` command as above.

Adapted (not in the official docs): removed the trailing comma after the last `features` element, which makes the source's body invalid JSON; shown as `text` because `RESULTS_INT` is an unquoted integer placeholder.

```text
{
  "requests": [
    {
      "image": {
        "source": {
          "gcsImageUri": "CLOUD_STORAGE_IMAGE_URI"
        }
      },
      "features": [
        {
          "maxResults": RESULTS_INT,
          "type": "LABEL_DETECTION"
        }
      ]
    }
  ]
}
```

### Python: local image

```python
def detect_labels(path):
    """Detects labels in the file."""
    from google.cloud import vision

    client = vision.ImageAnnotatorClient()

    with open(path, "rb") as image_file:
        content = image_file.read()

    image = vision.Image(content=content)

    response = client.label_detection(image=image)
    labels = response.label_annotations
    print("Labels:")

    for label in labels:
        print(label.description)

    if response.error.message:
        raise Exception(
            "{}\nFor more info on error messages, check: "
            "https://cloud.google.com/apis/design/errors".format(response.error.message)
        )

```

### Python: remote image (Cloud Storage URI or Web URL)

```python
def detect_labels_uri(uri):
    """Detects labels in the file located in Google Cloud Storage or on the
    Web."""
    from google.cloud import vision

    client = vision.ImageAnnotatorClient()
    image = vision.Image()
    image.source.image_uri = uri

    response = client.label_detection(image=image)
    labels = response.label_annotations
    print("Labels:")

    for label in labels:
        print(label.description)

    if response.error.message:
        raise Exception(
            "{}\nFor more info on error messages, check: "
            "https://cloud.google.com/apis/design/errors".format(response.error.message)
        )

```

### gcloud

```bash
gcloud ml vision detect-labels gs://cloud-samples-data/vision/label/setagaya.jpeg
```

## Notes

- Response fields: each label annotation has a description, a score, topicality, and an opaque label ID:
  - `mid`: if present, a machine-generated identifier (MID) corresponding to the entity's Google Knowledge Graph entry. `mid` values remain unique across different languages.
  - `description`: the label description.
  - `score`: the confidence score, which ranges from 0 (no confidence) to 1 (very high confidence).
  - `topicality`: the relevancy of the Image Content Annotation (ICA) label to the image; it measures how important / central a label is to the overall context of a page.
- Both REST bodies are in `text` fences, not `json`: `"maxResults": RESULTS_INT` is an unquoted integer placeholder, which is not valid JSON until it is replaced.
- `RESULTS_INT` (`maxResults`): (Optional) An integer value of results to return. If you omit the `"maxResults"` field and its value, the API returns the default value of 10 results. This field does not apply to `TEXT_DETECTION`, `DOCUMENT_TEXT_DETECTION`, or `CROP_HINTS`.
- Corrected from the official docs: the remote-image request body closes the last `features` element with `},` immediately before the array's closing `]` (a trailing comma); the comma is removed.
- The remote-image REST body uses `gcsImageUri`; the Discovery document marks `ImageSource.gcsImageUri` as superseded by `imageUri`, which the source's "Try it" body and the Python remote sample (`image.source.image_uri`) use.
- The source's "Try it" request body for the same image uses `"maxResults": 5` and `"imageUri": "gs://cloud-samples-data/vision/label/setagaya.jpeg"`.
- Source: https://docs.cloud.google.com/vision/docs/labels (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The Vision API supports offline asynchronous batch image annotation for all features, up to 2000 image files; see [batch.md](./batch.md).
- When fetching images from HTTP/HTTPS URLs, Google cannot guarantee the request will be completed (host denial, throttling, abuse prevention). The source says not to depend on externally-hosted images for production applications.
- The source suggests Firebase Machine Learning and ML Kit for mobile apps.
- Omitted: the `200 OK` sample response (labels `Street`, `Snapshot`, `Town`, `Night`, `Alley` with `mid`, `score` and `topicality`), the PowerShell, Go, Java and Node.js samples; C#, PHP and Ruby are only linked in the source.

## Related

- [batch.md](./batch.md)
- [pdf.md](./pdf.md)

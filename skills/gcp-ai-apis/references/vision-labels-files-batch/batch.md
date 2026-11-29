---
source: https://docs.cloud.google.com/vision/docs/batch
---

# Vision API Offline Batch Image Annotation

The Vision API can run offline (asynchronous) detection and annotation of a large batch of image files using any Vision feature type, for example `TEXT_DETECTION`, `LABEL_DETECTION` and `LANDMARK_DETECTION` for a single batch. Output is written as JSON files to a Cloud Storage bucket you specify.

## Signature / Usage

### Python

Each `requests` element corresponds to a single image; add one request element per image.

```python

from google.cloud import vision_v1


def sample_async_batch_annotate_images(
    input_image_uri="gs://cloud-samples-data/vision/label/wakeupcat.jpg",
    output_uri="gs://your-bucket/prefix/",
):
    """Perform async batch image annotation."""
    client = vision_v1.ImageAnnotatorClient()

    source = {"image_uri": input_image_uri}
    image = {"source": source}
    features = [
        {"type_": vision_v1.Feature.Type.LABEL_DETECTION},
        {"type_": vision_v1.Feature.Type.IMAGE_PROPERTIES},
    ]

    # Each requests element corresponds to a single image.  To annotate more
    # images, create a request element for each image and add it to
    # the array of requests
    requests = [{"image": image, "features": features}]
    gcs_destination = {"uri": output_uri}

    # The max number of responses to output in each JSON file
    batch_size = 2
    output_config = {"gcs_destination": gcs_destination, "batch_size": batch_size}

    operation = client.async_batch_annotate_images(
        requests=requests, output_config=output_config
    )

    print("Waiting for operation to complete...")
    response = operation.result(90)

    # The output is written to GCS with the provided output_uri as prefix
    gcs_output_uri = response.output_config.gcs_destination.uri
    print(f"Output written to GCS with prefix: {gcs_output_uri}")

```

### Node.js

```javascript
/**
 * TODO(developer): Uncomment these variables before running the sample.
 */
// const inputImageUri = 'gs://cloud-samples-data/vision/label/wakeupcat.jpg';
// const outputUri = 'gs://YOUR_BUCKET_ID/path/to/save/results/';

// Imports the Google Cloud client libraries
const {ImageAnnotatorClient} = require('@google-cloud/vision').v1;

// Instantiates a client
const client = new ImageAnnotatorClient();

// You can send multiple images to be annotated, this sample demonstrates how to do this with
// one image. If you want to use multiple images, you have to create a request object for each image that you want annotated.
async function asyncBatchAnnotateImages() {
  // Set the type of annotation you want to perform on the image
  // https://cloud.google.com/vision/docs/reference/rpc/google.cloud.vision.v1#google.cloud.vision.v1.Feature.Type
  const features = [{type: 'LABEL_DETECTION'}];

  // Build the image request object for that one image. Note: for additional images you have to create
  // additional image request objects and store them in a list to be used below.
  const imageRequest = {
    image: {
      source: {
        imageUri: inputImageUri,
      },
    },
    features: features,
  };

  // Set where to store the results for the images that will be annotated.
  const outputConfig = {
    gcsDestination: {
      uri: outputUri,
    },
    batchSize: 2, // The max number of responses to output in each JSON file
  };

  // Add each image request object to the batch request and add the output config.
  const request = {
    requests: [
      imageRequest, // add additional request objects here
    ],
    outputConfig,
  };

  // Make the asynchronous batch request.
  const [operation] = await client.asyncBatchAnnotateImages(request);

  // Wait for the operation to complete
  const [filesResponse] = await operation.promise();

  // The output is written to GCS with the provided output_uri as prefix
  const destinationUri = filesResponse.outputConfig.gcsDestination.uri;
  console.log(`Output written to GCS with prefix: ${destinationUri}`);
}

asyncBatchAnnotateImages();
```

## Options / Props

### Supported feature types

| Feature type | Description |
|---|---|
| `CROP_HINTS` | Determine suggested vertices for a crop region on an image. |
| `DOCUMENT_TEXT_DETECTION` | Perform OCR on dense text images, such as documents (PDF/TIFF), and images with handwriting. `TEXT_DETECTION` can be used for sparse text images. Takes precedence when both `DOCUMENT_TEXT_DETECTION` and `TEXT_DETECTION` are present. |
| `FACE_DETECTION` | Detect faces within the image. |
| `IMAGE_PROPERTIES` | Compute a set of image properties, such as the image's dominant colors. |
| `LABEL_DETECTION` | Add labels based on image content. |
| `LANDMARK_DETECTION` | Detect geographic landmarks within the image. |
| `LOGO_DETECTION` | Detect company logos within the image. |
| `OBJECT_LOCALIZATION` | Detect and extract multiple objects in an image. |
| `SAFE_SEARCH_DETECTION` | Run SafeSearch to detect potentially unsafe or undesirable content. |
| `TEXT_DETECTION` | Perform Optical Character Recognition (OCR) on text within the image. Text detection is optimized for areas of sparse text within a larger image. If the image is a document (PDF/TIFF), has dense text, or contains handwriting, use `DOCUMENT_TEXT_DETECTION` instead. |
| `WEB_DETECTION` | Detect topical entities such as news, events, or celebrities within the image, and find similar images on the web using the power of Google Image Search. |

## Notes

- Online (synchronous) requests (`images:annotate` or `files:annotate`) immediately return inline annotations and limit the number of files in a single request: with `images:annotate` you can only specify a small number of images (<=16); with `files:annotate` you can only specify a single file and a small number of pages (<=5) in that file.
- Offline (asynchronous) requests (`images:asyncBatchAnnotate` or `files:asyncBatchAnnotate`) start a long-running operation (LRO) and do not immediately return a response. When the LRO completes, annotations are stored as files in a Cloud Storage bucket you specify. `images:asyncBatchAnnotate` allows up to 2000 images per request; `files:asyncBatchAnnotate` allows larger batches of files and more pages (<=2000) per file.
- The Vision API accepts up to 2,000 image files; a larger batch returns an error.
- If some files in a batch were not processed successfully, resubmit only the failed files to avoid being charged for files that were processed successfully.
- A successful request returns response JSON files in the Cloud Storage bucket you indicated; the number of responses per JSON file is dictated by `batch_size`. The returned response is similar to regular Vision API feature responses, depending on which features you request, and also contains a `context` field showing the file's URI.
- Omitted: the source's output file examples (`offline_batch_output/output-1-to-2.json` and `output-3-to-3.json`, which contain `...` elisions).
- Run the samples in a disposable project and bucket; the operations are billed and write output files.
- Omitted: the Java sample (the source also shows Java).
- Source: https://docs.cloud.google.com/vision/docs/batch (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [labels.md](./labels.md)
- [pdf.md](./pdf.md)

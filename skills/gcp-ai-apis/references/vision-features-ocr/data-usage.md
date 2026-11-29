---
source: https://docs.cloud.google.com/vision/docs/data-usage
---

# Vision API Data Usage FAQ

How Google uses, shares, stores and protects content sent to the Vision API.

## Signature / Usage

### Online operations endpoint

The source page has no code block; the endpoint below is borrowed from the request-format page. `images:annotate` (Discovery `vision.images.annotate`) takes a `BatchAnnotateImagesRequest`; it is the online image annotation call covered by the in-memory processing statement below.

```text
POST https://vision.googleapis.com/v1/images:annotate
```

## Notes

- Online (immediate response) operations (`BatchAnnotateImages` and `BatchAnnotateFiles`): the image data is processed in memory and not persisted to disk.
- Asynchronous offline batch operations (`AsyncBatchAnnotateImages` and `AsyncBatchAnnotateFiles`): the image is stored for a short period of time to perform the analysis and return the results; the stored image is typically deleted right after the processing is done, with a failsafe time to live (TTL) of a few hours.
- Google does not use your content (such as images and labels) for any purpose except to provide the Vision API service, and does not use it to train and improve Cloud Vision features such as its machine perception model.
- Content is not made available to the public or shared with any third party; it is used only as necessary to provide the service. The Vision API complies with the Cloud Data Processing Addendum (https://cloud.google.com/terms/data-processing-addendum).
- Google temporarily logs some request metadata (such as the time the request was received and the size of the request) to improve the service and combat abuse.
- Google does not claim ownership of content you transmit to the Vision API.
- Reselling: you are not permitted to resell the Vision API service; you can use Vision API features as a component of solutions you offer to end customers.
- Security measures: see https://cloud.google.com/security.
- Snippet taken from https://docs.cloud.google.com/vision/docs/request
- Source: https://docs.cloud.google.com/vision/docs/data-usage (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [request.md](./request.md)
- [ocr.md](./ocr.md)

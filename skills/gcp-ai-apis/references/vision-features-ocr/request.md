---
source: https://docs.cloud.google.com/vision/docs/request
---

# Vision API Request and Response Format

The Vision API is a REST API with a single endpoint and one HTTP method (`annotate`). Requests are JSON `POST` requests to `https://vision.googleapis.com/v1/images:annotate`, authenticated with an API key or an OAuth token.

## Signature / Usage

### Endpoint

```text
POST https://vision.googleapis.com/v1/images:annotate
```

### Request body

The body contains a single `requests` list of `AnnotateImageRequest` objects. The `/9j/...` content below is the source's abbreviated base64 placeholder.

```text
{
  "requests":[
    {
      "image":{
        "content":"/9j/7QBEUGhvdG9...image contents...eYxxxzj/Coa6Bax//Z"
      },
      "features":[
        {
          "type":"LABEL_DETECTION",
          "maxResults":1
        }
      ]
    }
  ]
}
```

### Image from a Cloud Storage URI

```json
{
  "requests":[
    {
      "image":{
        "source":{
          "imageUri":
            "gs://bucket_name/path_to_image_object"
        }
      },
      "features":[
        {
          "type":"LABEL_DETECTION",
          "maxResults":1
        }
      ]
    }
  ]
}
```

### Image from a public HTTP / HTTPS URL

```json
{
  "requests":[
    {
      "image":{
        "source":{
          "imageUri":
            "https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png"
        }
      },
      "features":[
        {
          "type":"LOGO_DETECTION",
          "maxResults":1
        }
      ]
    }
  ]
}
```

### Sample label detection response

```json
{
  "responses": [
    {
      "labelAnnotations": [
        {
          "mid": "/m/0bt9lr",
          "description": "dog",
          "score": 0.97346616
        },
        {
          "mid": "/m/09686",
          "description": "vertebrate",
          "score": 0.85700572
        },
        {
          "mid": "/m/01pm38",
          "description": "clumber spaniel",
          "score": 0.84881884
        },
        {
          "mid": "/m/04rky",
          "description": "mammal",
          "score": 0.847575
        },
        {
          "mid": "/m/02wbgd",
          "description": "english cocker spaniel",
          "score": 0.75829375
        }
      ]
    }
  ]
}
```

## Notes

- Every request must contain a `requests` list, which contains one or more `AnnotateImageRequest` objects. Within the list:
  - `image` specifies the image file: a base64-encoded string (`image.content`), a Cloud Storage file location (`image.source.imageUri`), or a publicly-accessible HTTP or HTTPS URL (`image.source.imageUri`).
  - `features` lists the types of annotation to perform on the image; one or many types, as well as the `maxResults` to return for each.
  - `imageContext` (not shown in the examples) specifies hints to the service: bounding boxes, languages, and crop hints aspect ratios.
- The single endpoint is `https://vision.googleapis.com/v1/images`, with one HTTP request method (`annotate`).
- A Cloud Storage file must be accessible to the authentication method in use. With an API key the file must be publicly accessible (this makes the object readable by anyone); with a service account, the service account itself must have read access to the file.
- Source inconsistency: this page says "If you're using a service account, the file must be accessible to the user who created the service account.", while the Product Search CSV page (https://docs.cloud.google.com/vision/product-search/docs/csv-format, retrieved 2026-11-28) says "If you're authenticating with a service account, that service account must have read access on the bucket." The PDF / TIFF page (https://docs.cloud.google.com/vision/docs/pdf, retrieved 2026-11-28) likewise requires the file to be "accessible to the user or service account making the request", so grant the read access to the service account itself.
- HTTP / HTTPS fetching: Google cannot guarantee that the request will be completed (the host may deny it, for example by throttling or DoS prevention, or Google may throttle the site). Best practice: do not depend on externally-hosted images for production applications.
- Responses differ by feature type; the response type is `AnnotateImageResponse` (https://docs.cloud.google.com/vision/docs/reference/rest/v1/images/annotate#AnnotateImageResponse).
- Request authentication details: https://docs.cloud.google.com/vision/docs/auth. The source also links cURL usage, client libraries (https://docs.cloud.google.com/vision/docs/reference/libraries) and base64 encoding instructions (https://docs.cloud.google.com/vision/docs/base64).
- The 10 MB JSON request limit and the 20 MB image limit are in [supported-files.md](./supported-files.md).
- Source: https://docs.cloud.google.com/vision/docs/request (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [features-list.md](./features-list.md)
- [ocr.md](./ocr.md)
- [supported-files.md](./supported-files.md)
- [data-usage.md](./data-usage.md)

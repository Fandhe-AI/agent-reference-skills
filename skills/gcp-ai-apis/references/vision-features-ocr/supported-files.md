---
source: https://docs.cloud.google.com/vision/docs/supported-files
---

# Vision API Supported Image Formats and Sizes

Image formats, recommended dimensions per feature, and file and request size limits for the Vision API.

## Signature / Usage

### Host a large image on Cloud Storage

The source page has no code block; the request below is borrowed from the request-format page. The source advises hosting files larger than the JSON limit on Cloud Storage or the web instead of base64 content.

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

## Options / Props

### Recommended image sizes

| Vision API feature | Recommended size (width x height in pixels) | Notes |
|--------------------|------------------|-------|
| `FACE_DETECTION` | 1600x1200 | Distance between eyes is the most important. |
| `LANDMARK_DETECTION` | 640x480 | - |
| `LOGO_DETECTION` | 640x480 | - |
| `LABEL_DETECTION` | 640x480 | - |
| `TEXT_DETECTION` and `DOCUMENT_TEXT_DETECTION` | 1024x768 | OCR requires more resolution to detect characters. |
| `SAFE_SEARCH_DETECTION` | 640x480 | - |

## Notes

- Supported image types: JPEG, PNG8, PNG24, GIF, Animated GIF (first frame only), BMP, WEBP, RAW, ICO, PDF, TIFF.
- For accurate image detection, use images that are a minimum of 640x480 pixels (about 300,000 pixels).
- For OCR analysis, image size must not exceed 75,000,000 pixels (width x height). If an image exceeds this limit, the Vision API resizes it; otherwise, the Vision API uses the original image.
- Image files sent to the Vision API shouldn't exceed 20 MB. Files exceeding 20 MB generate an error; the Vision API doesn't resize files of this size.
- The Vision API imposes a 10 MB JSON request size limit. Host larger files on Cloud Storage or on the web, rather than passing them as base64-encoded content in the JSON itself.
- Lossy formats (for example JPEG): reducing file size can degrade image quality and Vision API accuracy. To improve latency, reduce file size without reducing image quality.
- Sizes larger than 640x480 may not gain much accuracy while greatly diminishing throughput; smaller sizes can lower accuracy and larger sizes increase processing time and bandwidth without a proportional accuracy gain.
- Snippet taken from https://docs.cloud.google.com/vision/docs/request
- Source: https://docs.cloud.google.com/vision/docs/supported-files (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [request.md](./request.md)
- [ocr.md](./ocr.md)
- [features-list.md](./features-list.md)

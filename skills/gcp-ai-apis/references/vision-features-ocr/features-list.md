---
source: https://docs.cloud.google.com/vision/docs/features-list
---

# Vision API Feature List

The Vision API offers text detection (OCR), document text detection (dense text and handwriting), landmark, logo, label, image properties, object localization, crop hint, web entities and pages, explicit content (SafeSearch) and face detection. Each feature is requested through the `features` list of an `images:annotate` request.

## Signature / Usage

### Request one feature

The source page has no code block; the request below is borrowed from the request-format page.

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

## Options / Props

### Features

| Feature | Description |
|---------|-------------|
| Text detection | Optical character recognition (OCR) for an image; identifies and extracts UTF-8 text in an image. Images: optimized for sparse areas of text within a larger image. Response: a list of words identified with text, bounding boxes, and `textAnnotations`, as well as the structural hierarchy for the OCR detected text (`fullTextAnnotation`): TextAnnotation -> Page -> Block -> Paragraph -> Word -> Symbol. Feature enum value: `TEXT_DETECTION`. |
| Document text detection (dense text / handwriting) | OCR for a file (PDF/TIFF) or dense text image. Files: optimized for document files (PDF/TIFF). Images: optimized for dense areas of text in an image (images that are documents), and images that contain handwriting. Response: the structural hierarchy (`fullTextAnnotation`). Feature enum value: `DOCUMENT_TEXT_DETECTION`. Takes precedence when both `DOCUMENT_TEXT_DETECTION` and `TEXT_DETECTION` are requested. |
| Landmark detection | The name of the landmark, a confidence score and a bounding box in the image for the landmark; coordinates for the detected entity. |
| Logo detection | A textual description of the entity identified, a confidence score, and a bounding polygon for the logo in the file. |
| Label detection | Generalized labels for an image; for each label a textual description, confidence score, and topicality rating. |
| Image properties | Dominant colors in an image; each color is represented in the RGBA color space, has a confidence score, and displays the fraction of pixels occupied by the color \[0, 1\]. |
| Object localization | General label and bounding box annotations for multiple objects recognized in a single image; for each object a textual description, a confidence score, and normalized vertices \[0,1\] for the bounding polygon. |
| Crop hint detection | A bounding polygon for the cropped image, a confidence score, and an importance fraction of this salient region with respect to the original image for each request. Up to 16 image ratio values (width:height) for a single image. |
| Web entities and pages | Web entities, full matching images, partial matching images, pages with matching images, visually similar images, and a best guess label. |
| Explicit content detection (SafeSearch) | Likelihood ratings for `adult`, `spoof`, `medical`, `violence`, and `racy`. |
| Face detection | Faces with bounding polygons, specific facial "landmarks" such as eyes, ears, nose, mouth, etc. with their confidence values, and likelihood ratings for general image properties (underexposed, blurred, headwear present). |

## Notes

- Likelihood ratings for explicit content detection and face detection are expressed as 6 different values: `UNKNOWN`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, or `VERY_LIKELY`.
- Specific individual facial recognition is not supported.
- Text detection and document text detection: each structural component from Page on may further have its own properties such as detected languages and breaks.
- The source gives a feature enum value only for `TEXT_DETECTION` and `DOCUMENT_TEXT_DETECTION`.
- Languages for text detection: the currently supported, mapped and experimental languages listed at https://docs.cloud.google.com/vision/docs/languages.
- For scanned documents the source suggests Document AI (OCR, structured form parsing and entity extraction); the Document AI Toolbox converts Document AI output to the Cloud Vision format. Document AI is covered in this skill under its own references.
- Need customized object detection? The source points to AutoML Vision Object Detection to create a custom machine learning model for a specific image object detection use case. Lifecycle: "| Legacy AutoML Vision | January 23, 2023 | July 31, 2024 |" (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28). Custom model training is covered by `gcp-agent-platform-ml`.
- Deprecated: "| Vision API Celebrity Recognition | September 16, 2024 | September 16, 2025 | This feature is deprecated and will no longer be available on Google Cloud after September 16, 2025. |" The Vision API itself continues (https://docs.cloud.google.com/vision/docs/deprecations, retrieved 2026-11-28).
- Snippet taken from https://docs.cloud.google.com/vision/docs/request
- Deprecated: "The emotion label response for face detection (`FACE_DETECTION`) in the Cloud Vision API is deprecated. Effective October 15, 2026, the `joyLikelihood`, `sorrowLikelihood`, `angerLikelihood`, and `surpriseLikelihood` fields in `FaceAnnotation` return `UNKNOWN` for new projects and projects without recent Face Detection usage. Beginning January 14, 2027, these fields will permanently return `UNKNOWN` for all projects." Source: https://docs.cloud.google.com/vision/docs/release-notes (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/vision/docs/features-list (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [request.md](./request.md)
- [ocr.md](./ocr.md)
- [fulltext-annotations.md](./fulltext-annotations.md)
- [supported-files.md](./supported-files.md)

---
source: https://docs.cloud.google.com/document-ai/docs/file-types
---

# Document AI supported file types

File formats Document AI accepts, with extensions and MIME types, plus scan resolution guidance. File size and page limits are on the Document AI quotas page (content limits).

## Signature / Usage

The MIME type goes in `mimeType` of each document in a request, for example in a batch `gcsDocuments` list.

Snippet taken from https://docs.cloud.google.com/document-ai/docs/send-request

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

## Options / Props

| Name | File Extension(s) | MIME Type |
|------|-------------------|-----------|
| Portable Document Format (PDF) | `.pdf` | `application/pdf` |
| Graphics Interchange Format (GIF) | `.gif` | `image/gif` |
| Tag Image File Format (TIFF) | `.tiff`, `.tif` | `image/tiff` |
| Joint Photographic Experts Group (JPEG) | `.jpg`, `.jpeg` | `image/jpeg` |
| Portable Network Graphics (PNG) | `.png` | `image/png` |
| Bitmap (BMP) | `.bmp` | `image/bmp` |
| WebP | `.webp` | `image/webp` |
| HyperText Markup Language (HTML) | `.html` | `text/html` |
| Microsoft Word Office Open XML (OOXML) | `.docx` | `application/vnd.openxmlformats-officedocument.wordprocessingml.document` |
| Microsoft PowerPoint OOXML | `.pptx` | `application/vnd.openxmlformats-officedocument.presentationml.presentation` |
| Microsoft Excel OOXML | `.xlsx` | `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` |

## Notes

- Some supported file types are in Preview; they are charged when released to General Availability (GA).
- Some image formats are "lossy" (for example JPEG); reducing file sizes for lossy formats may degrade image quality and accuracy.
- Prior JPEG compressions for TIFF are unsupported. The type of JPEG encapsulation is defined by the TIFF version 6.0 specification.
- HTML and OOXML support are only available with layout parser. Custom splitter only supports PDF, TIFF, TIF, and GIF.
- Document scan resolution: for most accurate OCR results, document scans should be a minimum of 200 dpi; 300 dpi and higher generally produce the best results. OCR accuracy is dependent on both the resolution and the minimum font size, along with other factors like document (and if handwritten, handwriting) quality, so testing is recommended. The image quality analysis feature can help evaluate resolution concerns.
- 2k x 3k pixels are required for the US driver's license back side image in order to read the barcode.
- Source inconsistency: this page lists HTML and OOXML (`.docx`, `.pptx`, `.xlsx`) for layout parser, while the layout parser quickstart REST sample says "Layout parser supports `application/pdf` and `text/html`" (https://docs.cloud.google.com/document-ai/docs/layout-parse-quickstart, retrieved 2026-11-28), and the layout parser page also lists XLSM (`application/vnd.ms-excel.sheet.macroenabled.12`) (https://docs.cloud.google.com/document-ai/docs/layout-parse-chunk, retrieved 2026-11-28).
- Source: https://docs.cloud.google.com/document-ai/docs/file-types (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [layout-parse-chunk.md](./layout-parse-chunk.md)
- [send-request.md](./send-request.md)

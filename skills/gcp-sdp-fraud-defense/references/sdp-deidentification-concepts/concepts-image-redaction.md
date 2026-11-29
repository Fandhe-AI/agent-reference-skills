---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-image-redaction
---

# Image inspection and redaction

Using infoType detectors, Sensitive Data Protection inspects a base64-encoded image and detects sensitive data within it. It can return the location of the sensitive data, or redact it by masking it with an opaque rectangle. Inspection and redaction are two distinct operations.

## Signature / Usage

The source page has no code. The block below is borrowed from the text-content inspect example (the `PHONE_NUMBER` detector) on the De-identification concepts page; it is the `content:inspect` method endpoint for text, not an image request.

```text
POST https://dlp.googleapis.com/v2/projects/[PROJECT_ID]/content:inspect?key={YOUR_API_KEY}
```

### Process

- Inspection: send a `content.inspect` request with the base64-encoded image and the inspection configuration; Sensitive Data Protection returns the coordinates and dimensions of regions with sensitive data.
- Redaction: send an `image.redact` request with the base64-encoded image and the image redaction configuration; it returns the redacted base64-encoded image in the same image format as the original. You can configure the color of the redaction boxes in the request.

## Notes

- Results: an inspection returns the detected infoTypes with one or more bounding boxes per finding (`location.contentLocations[].imageLocation.boundingBoxes[]`). Each box is in pixels: `top` and `left` give its upper-left corner, measured from (0,0) at the upper-left corner of the image, and `width` and `height` give its size (`GooglePrivacyDlpV2BoundingBox` in the DLP v2 Discovery document `dlp.v2.json`); each bounding box corresponds to all or part of a finding, and a single instance of sensitive data often uses multiple boxes. If nothing matches, inspection returns an empty, successful HTTP 200 response and redaction returns the base64-encoded image unchanged.
- Image detection features: to recognize text in images (OCR; the detected text is analyzed similarly to a body of text), specify any text-based infoType such as `PERSON_NAME` and `CREDIT_CARD_NUMBER`. For object detection (classify and redact objects such as photo ID cards, persons and license plates), specify object infoTypes (https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference#objects-images). For image safety classification (the entire image is analyzed for categories such as sexually explicit or violent content; redaction based on image safety redacts the entire image), specify image context infoTypes (https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference#image-context).
- Image detection features require scanning in a location that supports image scanning (https://docs.cloud.google.com/sensitive-data-protection/docs/locations#location-specific_limitations).
- Sensitive Data Protection can also inspect multi-page TIFF images; each finding identifies its page (`imageLocation.pageNumber`, "The 0-indexed page number or frame index for multi-page image formats." in `GooglePrivacyDlpV2ImageLocation`; https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-images#inspect-tiff). Supported image types: https://docs.cloud.google.com/sensitive-data-protection/docs/supported-file-types#file_types.
- Image safety classification models are primarily trained and evaluated on real-world images. On AI-generated images the following might not be detected: nuanced or subtle content; context-dependent scenarios such as private settings; non-graphic depictions of sensitive themes. Performance might not match natural images. Test your generative AI use cases and don't rely solely on these classifiers for safety assurances in high-risk generative AI applications.
- Use cases listed in the source: obfuscate sensitive data in scanned documents, sanitize customer support uploads, locate sensitive elements in digital media, prepare visual datasets for machine learning.
- Corrected from the official docs: the source says "Each set of pixel coordinate and dimension values indicates the bottom-left corner and the dimensions of bounding boxes, respectively." In the DLP v2 Discovery document (`dlp.v2.json`, `GooglePrivacyDlpV2BoundingBox`), `top` is "Top coordinate of the bounding box. (0,0) is upper left." and `left` is "Left coordinate of the bounding box. (0,0) is upper left.", so the returned coordinates are the upper-left corner of each box. A mask drawn from them as if they were the bottom-left corner is placed at the wrong height and can leave the sensitive data visible.
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-de-identification
- The borrowed request line puts an API key in the URL query (`?key={YOUR_API_KEY}`) as that source writes it; restrict the key.
- Distance: Vision API image analysis belongs to `gcp-ai-apis`.
- Name: Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-image-redaction (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [concepts-text-redaction.md](./concepts-text-redaction.md)
- [concepts-de-identification.md](./concepts-de-identification.md)

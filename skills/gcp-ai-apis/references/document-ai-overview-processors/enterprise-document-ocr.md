---
source: https://docs.cloud.google.com/document-ai/docs/enterprise-document-ocr
---

# Enterprise Document OCR

Enterprise Document OCR detects and extracts text and layout information from PDFs and images, with configurable features (image-quality score, language hints, symbol detection, native PDF parsing, page ranges) and optional add-ons (Math OCR, checkbox extraction, font-style detection). OCR configurations are set in `ProcessOptions.ocrConfig` of a `ProcessDocumentRequest` or `BatchProcessDocumentsRequest`.

## Signature / Usage

### Image-quality analysis

Enable with `ProcessOptions.ocrConfig.enableImageQualityScores` set to `true`. This adds latency comparable to OCR processing to the process call. The quality score is in `[0, 1]`, where `1` means perfect quality; if it is lower than `0.5`, a list of negative quality reasons (sorted by likelihood) is also returned, and likelihood greater than `0.5` is considered a positive detection. Defect types: `quality/defect_blurry`, `quality/defect_noisy`, `quality/defect_dark`, `quality/defect_faint`, `quality/defect_text_too_small`, `quality/defect_document_cutoff`, `quality/defect_text_cutoff`, `quality/defect_glare`. Results appear in `Document.pages[].imageQualityScores[]`.

```json
{
  "rawDocument": {
    "mimeType": "MIME_TYPE",
    "content": "IMAGE_CONTENT"
  },
  "processOptions": {
    "ocrConfig": {
      "enableImageQualityScores": true
    }
  }
}
```

### Language hints

Set `ProcessOptions.ocrConfig.hints[].languageHints[]` to a list of BCP-47 language codes; OCR then optimizes for the selected language instead of an inferred language.

```json
{
  "rawDocument": {
    "mimeType": "MIME_TYPE",
    "content": "IMAGE_CONTENT"
  },
  "processOptions": {
    "ocrConfig": {
      "hints": {
        "languageHints": ["en", "es"]
      }
    }
  }
}
```

### Other configurations

The input JSON has the same shape as above, with only the `ocrConfig` field changed:

- Symbol detection: `ocrConfig.enableSymbol` = `true` (populates `Document.pages[].symbols[]`).
- Built-in PDF parsing: `ocrConfig.enableNativePdfParsing` = `true`. If there is digital text, the built-in digital PDF model is used; non-digital text uses the optical OCR model; both text results are merged.
- Character-in-the-box detection is enabled by default; disable it with `ocrConfig.disableCharacterBoxesDetection` = `true` if you see OCR quality issues with characters inside boxes (processor versions 2.0 and later only).
- Legacy layout: `ocrConfig.advancedOcrOptions` = `["legacy_layout"]`, a heuristics layout-detection algorithm that serves as an alternative to the current ML-based algorithm (not the recommended configuration). It might change the text ordering in `Document.text`.

### Specify a page range (online processing only; pages are 1-indexed)

Process only the second and fifth page:

```json
{
  "individualPageSelector": {"pages": [2, 5]}
}
```

Process only the first three pages:

```json
{
  "fromStart": 3
}
```

Process only the last four pages:

```json
{
  "fromEnd": 4
}
```

### OCR add-ons

Each add-on is enabled with a boolean under `ocrConfig.premiumFeatures`:

```json
{
  "rawDocument": {
    "mimeType": "MIME_TYPE",
    "content": "IMAGE_CONTENT"
  },
  "processOptions": {
    "ocrConfig": {
        "premiumFeatures": {
          "enableMathOcr": true
        }
    }
  }
}
```

- Math OCR: `enableMathOcr` (shown above). Output in `Document.pages[].visualElements[]` with `"type": "math_formula"` (LaTeX along with bounding box coordinates).
- Selection mark extraction: `enableSelectionMarkDetection`. Output in `Document.pages[].visualElements[]` with `"type": "unfilled_checkbox"` or `"type": "filled_checkbox"`.
- Font-style detection: `computeStyleInfo`. Output in `Document.pages[].tokens[].styleInfo` (type `StyleInfo`). Attributes detected at the token (word) level: handwriting detection, font style, font size, font type, font color, font weight, letter spacing, bold, italic, underlined, text color (RGBa), background color (RGBa).
- Math OCR and selection mark detection are mutually exclusive add-ons. They can't be enabled at the same time.

### REST request with all configurations

Request URL (online processing):

```text
POST https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/processorVersions/PROCESSOR_VERSION:process
```

Request body template. The source writes boolean, list and page-number placeholders without quotes (for example `skipHumanReview`, `ENABLE_NATIVE_PDF_PARSING`, `INDIVIDUAL_PAGES`), so the template is shown as `text`; replace them with JSON values before sending.

Adapted (not in the official docs): added the missing colon after `"individualPageSelector"` and removed the trailing comma after `"enableMathOcr": ENABLE_MATH_OCR`.

```text
{
  "skipHumanReview": skipHumanReview,
  "rawDocument": {
    "mimeType": "MIME_TYPE",
    "content": "IMAGE_CONTENT"
  },
  "fieldMask": "FIELD_MASK",
  "processOptions": {
    "ocrConfig": {
      "enableNativePdfParsing": ENABLE_NATIVE_PDF_PARSING,
      "enableImageQualityScores": ENABLE_IMAGE_QUALITY_SCORES,
      "enableSymbol": ENABLE_SYMBOL,
      "disableCharacterBoxesDetection": DISABLE_CHARACTER_BOXES_DETECTION,
      "hints": {
        "languageHints": [
          "LANGUAGE_HINTS"
        ]
      },
      "advancedOcrOptions": ["ADVANCED_OCR_OPTIONS"],
      "premiumFeatures": {
        "enableSelectionMarkDetection": ENABLE_SELECTION_MARK_DETECTION,
        "computeStyleInfo": COMPUTE_STYLE_INFO,
        "enableMathOcr": ENABLE_MATH_OCR
      }
    },
    "individualPageSelector": {
      "pages": [INDIVIDUAL_PAGES]
    }
  }
}
```

Save the body as `request.json`, then:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/processorVersions/PROCESSOR_VERSION:process"
```

If the request is successful, the server returns a `200 OK` HTTP status code and the response in JSON format; the response body contains a `Document`.

## Options / Props

### Choosing the best OCR

| Solution | Product | Description | Use case |
|---|---|---|---|
| Document AI | Enterprise Document OCR | Specialized model for document use cases. Advanced features include image-quality score, language hints, and rotation correction. | Recommended when extracting text from documents. Use cases include PDFs, scanned documents as images, or Microsoft DocX files. |
| Document AI | OCR add ons | Premium features for specific requirements. Only compatible with Enterprise Document OCR version 2.0 and later. | Need to detect and recognize math formulas, receive font-style information, or enable checkbox extraction. |
| Cloud Vision API | Text detection | Globally available REST API based on Google Cloud standard OCR model. Default quota of 1,800 requests per minute. | General text-extraction use cases that require low latency and high capacity. |
| Cloud Vision | OCR Google Distributed Cloud (Deprecated) | Google Cloud Marketplace application that can be deployed as a container to any GKE cluster using GKE Enterprise. | To meet data residency or compliance requirements. |

### Layout attributes

| Printed text | Handwriting | Paragraph | Block | Line | Word | Symbol-level | Page number |
|---|---|---|---|---|---|---|---|
| Default | Default | Default | Default | Default | Default | Configurable | Default |

### Processor versions

| Version ID | Release channel | Description |
|---|---|---|
| `pretrained-ocr-v1.2-2022-11-10` | Stable | Frozen model version of v1.0: Model files, configurations, and binaries of a version snapshot frozen in a container image for up to 18 months. |
| `pretrained-ocr-v2.0-2023-06-02` | Stable | Production-ready model specialized for document use cases. Includes access to all OCR add-ons. |
| `pretrained-ocr-v2.1-2024-08-07` | Stable | The main areas of improvement for v2.1 are: better printed text recognition, more precise checkbox detection and more accurate reading order. |
| `pretrained-ocr-v2.1.1-2025-01-31` | Release candidate | v2.1.1 is similar to V2.1, and is available in all regions except: `US`, `EU`, and `asia-southeast1`. |

## Notes

- Source: https://docs.cloud.google.com/document-ai/docs/enterprise-document-ocr (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the REST request body template wrote `"individualPageSelector" {` (no colon) and ended the `premiumFeatures` object with `"enableMathOcr": ENABLE_MATH_OCR,` (trailing comma).
- Request placeholders: `LOCATION` is the processor's location, for example `us` (United States) or `eu` (European Union); `PROCESSOR_VERSION` is `pretrained-TYPE-vX.X-YYYY-MM-DD`, `stable` or `rc`; `skipHumanReview` is a boolean to disable human review (supported by Human-in-the-Loop processors only; `true` skips human review, `false` enables it (default)); `MIME_TYPE` is a valid MIME type; `IMAGE_CONTENT` is the base64 encoding of the binary data (can also be given in `inlineDocument`); `FIELD_MASK` is a comma-separated list of fully qualified field names, for example `text,entities,pages.pageNumber`; `ENABLE_NATIVE_PDF_PARSING`, `ENABLE_IMAGE_QUALITY_SCORES`, `ENABLE_SYMBOL`, `DISABLE_CHARACTER_BOXES_DETECTION`, `ENABLE_SELECTION_MARK_DETECTION`, `COMPUTE_STYLE_INFO` and `ENABLE_MATH_OCR` are booleans; `LANGUAGE_HINTS` is a list of BCP-47 codes; `ADVANCED_OCR_OPTIONS` currently accepts `legacy_layout`; `INDIVIDUAL_PAGES` is a list of individual pages (alternatively `fromStart` or `fromEnd`).
- Add-ons are available for the Stable `pretrained-ocr-v2.0-2023-06-02` and `pretrained-ocr-v2.1-2024-08-07` versions and the Release Candidate `pretrained-ocr-v2.1.1-2025-01-31` version.
- Advanced versioning is in Preview. If strict consistency is required, use a frozen model version to pin behavior to a legacy OCR model for up to 18 months.
- Supported file formats: PDF, GIF, TIFF, JPEG, PNG, BMP, and WebP. DocX files are supported up to 15 pages in sync and 30 pages in async; DocX support is in private preview (to request access, contact your Google account team; for a quota increase request follow the steps to request a quota adjustment).
- Image-quality limitations: it can return false positive detections with digital documents with no defects (best used on scanned or photographed documents); glare defects are local and might not hinder overall document readability.
- The page-range feature is supported for online (synchronous) requests only; each `Document.pages[].pageNumber` corresponds to the pages specified in the request.
- Known discrepancies between the Vision AI API response and the Document AI response and the Document AI Toolbox converter: the Vision AI API populates only `vertices` for image requests and only `normalized_vertices` for PDF requests (Document AI and the converter populate both); the Vision AI API populates `detected_break` in the last symbol of the word (Document AI and the converter populate it in the word and the last symbol of the word); the Vision AI API always populates symbols fields, Document AI does not by default (set `enable_symbol`).
- Omitted: the output samples (image-quality scores, Math OCR, checkbox and font-style outputs; the image-quality output is on the output page), the input JSON for each single configuration and add-on, the PowerShell variant, and the Python sample (the twin replaced identifiers in that code with documentation URLs).
- Cloud Vision text detection and the deprecated OCR on-prem are covered by the Vision API pages of this skill (`gcp-ai-apis`).

## Related

- [processors-list.md](./processors-list.md)
- [output.md](./output.md)
- [form-parser.md](./form-parser.md)
- [deprecation.md](./deprecation.md)

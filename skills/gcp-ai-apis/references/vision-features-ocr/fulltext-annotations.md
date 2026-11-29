---
source: https://docs.cloud.google.com/vision/docs/fulltext-annotations
---

# Vision API Full Text Annotations (Document Text OCR)

A tutorial that sends a `DOCUMENT_TEXT_DETECTION` request with the Python client library and walks the `fullTextAnnotation` response (Pages -> Blocks -> Paragraphs -> Words -> Symbols) to draw bounding boxes on the input image.

## Signature / Usage

### Collect bounds from `fullTextAnnotation`

The source's "A closer look at the code" section shows `get_document_bounds` on its own. It is part of the complete code listing: `FeatureType` (an `Enum` with `PAGE`, `BLOCK`, `PARA`, `WORD`, `SYMBOL`), `draw_boxes`, `render_doc_text` and the `__main__` block are defined in that listing on the source page and are left out here.

```python
def get_document_bounds(image_file, feature):
    """Finds the document bounds given an image and feature type.

    Args:
        image_file: path to the image file.
        feature: feature type to detect.

    Returns:
        List of coordinates for the corresponding feature type.
    """
    client = vision.ImageAnnotatorClient()

    bounds = []

    with open(image_file, "rb") as image_file:
        content = image_file.read()

    image = vision.Image(content=content)

    response = client.document_text_detection(image=image)
    document = response.full_text_annotation

    # Collect specified feature bounds by enumerating all document features
    for page in document.pages:
        for block in page.blocks:
            for paragraph in block.paragraphs:
                for word in paragraph.words:
                    for symbol in word.symbols:
                        if feature == FeatureType.SYMBOL:
                            bounds.append(symbol.bounding_box)

                    if feature == FeatureType.WORD:
                        bounds.append(word.bounding_box)

                if feature == FeatureType.PARA:
                    bounds.append(paragraph.bounding_box)

            if feature == FeatureType.BLOCK:
                bounds.append(block.bounding_box)

    # The list `bounds` contains the coordinates of the bounding boxes.
    return bounds

```

### Imports and run

The imports of the complete listing, and the command that runs it as `doctext.py`:

```python
import argparse
from enum import Enum

from google.cloud import vision
from PIL import Image, ImageDraw
```

Adapted (not in the official docs): the source starts the command with a `$ ` shell prompt, which a shell would run as a command named `$`; the prompt is removed.

```bash
python doctext.py receipt.jpg -out_file out.jpg
```

## Notes

- `fullTextAnnotation` is a structured hierarchical response for the UTF-8 text extracted from the image, organized as Pages -> Blocks -> Paragraphs -> Words -> Symbols:
  - `Page`: a collection of blocks, plus meta-information about the page: sizes, resolutions (X resolution and Y resolution may differ).
  - `Block`: one "logical" element of the page, for example an area covered by text, or a picture or separator between columns. The text and table blocks contain the main information needed to extract the text.
  - `Paragraph`: a structural unit of text representing an ordered sequence of words. By default, words are considered to be separated by word breaks.
  - `Word`: the smallest unit of text, represented as an array of Symbols.
  - `Symbol`: a character or a punctuation mark.
- Both `TEXT_DETECTION` and `DOCUMENT_TEXT_DETECTION` return `fullTextAnnotation`, but "there is no input character limit on the premium `DOCUMENT_TEXT_DETECTION` feature". If both are specified in a request, `DOCUMENT_TEXT_DETECTION` takes precedence.
- The previous `textAnnotations` OCR output continues to be supported and is available in the JSON response as `textAnnotations`.
- Corrected from the official docs: the source says "The `fullTextAnnotation` also can provide URLs to Web images that partially or fully match the image in the request." The Discovery document (`vision.v1.json`, schema `TextAnnotation`) gives `fullTextAnnotation` only the fields `pages` ("List of pages detected by OCR.") and `text` ("UTF-8 text detected on the pages."). URLs of matching Web images are returned by the `WEB_DETECTION` feature in `webDetection.fullMatchingImages` and `webDetection.partialMatchingImages` (schema `WebDetection`), so request `WEB_DETECTION` as well when you need them.
- Prerequisites: set up a Vision API project in the Google Cloud console; set up your environment for Application Default Credentials; install Python, pip, the Google Cloud Client Library and the Python Imaging Library (Pillow).
- Authentication: the tutorial says the simplest way to obtain credentials within an application is Application Default Credentials (ADC); by default the Cloud Client Libraries attempt to obtain credentials from the `GOOGLE_APPLICATION_CREDENTIALS` environment variable, which should point to your service account's JSON key file.
- Source inconsistency: the tutorial text lists `io` among the imports and mentions a `types` module, but the code imports neither (it uses `argparse`, `enum`, `vision`, `PIL`).
- For scanned documents the source suggests Document AI (OCR, structured form parsing, entity extraction) and the Document AI Toolbox to convert Document AI output to the Cloud Vision format; Document AI is covered elsewhere in this skill.
- The complete code listing (`FeatureType`, `draw_boxes`, `render_doc_text` and the `__main__` block) is on the source page and omitted here; it outlines blocks in blue, paragraphs in red and words in yellow.
- Corrected from the official docs: the run command is written `$ python doctext.py receipt.jpg -out_file out.jpg` (in a `sh` block) with a leading shell prompt.
- Source: https://docs.cloud.google.com/vision/docs/fulltext-annotations (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [ocr.md](./ocr.md)
- [features-list.md](./features-list.md)
- [request.md](./request.md)

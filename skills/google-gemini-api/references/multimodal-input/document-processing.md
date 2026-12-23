---
source: https://ai.google.dev/gemini-api/docs/document-processing
---

# Document understanding

Gemini models process PDFs, Microsoft Office files, and OpenDocument files to analyze, summarize, and extract information: text, images, diagrams, charts and tables across up to 1,000 PDF pages or up to 2,000 Office and OpenDocument pages or slides, and spreadsheet values, formulas and rendered charts across worksheets. Documents are passed as content items of type `document`.

## Signature / Usage

Inline PDF data (Python):

```python
from google import genai
import base64

client = genai.Client()

with open('path/to/document.pdf', 'rb') as f:
    pdf_bytes = f.read()

interaction = client.interactions.create(
    model="gemini-helium",
    input=[
        {
            "type": "document",
            "data": base64.b64encode(pdf_bytes).decode('utf-8'),
            "mime_type": "application/pdf"
        },
        {"type": "text", "text": "Summarize this document"}
    ]
)

print(interaction.output_text)
```

Inline PDF data (JavaScript):

```javascript
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const ai = new GoogleGenAI({});

async function main() {
    const pdfData = fs.readFileSync("path/to/document.pdf", {
        encoding: "base64"
    });

    const interaction = await ai.interactions.create({
        model: "gemini-helium",
        input: [
            { type: "text", text: "Summarize this document" },
            {
                type: "document",
                data: pdfData,
                mime_type: "application/pdf"
            }
        ]
    });
    console.log(interaction.output_text);
}

main();
```

Inline PDF data (REST).

Adapted (not in the official docs): the request body is built with `jq --rawfile` and sent from a file.

```bash
PDF_PATH="path/to/document.pdf"

base64 < "${PDF_PATH}" | tr -d '\n' > pdf.b64

jq -n --rawfile data pdf.b64 '{
  model: "gemini-helium",
  input: [
    {type: "document", data: $data, mime_type: "application/pdf"},
    {type: "text", text: "Summarize this document"}
  ]
}' > request.json

curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: ${GEMINI_API_KEY}" \
  -H 'Content-Type: application/json' \
  --data-binary @request.json
```

Upload a local document (Python):

Adapted (not in the official docs): waits until the uploaded file is `ACTIVE`.

```python
import time
from google import genai

client = genai.Client()

uploaded_file = client.files.upload(file="file.pdf")

while uploaded_file.state.name == "PROCESSING":
    time.sleep(2)
    uploaded_file = client.files.get(name=uploaded_file.name)

if uploaded_file.state.name != "ACTIVE":
    raise RuntimeError(f"File processing failed: {uploaded_file.state.name}")

interaction = client.interactions.create(
    model="gemini-helium",
    input=[
        {"type": "document", "uri": uploaded_file.uri, "mime_type": uploaded_file.mime_type},
        {"type": "text", "text": "Summarize this document"}
    ]
)
print(interaction.output_text)
```

Large PDF from a URL via the Files API (Python):

```python
from google import genai
import io
import httpx
import time

client = genai.Client()

long_context_pdf_path = "https://arxiv.org/pdf/2312.11805"

doc_io = io.BytesIO(httpx.get(long_context_pdf_path).content)

sample_doc = client.files.upload(
  file=doc_io,
  config=dict(
    mime_type='application/pdf')
)

while sample_doc.state.name == "PROCESSING":
    print("Processing document...")
    time.sleep(5)
    sample_doc = client.files.get(name=sample_doc.name)

if sample_doc.state.name != "ACTIVE":
    raise Exception(f"File processing failed: {sample_doc.state.name}")

prompt = "Summarize this document"

interaction = client.interactions.create(
    model="gemini-helium",
    input=[
        {"type": "document", "uri": sample_doc.uri, "mime_type": sample_doc.mime_type},
        {"type": "text", "text": prompt}
    ]
)
print(interaction.output_text)
```

Multiple PDFs in one request (Python):

Adapted (not in the official docs): waits until both uploaded files are `ACTIVE`.

```python
from google import genai
import io
import httpx
import time

client = genai.Client()

doc_url_1 = "https://arxiv.org/pdf/2312.11805"
doc_url_2 = "https://arxiv.org/pdf/2403.05530"

doc_data_1 = io.BytesIO(httpx.get(doc_url_1).content)
doc_data_2 = io.BytesIO(httpx.get(doc_url_2).content)

sample_pdf_1 = client.files.upload(
  file=doc_data_1,
  config=dict(mime_type='application/pdf')
)
sample_pdf_2 = client.files.upload(
  file=doc_data_2,
  config=dict(mime_type='application/pdf')
)


def wait_until_active(file):
    while file.state.name == "PROCESSING":
        time.sleep(2)
        file = client.files.get(name=file.name)
    if file.state.name != "ACTIVE":
        raise RuntimeError(f"File processing failed: {file.state.name}")
    return file


sample_pdf_1 = wait_until_active(sample_pdf_1)
sample_pdf_2 = wait_until_active(sample_pdf_2)

prompt = "What is the difference between each of the main benchmarks between these two papers? Output these in a table."

interaction = client.interactions.create(
    model="gemini-helium",
    input=[
        {"type": "document", "uri": sample_pdf_1.uri, "mime_type": sample_pdf_1.mime_type},
        {"type": "document", "uri": sample_pdf_2.uri, "mime_type": sample_pdf_2.mime_type},
        {"type": "text", "text": prompt}
    ]
)

print(interaction.output_text)
```

Verify the stored file (`files.get`; Python):

```python
from google import genai

client = genai.Client()

file = client.files.upload(file='example.pdf')

file_info = client.files.get(name=file.name)
print(file_info.model_dump_json(indent=4))
```

Slice pages and select content layers (Python):

Adapted (not in the official docs): waits until the uploaded file is `ACTIVE`.

```python
import time
from google import genai

client = genai.Client()

uploaded_doc = client.files.upload(file="quarterly_report.pdf")

while uploaded_doc.state.name == "PROCESSING":
    time.sleep(2)
    uploaded_doc = client.files.get(name=uploaded_doc.name)

if uploaded_doc.state.name != "ACTIVE":
    raise RuntimeError(f"File processing failed: {uploaded_doc.state.name}")

interaction = client.interactions.create(
    model="gemini-helium",
    input=[
        {
            "type": "document",
            "uri": uploaded_doc.uri,
            "mime_type": "application/pdf",
            "resolution": "high",
            "processing": {
                "type": "static",
                "page_options": {
                    "start_page": 3,
                    "end_page": 7,
                    "content_layers": ["page_image"],
                },
            },
        },
        {
            "type": "text",
            "text": "Summarize the revenue bridge chart and footnotes on pages 3 through 7.",
        },
    ],
)

print(interaction.output_text)
```

Select a spreadsheet tab, cell range, and layers (Python):

Adapted (not in the official docs): waits until the uploaded file is `ACTIVE`.

```python
import time
from google import genai

client = genai.Client()

workbook = client.files.upload(file="financial_model.xlsx")

while workbook.state.name == "PROCESSING":
    time.sleep(2)
    workbook = client.files.get(name=workbook.name)

if workbook.state.name != "ACTIVE":
    raise RuntimeError(f"File processing failed: {workbook.state.name}")

interaction = client.interactions.create(
    model="gemini-helium",
    input=[
        {
            "type": "document",
            "uri": workbook.uri,
            "mime_type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            "resolution": "high",
            "processing": {
                "type": "static",
                "spreadsheet_options": {
                    "sheet_index": 2,
                    "visible_cells": "A1:H50",
                    "content_layers": ["data", "formulas", "visual"],
                },
            },
        },
        {
            "type": "text",
            "text": "Audit the EBITDA formulas and chart in Sheet 2 (A1:H50).",
        },
    ],
)

print(interaction.output_text)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `type` | `"document"` | Document content item |
| `data` | string | Base64 document bytes (inline; up to 50 MB per file) |
| `uri` | string | Files API file URI |
| `mime_type` | string | `application/pdf`, or an Office / OpenDocument MIME type (see below); plain-text formats (TXT, Markdown, HTML, XML) are extracted as text only |
| `resolution` | string | `low` (~280 tokens/page), `medium` (default, ~560 tokens/page), or `high` (~1,120 tokens/page); for spreadsheets it applies when the `visual` layer is included |
| `processing` | object | `{"type": "static", "page_options": {...}}` for PDFs, documents and presentations, or `{"type": "static", "spreadsheet_options": {...}}` for spreadsheets. Supported on Gemini 3 and Gemini 4 models, in user inputs and tool results |

`processing.page_options` (all fields optional):

| Option | Description |
| --- | --- |
| `start_page` | First page to include (1-indexed, inclusive). Defaults to 1 when you set `end_page`. Values of 0 or less return an invalid argument error; values past the end of the file return an empty slice. |
| `end_page` | Last page to include (1-indexed, inclusive). Defaults to the last page when you set `start_page`, and clamps to the end of the file if higher. Must be at least `start_page`. |
| `content_layers` | `page_image` for rendered page images, `page_text` for extracted text, or both. Defaults to `["page_image"]` when `processing` is set, and on Gemini Helium even when `processing` is omitted. `["page_text"]` alone omits rendered page images. |

`processing.spreadsheet_options` (all fields optional):

| Option | Description |
| --- | --- |
| `sheet_index` | Worksheet position in tab order (1-indexed). Omit to include all sheets, up to 50,000 cells per sheet. Values of 0 or less, or above the sheet count, return an invalid argument error. |
| `visible_cells` | Cell or range in A1 notation, such as A1:G40 or B5. Crops all selected layers to that region. |
| `content_layers` | `data` for evaluated values, `formulas` for raw formulas, and `visual` for a rendered snapshot of charts and layout. Defaults to `data` and `formulas`. |

### Office and OpenDocument files

Pass Microsoft Office and OpenDocument files the same way as PDFs (inline or with the Files API) using a `document` content block and one of these MIME types:

| File type | Extension | MIME type |
| --- | --- | --- |
| Documents | `.docx` | `application/vnd.openxmlformats-officedocument.wordprocessingml.document` |
|  | `.doc` | `application/msword` |
|  | `.dotx` | `application/vnd.openxmlformats-officedocument.wordprocessingml.template` |
|  | `.odt` | `application/vnd.oasis.opendocument.text` |
| Presentations | `.pptx` | `application/vnd.openxmlformats-officedocument.presentationml.presentation` |
|  | `.ppt` | `application/vnd.ms-powerpoint` |
|  | `.odp` | `application/vnd.oasis.opendocument.presentation` |
| Spreadsheets | `.xlsx` | `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` |
|  | `.xls` | `application/vnd.ms-excel` |
|  | `.ods` | `application/vnd.oasis.opendocument.spreadsheet` |

When `processing` options are omitted, Gemini ingests the full file using these defaults:

| Extensions | Gemini 4+ | Gemini 3 & 2.5 |
| :--- | :--- | :--- |
| `.docx`, `.dotx`, `.odt`, `.pptx` | Page/slide images (medium res, ~560 tokens/page) | Extracted text (+ embedded images) |
| `.doc`, `.ppt`, `.odp` | Page/slide images (medium res, ~560 tokens/page) | Page/slide images |
| `.xlsx`, `.xls` | All sheets: values, formulas, sheet names | All sheets as CSV (values only) |
| `.ods` | All sheets: values, formulas, sheet names | All sheets: values, formulas, sheet names |

Tools can also return these files or sliced selections in a function response. Existing file size and page limits apply to the whole file.

Adapted (not in the official docs): waits until the uploaded file is `ACTIVE`.

```python
import time
from google import genai

client = genai.Client()

deck = client.files.upload(
    file="quarterly_review.pptx",
    config={
        "mime_type": "application/vnd.openxmlformats-officedocument.presentationml.presentation"
    },
)

while deck.state.name == "PROCESSING":
    time.sleep(2)
    deck = client.files.get(name=deck.name)

if deck.state.name != "ACTIVE":
    raise RuntimeError(f"File processing failed: {deck.state.name}")

interaction = client.interactions.create(
    model="gemini-helium",
    input=[
        {"type": "document", "uri": deck.uri, "mime_type": deck.mime_type},
        {"type": "text", "text": "Summarize the key takeaways from each slide."},
    ],
)

print(interaction.output_text)
```

## Notes

- Inline vs Files API: inline suits smaller documents and temporary processing; use the Files API for larger documents referenced across multi-turn interactions to improve latency and reduce bandwidth. "The Files API is available at no cost in all regions where the Gemini API is available. Uploaded files are stored for 48 hours."
- A file uploaded with the Files API starts in the `PROCESSING` state. Wait for `ACTIVE` before referencing it in a model request.
- `files.get` metadata: only the `name` (and by extension, the `uri`) are unique.
- Limits: up to 50 MB per file, 1,000 pages per PDF, or 2,000 pages or slides per Office or OpenDocument file, for both inline data and Files API uploads, and for the full uploaded file even when slicing. Spreadsheets: up to 50,000 cells per sheet.
- Rendering: PDF and Office pages are rendered to 2-megapixel images (288 DPI) while preserving aspect ratio. Input pixel dimensions do not change token cost; use `resolution` to control token budget and detail.
- Page image tokens: Gemini 4 and Gemini 3 models use about 280 (`low`), 560 (`medium`, default) or 1,120 (`high`) tokens per page. Gemini 2.5 models use a flat 258 tokens per page.
- Embedded PDF text when `processing` is omitted: Gemini 3 and Gemini 2.5 models extract it alongside page images at no extra token charge. `gemini-4-carbon`, `gemini-4-neon` and `gemini-4-hydrogen` send and bill both page images and extracted text; set `content_layers` to `["page_image"]` to send and bill images only. `gemini-helium` sends page images only; set `["page_image", "page_text"]` to include the text. Explicitly requesting `page_text` bills the extracted text tokens.
- Sliced billing: with `processing` options, Gemini counts and bills only the selected pages, sheets, and content layers. The model also receives total page counts and worksheet names so it can ask for follow-up ranges.
- For large documents or slide decks, scan with `page_text` first, then request `page_image` at `high` resolution only for pages with charts or dense layouts.
- Multiple documents can be sent in one request as long as the combined files and prompt fit within the model's context window.
- Best practices: rotate pages to the correct orientation; avoid blurry scans or low-contrast pages; when sending a single page, place the text prompt after the document.
- Adapted: the upload examples marked above wait for the `ACTIVE` state and raise otherwise; the official versions call the model right after the upload.
- Adapted: the source REST sample inlines the base64 PDF in a single `-d` argument with unquoted variables; this page builds the body with `jq --rawfile` and sends it with `--data-binary @request.json` to avoid the shell argument length limit.
- The pricing page says PDF page tokens appear under the `DOCUMENT` modality in `promptTokensDetails`, while the source page says page image tokens appear under the `image` modality in `usage.input_tokens_by_modality`; the source pages disagree.
- Page also has Java, Go, C# and CLI examples; not reproduced here.
- API availability: Interactions API.
- Source: https://aistudio.google.com/docs/document-processing (fetched 2026-12-23).

## Related

- [files-api](./files-api.md)
- [file-input-methods](./file-input-methods.md)
- [media-resolution](./media-resolution.md)
- [long-context](./long-context.md)

---
source: https://docs.cloud.google.com/document-ai/docs/output
---

# Document AI Processor Output Samples

Sample documents in a variety of structures and the raw outputs from the Document AI API in the `Document` format, per processor and processor version. The fields returned in the response can be limited by using a `FieldMask` when making a processing request.

## Signature / Usage

### Read the quality score from an OCR output

Snippet taken from https://docs.cloud.google.com/document-ai/docs/enterprise-document-ocr (`Document.pages[].imageQualityScores` in an Enterprise Document OCR response when image-quality analysis is enabled):

```json
{
  "pages": [
    {
      "imageQualityScores": {
        "qualityScore": 0.7811847,
        "detectedDefects": [
          {
            "type": "quality/defect_document_cutoff",
            "confidence": 1.0
          },
          {
            "type": "quality/defect_glare",
            "confidence": 0.97849524
          },
          {
            "type": "quality/defect_text_cutoff",
            "confidence": 0.5
          }
        ]
      }
    }
  ]
}
```

## Options / Props

| Processor | Category / Solution type | Sample input file | Versions with sample output |
|-----------|--------------------------|-------------------|-----------------------------|
| Enterprise Document OCR | Digitize / General | `OCR_PROCESSOR/Winnie_the_Pooh_3_Pages.pdf` | `pretrained-ocr-v1.2-2022-11-10`; `pretrained-ocr-v2.0-2023-06-02` (plus checkbox extraction, font detection and Math OCR outputs); `pretrained-ocr-v2.1-2024-08-07` (plus premium output); `pretrained-ocr-v2.1.1-2025-01-31` (plus premium output) |
| Custom Extractor | Extract / Custom | `CUSTOM_EXTRACTION_PROCESSOR/us_008.pdf` | `pretrained-foundation-model-v1.5-2025-05-05`, `pretrained-foundation-model-v1.5-pro-2025-06-20`, `pretrained-foundation-model-v1.5.1-2025-08-07`, `pretrained-foundation-model-v1.6-pro-2025-12-01`, `pretrained-foundation-model-v1.6-2026-01-13`, `pretrained-foundation-model-v3.1-lite-2026-07-15`, `pretrained-foundation-model-v3.1-lite-2026-10-08`, `pretrained-foundation-model-v3.5-2026-05-26` |
| Form Parser | Extract / General | `FORM_PARSER_PROCESSOR/intake-form.pdf` | `pretrained-form-parser-v1.0-2020-09-23`, `pretrained-form-parser-v2.0-2022-11-10`, `pretrained-form-parser-v2.1-2023-06-26` |
| Layout Parser | Extract / General | `LAYOUT_PARSER_PROCESSOR/Winnie_the_Pooh.pdf` | `pretrained-layout-parser-v1.0-2024-06-03` |
| Custom Classifier | Classify / Custom | `CUSTOM_CLASSIFICATION_PROCESSOR/computer_vision_12.pdf` | `pretrained-classifier-v1.5-2025-08-05`, `pretrained-classifier-v1.6-2026-03-09`, `pretrained-classifier-v1.6-pro-2026-03-09` |
| Custom Splitter | Classify / Custom | `CUSTOM_SPLITTING_PROCESSOR/inference_cds.pdf` | `pretrained-splitter-v1.5-2025-07-14`, `pretrained-splitter-v1.6-2026-03-09`, `pretrained-splitter-v1.6-pro-2026-03-09` |
| Bank Statement Parser | Pretrained / Lending | `BANK_STATEMENT_PROCESSOR/lending_bankstatement.pdf` | `pretrained-bankstatement-v1.0-2021-08-08`, `pretrained-bankstatement-v1.1-2021-08-13`, `pretrained-bankstatement-v2.0-2021-12-10`, `pretrained-bankstatement-v3.0-2022-05-16`, `pretrained-bankstatement-v4.0-2023-07-31`, `pretrained-bankstatement-v5.0-2023-12-06` |
| W2 Parser | Pretrained / Lending | `FORM_W2_PROCESSOR/2020FormW-2.pdf` | `pretrained-w2-v1.0-2020-10-01`, `pretrained-w2-v1.1-2022-01-27`, `pretrained-w2-v1.2-2022-01-28`, `pretrained-w2-v2.0-2022-03-30`, `pretrained-w2-v2.1-2022-06-08` |
| Identity Document Proofing Parser | Pretrained / Identity | `ID_PROOFING_PROCESSOR/identity_fraud_two_pages_id.pdf` | `pretrained-id-proofing-v1.0-2022-10-03`, `pretrained-id-proofing-v1.1-2023-05-18`, `pretrained-id-proofing-v1.2-2023-10-04` |
| US Driver License Parser | Pretrained / Identity | `US_DRIVER_LICENSE_PROCESSOR/dl3.pdf` | `pretrained-us-driver-license-v1.0-2021-06-14` |
| Expense Parser | Pretrained / Procurement | `EXPENSE_PROCESSOR/office-depot-redacted.pdf` | `pretrained-expense-v1.1-2021-04-09`, `pretrained-expense-v1.3.2-2024-09-11`, `pretrained-expense-v1.4-2022-11-18`, `pretrained-expense-v1.4.2-2024-09-12` |
| Invoice Parser | Pretrained / Procurement | `INVOICE_PROCESSOR/google_invoice.pdf` | `pretrained-invoice-v1.1-2021-04-09`, `pretrained-invoice-v1.2-2022-02-18`, `pretrained-invoice-v1.3-2022-07-15`, `pretrained-invoice-v1.4-2022-10-21`, `pretrained-invoice-v1.5-2023-09-15`, `pretrained-invoice-v2.0-2023-12-06` |

## Notes

- Source: https://docs.cloud.google.com/document-ai/docs/output (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Sample files live under `https://storage.googleapis.com/cloud-samples-data/documentai/SampleDocuments/`; the table gives paths relative to that folder. The source links one sample output JSON per processor version. Every entry is listed with Release stage General availability and Access status Public.
- The twin has no code block; the JSON above is taken from the Enterprise Document OCR page.
- The source links the same output file for several versions: the `pretrained-ocr-v2.1.1-2025-01-31` links point to the `pretrained-ocr-v2.1-2024-08-07` output files, the Expense `pretrained-expense-v1.3.2-2024-09-11` / `pretrained-expense-v1.4.2-2024-09-12` links point to the `pretrained-expense-v1.3-2022-07-15` / `pretrained-expense-v1.4-2022-11-18` output files, and all Custom Extractor versions link `custom-extractor_output.json`.
- Output field names per pretrained parser are in the processors list page; the `Document` schema is at https://docs.cloud.google.com/document-ai/docs/reference/rest/v1/Document.

## Related

- [processors-list.md](./processors-list.md)
- [enterprise-document-ocr.md](./enterprise-document-ocr.md)
- [form-parser.md](./form-parser.md)

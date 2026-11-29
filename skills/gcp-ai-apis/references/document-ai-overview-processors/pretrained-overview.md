---
source: https://docs.cloud.google.com/document-ai/docs/pretrained-overview
---

# Pretrained Parsers Overview

Document AI offers multiple pretrained parsers for specific document types. Each extracts a fixed set of generic entities as key-value pairs (KVP); you don't specify the fields (schema) you want to extract.

## Signature / Usage

### Parsers

- Bank statement parser: extracts KVP, up to 17 generic entities (for example account number, client name, bank name, and table items like deposits and withdrawals). Supports Enrichment and Normalization.
- W2 parser: extracts from the IRS Form W2 as KVP, up to 12 generic entities, including employee name, Social Security Number, employer, and wages. Supports Enrichment.
- US passport parser: extracts KVP, up to seven generic entities, including given names, family names, document ID, and date of birth. Supports Normalization.
- Identity document proofing parser: predicts the validity of ID documents using multiple signals: `fraud_signals_is_identity_document` (whether an image contains a recognized identity document), `fraud_signals_suspicious_words` (whether words are present that aren't typical on IDs), `fraud_signals_image_manipulation` (whether the image was altered or tampered with an image editing tool), `fraud_signals_online_duplicate` (whether the image can be found online; US only).
- Pay slip parser: extracts KVP, up to 26 generic entities from pay slips, including employee name, bonus, commissions, overtime, and pay date. Supports Enrichment and Normalization.
- US driver license parser: extracts KVP, up to eight generic entities from a driver license (for example given name, family name, document ID, and expiration date). Supports Normalization.
- Expense parser: extracts KVP, up to 17 generic entities from expense reports (for example expense date, supplier name, total amount, and currency). Supports Enrichment and Normalization.
- Invoice Parser: extracts KVP, up to 46 generic entities from invoices, including invoice number, supplier name, invoice amount, tax amount, invoice date, and due date. Supports Enrichment and Normalization.

### Send a document to a parser

Snippet taken from https://docs.cloud.google.com/document-ai/docs/enterprise-document-ocr (online processing request against a processor version; request body saved in `request.json`):

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/processorVersions/PROCESSOR_VERSION:process"
```

## Notes

- Source: https://docs.cloud.google.com/document-ai/docs/pretrained-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The twin has no code block; the `curl` snippet comes from the Enterprise Document OCR page.
- Processor type IDs, versions, limits and regions for each parser are in the processors list; Enrichment and Normalization are described at https://docs.cloud.google.com/document-ai/docs/enrichment and https://docs.cloud.google.com/document-ai/docs/normalization.
- The deprecation page lists the US passport parser version `pretrained-us-passport-v1.0-2021-06-14` with the deprecated date June 30, 2026. Source: https://docs.cloud.google.com/document-ai/docs/deprecation (retrieved 2026-11-28).

## Related

- [processors-list.md](./processors-list.md)
- [overview.md](./overview.md)
- [deprecation.md](./deprecation.md)
- [output.md](./output.md)

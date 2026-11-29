---
source: https://docs.cloud.google.com/document-ai/docs/deprecation
---

# Document AI Deprecations

The Google Cloud Platform Terms of Service (section "Discontinuation of Services") defines the deprecation policy that applies to Document AI. The deprecation policy only applies to the services, features, or products listed therein. After a service, feature, or product is officially deprecated, it continues to be available for at least the period of time defined in the Terms of Service; after this period the service is scheduled for shutdown.

## Signature / Usage

For an up to date list of deprecated features and parsers, consult the Document AI release notes (https://docs.cloud.google.com/document-ai/docs/release-notes) and search **Deprecated**.

A processing request names the processor version in its path. Snippet taken from https://docs.cloud.google.com/document-ai/docs/enterprise-document-ocr (request body saved in `request.json`):

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/processorVersions/PROCESSOR_VERSION:process"
```

## Options / Props

### Deprecated features

| Feature | Deprecated date | Details |
|---|---|---|
| Human in the Loop (HITL) | January 16, 2024 |   |
| Document AI Warehouse | January 16, 2024 | See Document AI Warehouse Overview (https://docs.cloud.google.com/document-warehouse/docs/overview) for details. |

### Deprecated processor versions

| Feature | Deprecated date | Details |
|---|---|---|
| Custom Classifier |   |   |
| `pretrained-foundation-model-v1.4-2025-05-16` | March 31, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#March_24_2025) for details. |
| Custom Extractor |   |   |
| `pretrained-foundation-model-v1.0-2023-08-22` | April 9, 2025 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#September_26_2024) for details. |
| `pretrained-foundation-model-v1.1-2024-03-12` | April 9, 2025 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#September_26_2024) for details. |
| `pretrained-foundation-model-v1.2-2024-05-10` | September 24, 2025 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#March_24_2025) for details. |
| `pretrained-foundation-model-v1.3-2024-08-31` | September 24, 2025 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#March_24_2025) for details. |
| `pretrained-foundation-model-v1.4-2025-02-05` | March 31, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#March_24_2025) for details. |
| Enterprise Document OCR |   |   |
| `pretrained-ocr-v1.0-2020-09-23` | April 30, 2025 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#September_26_2024) for details. |
| `pretrained-ocr-v1.1-2022-09-12` | April 30, 2025 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#September_26_2024) for details. |
| Expense Parser |   |   |
| `pretrained-expense-v1.2-2022-02-18` | April 30, 2025 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#September_26_2024) for details. |
| `pretrained-expense-v1.3-2022-07-15` | April 30, 2025 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#September_26_2024) for details. |
| `pretrained-expense-v1.4-2022-11-18` | April 30, 2025 | Discontinued in US & EU. See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#September_26_2024) for details. |
| Identity processors |   |   |
| `pretrained-us-passport-v1.0-2021-06-14` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-fr-driver-license-v1.0-2021-06-14` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| Tax and finance processors |   |   |
| `pretrained-1099misc-v1.1-2021-12-10` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-1099nec-v1.0-2021-08-11` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-1099r-v2.0-2022-07-25` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-1099int-v1.1-2021-12-10` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-ssa1099-v1.0-2021-08-09` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-1099g-v1.0-2021-05-27` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-1099g-v1.1-2021-12-10` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-1120-v3.0-2022-04-26` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-w9-v1.0-2020-09-25` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-w9-v1.1-2021-12-10` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-w9-v1.2-2022-01-27` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-w9-v2.0-2022-06-23` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| Mortage and banking processors |   |   |
| `pretrained-mortgage-statement-v1.0-2021-10-17` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| Splitting |   |   |
| `pretrained-procurement-splitter-v1.1-2021-04-09` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-procurement-splitter-v1.2-2022-08-19` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-lending-document-split-v1.0-2021-12-08` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-lending-document-split-v2.0-2021-12-09` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| Procurement |   |   |
| `pretrained-utility-v1.1-2021-04-09` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| `pretrained-utility-v1.2-2022-12-15` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |
| Summary |   |   |
| `pretrained-foundation-model-v1.0-2023-08-22` | June 30, 2026 | See Release Notes (https://cloud.google.com/document-ai/docs/release-notes#February_17_2026) for details. |

## Notes

- Source: https://docs.cloud.google.com/document-ai/docs/deprecation (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The twin has no code block; the `curl` snippet comes from the Enterprise Document OCR page.
- Deprecated: "Document AI legacy processors will be discontinued on **June 30, 2026**." Source: https://docs.cloud.google.com/document-ai/docs/release-notes (retrieved 2026-11-28). The notice covers legacy processors; the tables above list the individual features and processor versions.
- In the processor versions table, rows without dates are the source's processor group headings.
- The group heading "Mortage and banking processors" is the source's spelling, kept verbatim.
- Source inconsistency: the same version ID `pretrained-foundation-model-v1.0-2023-08-22` is listed under Custom Extractor (April 9, 2025) and under Summary (June 30, 2026). The table also lists `pretrained-foundation-model-v1.4-2025-05-16` (Custom Classifier) and `pretrained-foundation-model-v1.4-2025-02-05` (Custom Extractor) as separate IDs.
- Related, in the processors list (not in the deprecation table): the Invoice Parser `pretrained-invoice-v1.2-2022-02-18` carries "Deprecation is planned soon.", and the Expense Parser `pretrained-expense-v1.4-2022-11-18` is "Discontinued in the United States (US) and European Union (EU) starting April 30, 2025." Source: https://docs.cloud.google.com/document-ai/docs/processors-list (retrieved 2026-11-28).
- The Human in the Loop `skipHumanReview` request field still appears in the REST templates of the Enterprise Document OCR page (https://docs.cloud.google.com/document-ai/docs/enterprise-document-ocr, retrieved 2026-11-28).

## Related

- [processors-list.md](./processors-list.md)
- [overview.md](./overview.md)
- [pretrained-overview.md](./pretrained-overview.md)

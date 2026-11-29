---
source: https://docs.cloud.google.com/document-ai/docs/regions
---

# Document AI regions and capabilities by region

You must specify either a regional or multi-regional location for data storage and document processing. Document AI is offered with varying capabilities by region.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/document-ai/docs/send-request

```text
POST https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID:process
```

## Options / Props

### CE with GenAI (custom extractor with generative AI)

| Region | v1.5 | v1.5 Pro | v1.5.1 | v1.6 | v1.6 Pro | v3.1 | v3.5 |
|---|---|---|---|---|---|---|---|
| `Global` |   |   |   | Yes | Yes |   |   |
| `eu (multi region)` | Yes | Yes | Yes |   |   | Yes | Yes |
| `us (multi region)` | Yes | Yes | Yes |   |   | Yes | Yes |
| `europe-west4` | Yes | Yes | Yes |   |   |   |   |
| `us-central1` | Yes | Yes | Yes |   |   |   |   |
| `asia-south1` | Yes† |   |   |   |   |   |   |
| `asia-southeast1` | Yes† |   |   |   |   |   |   |
| `australia-southeast1` | Yes† |   |   |   |   |   |   |
| `europe-west2` | Yes† |   |   |   |   |   |   |
| `northamerica-northeast1` | Yes† |   |   |   |   |   |   |

† Fine-tuning unavailable.

### CE custom (custom-based and template-based extractor)

| Region |   |
|---|---|
| `us` | Yes |
| `eu` | Yes |
| `asia-south1` | Yes |
| `asia-southeast1` | Yes |
| `australia-southeast1` | Yes |
| `europe-west2` | Yes |
| `europe-west3` | Yes |
| `northamerica-northeast1` | Yes |

### OCR

| Region | v1.2 | v2.0 | v2.1 | v2.1.1 (Preview) |
|---|---|---|---|---|
| `us` | Yes | Yes | Yes |   |
| `eu` | Yes | Yes | Yes |   |
| `asia-south1` |   |   |   | Yes |
| `asia-southeast1` |   |   |   | Yes |
| `australia-southeast1` |   |   |   | Yes |
| `europe-west2` |   |   |   | Yes |
| `europe-west3` |   |   |   | Yes |
| `northamerica-northeast1` |   |   |   | Yes |

### Custom classifier

| Region | v1.5 | v1.6 | v1.6 Pro |
|---|---|---|---|
| `Global` |   | Yes | Yes |
| `europe-west4` | Yes |   |   |
| `us-central1` | Yes |   |   |

### Custom splitter

| Region | v1.5 | v1.6 | v1.6 Pro |
|---|---|---|---|
| `Global` |   | Yes | Yes |
| `europe-west4` | Yes |   |   |
| `us-central1` | Yes |   |   |

### Form Parser

| Region | v1.0 | v2.0 | v2.1 |
|---|---|---|---|
| `us` | Yes | Yes | Yes |
| `eu` | Yes | Yes | Yes |
| `asia-south1` | Yes | Yes | Yes |
| `asia-southeast1` | Yes | Yes | Yes |
| `australia-southeast1` | Yes | Yes | Yes |
| `europe-west2` | Yes | Yes | Yes |
| `europe-west3` | Yes | Yes | Yes |
| `northamerica-northeast1` | Yes | Yes | Yes |

### Layout Parser

| Region | v1.0 | v1.5 | v1.5 Pro | v1.6 | v1.6 Pro |
|---|---|---|---|---|---|
| `Global` |   |   |   | Yes | Yes |
| `us` | Yes |   |   |   |   |
| `eu` | Yes |   |   |   |   |
| `europe-west4` |   | Yes | Yes |   |   |
| `us-central1` |   | Yes | Yes |   |   |

## Notes

- Multi-region locations: `us` (United States), `eu` (European Union). Document AI provides limited support for the single-region locations `asia-south1` (Mumbai), `asia-southeast1` (Singapore), `australia-southeast1` (Sydney), `europe-west2` (London), `europe-west3` (Frankfurt), `europe-west4` (Amsterdam), `northamerica-northeast1` (Montréal).
- In the source tables a "Single-region locations" row separates the multi-region rows from the single-region rows; that separator row is left out here.
- In the source tables the single-region rows of "CE with GenAI" for `europe-west4` and `us-central1` have one cell fewer than the header; they are padded with an empty trailing cell here.
- The Layout Parser table has no columns for the v3.1-lite or v3.5 versions listed on the layout parser page, while the "CE with GenAI" table has `v3.1` / `v3.5` columns. Source: https://docs.cloud.google.com/document-ai/docs/layout-parse-chunk (retrieved 2026-11-28).
- The "CE custom" table has an empty second header cell in the source, and its footnote reads "Custom-based and template-based extractor"; "CE with GenAI" is footnoted "Custom extractor with generative AI".
- You can follow instructions to set up regions in the API: https://docs.cloud.google.com/document-ai/docs/setup#locations
- Source: https://docs.cloud.google.com/document-ai/docs/regions (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [layout-parse-chunk.md](./layout-parse-chunk.md)
- [send-request.md](./send-request.md)

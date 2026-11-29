---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/how-it-works
---

# How AI Commerce Search Works

AI Commerce Search uses AI and machine learning models to deliver search capabilities: query understanding, personalization, product ranking optimization for conversions and sales, guided search with dynamic filtering and product image tiles, and semantic and back-and-forth conversational search. It is a fully managed service for importing and managing catalog information; it also handles data processing for sales forecasts and model training / hypertuning.

## Signature / Usage

### Read a product from the catalog (borrowed example)

```bash
curl -X GET \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)"  \
    "https://retail.googleapis.com/v2/projects/PROJECT_NUMBER/locations/global/catalogs/default_catalog/branches/0/products/PRODUCT_ID"
```

## Notes

- Build the search interface with any of: the AI Commerce Search in Gemini Enterprise for Customer Experience console, the Merchandising console, or the AI Commerce Search API (see the Reference guide for client libraries and REST and RPC resources: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/apis).
- Feature pages linked from the source: search capabilities (https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/features), import and manage catalog information (`upload-catalog`, `catalog`), generate sales forecasts (`generate-sales-forecasts`), train models (`create-models`), hypertune models (`manage-models`), autocomplete (`completion-overview`), managing user events (`manage-user-events`), export data into BigQuery (`export-data-into-bq`), KPI dashboards (`get-dashboards-that-show-kpis`); all under https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/.
- After you upload product and user event data, you can export it into BigQuery to run analytics, access KPI dashboards (prebuilt Looker dashboards) and generate sales forecasts (the source links Vertex AI for the forecasts).
- Distance: BigQuery itself is covered by the `gcp-bigquery` skill; Agent Search / Discovery Engine by `gcp-agent-search`.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/manage-catalog (the twin for this page has no code block).
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/how-it-works (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [manage-catalog.md](./manage-catalog.md)
- [upload-catalog.md](./upload-catalog.md)

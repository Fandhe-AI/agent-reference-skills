---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/overview
---

# AI Commerce Search Integration Overview

AI Commerce Search (Retail API, `retail.googleapis.com`) serves recommendations and search results for an ecommerce site. You ingest user event and catalog data, and the same data is used for both recommendations and search, so it is not ingested twice if you use both. The average integration time is in the order of weeks; for search, the actual duration depends heavily on the quality and quantity of the data to ingest.

## Signature / Usage

### Import products inline (borrowed example)

```bash
curl -X POST \
 -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
 -H "Content-Type: application/json; charset=utf-8" \
 --data @./data.json \
"https://retail.googleapis.com/v2/projects/PROJECT_NUMBER/locations/global/catalogs/default_catalog/branches/0/products:import"
```

## Notes

- Migrating a search engine is a structured, four-phased approach. A typical migration to A/B testing can be achieved in about two to three months, depending on the current search system complexity and speed of execution.
- Expectation management named in the source: keep merchant teams informed; educate teams on the new paradigm (user behavior and intent detection, more personalized product ranking, search results look different); set clear guidelines for business rules (only for specific, data-backed business reasons such as contractual obligations or a clear revenue-driving strategy); A/B test new rules proposed after migration.
- Onboarding best practices are linked per component: product catalog (https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/catalog#product-levels), user events (https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/user-events#user-events-best-practices), integration and configuration (https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/serving-control-rules#integration-best-practices) and A/B experiments (https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/a-b-testing#best_practices_for_ab_experiments).
- Warning in the source: never cache personalized results from an end user, and never return personalized results to a different end user.
- Attempting to sprint through or skip the migration steps can cause rework and delays.
- Performance (relevancy, ranking, revenue optimization) is extremely sensitive to the uploaded catalog, product info and user events. AI Commerce Search has dashboards and data quality checks that flag data or schema flaws; if flaws are overlooked, the model does not train accurately and an initial A/B test does not produce the expected results.
- Terms: product usage is under Google Cloud's Terms and Conditions or the relevant offline variant. For quality assurance, a small sample set of search queries and search results from the logs, which include customer data, is sent for human rating to third-party vendors disclosed as Third-Party Subprocessors for search. Tests using queries and results from Google Search logs (publicly collected datasets, not customer data) are sent to different third-party vendors.
- Names: AI Commerce Search was formerly Vertex AI Search for commerce / Retail Search. Release notes (June 29, 2026): "Vertex AI Search for commerce, which has been previously known under the mame Retail Search, has been rebranded to AI Commerce Search in Gemini Enterprise for Customer Experience." (`mame` is the source's typo.) Recommendations AI (`recommendationengine`) is a separate, older API.
- Distance: Agent Search / Discovery Engine (including Agent Search for Industry) is covered by the `gcp-agent-search` skill; CX Agent Studio and CCAI by `gcp-gemini-enterprise-cx`.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/release-notes (rebrand quote; retrieved 2026-11-28)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/upload-catalog (the twin for this page has no code block).
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [how-it-works.md](./how-it-works.md)
- [setting-up.md](./setting-up.md)
- [upload-catalog.md](./upload-catalog.md)

---
source: https://docs.cloud.google.com/functions/docs/release-notes
---

# Renamed products

## Signature / Usage

| Current name | Former name | Owner skill | Date | Evidence |
|---|---|---|---|---|
| Cloud Run functions | Cloud Functions | `gcp-run` | 2024-08-21 | https://docs.cloud.google.com/functions/docs/release-notes |
| Knowledge Catalog | Dataplex Universal Catalog | `gcp-knowledge-catalog` | 2026-04-10 | https://docs.cloud.google.com/dataplex/docs/release-notes |
| Managed Service for Apache Spark | Dataproc | `gcp-data-pipelines` | 2026-04-22 | https://docs.cloud.google.com/dataproc/docs/release-notes |
| Managed Service for Apache Airflow | Cloud Composer | `gcp-data-pipelines` | 2026-04-15 | https://docs.cloud.google.com/composer/docs/release-notes |
| Fraud Defense (reCAPTCHA remains a part) | reCAPTCHA Enterprise | `gcp-sdp-fraud-defense` | 2026-04-22 | https://docs.cloud.google.com/recaptcha/docs/release-notes |
| Agent Search | Vertex AI Search | `gcp-agent-search` | 2026-04-22 | https://docs.cloud.google.com/generative-ai-app-builder/docs/release-notes |
| Google Cloud Lakehouse | BigLake | `gcp-bigquery` | 2026-04-22 | https://docs.cloud.google.com/bigquery/docs/release-notes |
| Data Studio | Looker Studio | 対象外 | 2026-04-22 | https://docs.cloud.google.com/bigquery/docs/release-notes |
| Gemini for Google Cloud | Duet AI in Google Cloud | `gcp-agent-platform` | 2024-03-26 | https://docs.cloud.google.com/gemini/docs/release-notes |

```bash
gcloud functions --help
```

## Notes

- Cloud Run functions is still managed through the `gcloud functions` group.
- Product name lookups for the current names are in `../lookup/product-to-skill.md`.
- Dates are from each product's official release notes retrieved 2026-11-14; the BigQuery release notes were checked only up to their first 100k characters.
- Not confirmed in the official release notes: the former name of Customer Experience Insights. The release notes entry of January 12, 2026 says "This product has a new name. The same product with the same features is now called Customer Experience Insights, or CX Insights for short." without naming the former name; the entries before it call the product Conversational Insights (2025) and CCAI Insights (2022), and the API keeps the name Contact Center AI Insights API (`contactcenterinsights`) (https://docs.cloud.google.com/gemini-enterprise-cx/insights/release-notes, retrieved 2026-11-27).
- Not confirmed in the official release notes: the rename of Vertex AI to Gemini Enterprise Agent Platform (the docs body already uses the new name; gcloud keeps the `ai` and `ai-platform` groups).
- Deployment Manager: support ended 2026-04-01, new users blocked from 2026-06-30, service shutdown on or after 2027-06-30, successor Infrastructure Manager (https://docs.cloud.google.com/deployment-manager/docs/deprecations).
- Source: https://docs.cloud.google.com/functions/docs/release-notes (retrieved 2026-11-14)

## Related

- [products/README.md](../products/README.md)

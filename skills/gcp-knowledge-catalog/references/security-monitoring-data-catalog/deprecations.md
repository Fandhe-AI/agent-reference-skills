---
source: https://docs.cloud.google.com/knowledge-catalog/docs/deprecations
---

# Deprecations (Knowledge Catalog and Data Catalog)

The Google Cloud Terms of Service ("Discontinuation of Services") define the deprecation policy that applies to Knowledge Catalog and Data Catalog. After a feature is officially deprecated it remains available for at least the period defined in the Terms of Service, after which it is scheduled for shutdown. This page merges the Knowledge Catalog and Data Catalog deprecation pages.

## Signature / Usage

The Data Catalog search command was deprecated in favor of Knowledge Catalog entry search and has been removed from the gcloud CLI.

Use the Knowledge Catalog equivalent (the example from the `gcloud dataplex entries search` help):

```bash
gcloud dataplex entries search 'foo' --project=my-project
```

`gcloud data-catalog search` no longer exists: it was removed in gcloud 596.0.0 (2026-12-15; see Notes). Use `gcloud dataplex entries search`.

## Options / Props

### Knowledge Catalog deprecations

| Feature | Deprecated date | Shutdown date | Details |
|---|---|---|---|
| Attribute Store | February 18, 2025 | February 18, 2026 | Discontinued. |

### Data Catalog deprecations

| Feature | Deprecated date | Shutdown date | Details |
|---|---|---|---|
| Data Catalog | February 3, 2025 | June 1, 2026 | See "Transition from Data Catalog to Knowledge Catalog" (https://docs.cloud.google.com/dataplex/docs/transition-to-dataplex-catalog) |

## Notes

- Removed from the gcloud CLI: the 596.0.0 (2026-12-15) release notes say "Removed gcloud data-catalog search command. Use gcloud dataplex entries search instead." The same release removed the `gcloud data-catalog` `entries`, `entry-groups`, `tag-templates` and `tags` commands. The Data Catalog overview page lists `gcloud data-catalog` among the ways to access Data Catalog; that and the Data Catalog APIs are historical (Policy Tag Manager remains served under `datacatalog.googleapis.com`).
- Deprecated: the Data Catalog deprecations page lists Data Catalog with deprecated date "February 3, 2025" and shutdown date "June 1, 2026", and says the deprecation "applies to Data Catalog metadata search and cataloging features (such as custom entries, entry groups, and tag templates)" while "The Policy Tag Manager service (taxonomies and policy tags) ... isn't deprecated" (https://docs.cloud.google.com/data-catalog/docs/deprecations, retrieved 2026-11-19).
- The Policy Tag Manager service, used for column-level access control and dynamic data masking in BigQuery, continues to be served under the `datacatalog.googleapis.com` API endpoint, which must remain enabled for projects that use BigQuery policy tags. Policy Tag Manager is in `gcp-bigquery`.
- Deprecated: the gcloud 593.0.0 help for `data-catalog search` said "(DEPRECATED) This command is deprecated. Please use gcloud dataplex entries search instead."
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/entries/search (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/sdk/docs/release-notes (596.0.0, 2026-12-15 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/knowledge-catalog/docs/deprecations (retrieved 2026-11-19; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/data-catalog/docs/deprecations (retrieved 2026-11-19; CC BY 4.0, code samples Apache 2.0)

## Related

- [data-catalog-overview.md](./data-catalog-overview.md)
- [lineage-data-catalog.md](./lineage-data-catalog.md)

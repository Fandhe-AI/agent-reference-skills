---
source: https://docs.cloud.google.com/data-catalog/docs/concepts/overview
---

# Data Catalog overview

Data Catalog is a central inventory of an organization's data assets. It automatically catalogs metadata from Google Cloud sources, indexes Cloud Storage table and fileset metadata through discovery, and surfaces through Knowledge Catalog's governed organization-wide metadata search.

## Signature / Usage

Use the Knowledge Catalog equivalent (the example from the `gcloud dataplex entries search` help):

```bash
gcloud dataplex entries search 'foo' --project=my-project
```

`gcloud data-catalog search` no longer exists: it was removed in gcloud 596.0.0 (2026-12-15; see Notes). Use `gcloud dataplex entries search`.

## Options / Props

### Main functions

| Function |
|---|
| Searching for data entries for which you have access |
| Tagging data entries with metadata |
| Providing column-level security for BigQuery tables |

Data Catalog can also build on the results of a Sensitive Data Protection scan to identify sensitive data in the form of tag templates.

### Assets cataloged automatically for a project

| Source | Assets |
|---|---|
| BigQuery sharing (formerly Analytics Hub) | Linked datasets |
| BigQuery | Datasets, tables, models, routines and connections |
| Bigtable | Instances, clusters and tables (including column family details) |
| Knowledge Catalog | Lakes, zones, tables and filesets |
| Dataproc Metastore | Services, databases and tables |
| Pub/Sub | Topics |
| Spanner | Instances, databases, tables and views |
| Vertex AI | Models, datasets and Vertex AI Feature Store resources |

### Ways to access (as listed by the source)

| Method | Status |
|---|---|
| Knowledge Catalog in the Google Cloud console | Current |
| `gcloud` command-line tool (`gcloud data-catalog`) | Search, entry and tag commands removed in gcloud 596.0.0; see Notes |
| Data Catalog APIs | Search and cataloging features past the June 1, 2026 shutdown date; Policy Tag Manager remains served |
| Cloud Client Libraries | Same as the Data Catalog APIs |

## Notes

- Removed from the gcloud CLI: the 596.0.0 (2026-12-15) release notes say "Removed gcloud data-catalog search command. Use gcloud dataplex entries search instead." The same release removed the `gcloud data-catalog` `entries`, `entry-groups`, `tag-templates` and `tags` commands. The Data Catalog overview page lists `gcloud data-catalog` among the ways to access Data Catalog; that and the Data Catalog APIs are historical (Policy Tag Manager remains served under `datacatalog.googleapis.com`).
- Deprecated: the Data Catalog deprecations page lists Data Catalog with deprecated date "February 3, 2025" and shutdown date "June 1, 2026", and says the deprecation "applies to Data Catalog metadata search and cataloging features (such as custom entries, entry groups, and tag templates)" while "The Policy Tag Manager service (taxonomies and policy tags) ... isn't deprecated" (https://docs.cloud.google.com/data-catalog/docs/deprecations, retrieved 2026-11-19).
- Deprecated: the gcloud 593.0.0 help for `data-catalog search` said "(DEPRECATED) This command is deprecated. Please use gcloud dataplex entries search instead."
- Search is predicate-based over technical and business metadata; you need permission to read an entry's metadata. Data Catalog doesn't index the data inside an entry, only the metadata that describes it. Metadata sourced from the underlying storage system is read-only in Data Catalog; edit it in the underlying system. Data Catalog also catalogs data in BigQuery projects that contain public datasets.
- If a project name contains `:`, Knowledge Catalog doesn't catalog `FeatureView` and `Feature` resources created in that project.
- Non-Google Cloud assets: the source's options (community-contributed Data Catalog connectors, or custom entries through the Data Catalog APIs) are historical. In Knowledge Catalog, use [connectors.md](../entries-aspects-metadata-import/connectors.md) or [managed-connectivity-overview.md](../entries-aspects-metadata-import/managed-connectivity-overview.md).
- On 2026-12-24 the HTML page of the source URL redirected to the Knowledge Catalog introduction; only its `.md.txt` twin still returned the Data Catalog text.
- Column-level security for BigQuery tables (Policy Tag Manager) is in `gcp-bigquery`; the BigQuery tables themselves are in `gcp-bigquery` and Knowledge Catalog catalogs them.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/entries/search (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/sdk/docs/release-notes (596.0.0, 2026-12-15 entry; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/data-catalog/docs/concepts/overview (retrieved 2026-11-19; CC BY 4.0, code samples Apache 2.0)

## Related

- [deprecations.md](./deprecations.md)
- [lineage-data-catalog.md](./lineage-data-catalog.md)

---
source: https://docs.cloud.google.com/dataproc-metastore/docs/overview
---

# Dataproc Metastore overview

Dataproc Metastore is a fully managed Apache Hive metastore (HMS) that runs on Google Cloud. An HMS manages technical metadata, such as schemas, partitions, and column statistics in a relational database. The service is highly available, auto-healing, and serverless, and provides interoperability between data processing engines and tools.

## Signature / Usage

### How it works

You use a Dataproc Metastore service by connecting it to a Managed Service for Apache Spark cluster (formerly Dataproc). The cluster components rely on the HMS to drive query planning and execution, so table information persists between jobs and can be made available to other clusters and engines (Hive, Spark SQL or other query services).

Create a cluster attached to a service (example from the attach page):

```bash
gcloud dataproc clusters create CLUSTER_NAME \
    --dataproc-metastore=projects/PROJECT_ID/locations/LOCATION/services/SERVICE \
    --region=LOCATION \
    --scopes=SCOPES
```

### Dataproc Metastore 2 and Dataproc Metastore 1

All use cases, features and integrations below are supported by both generations unless noted.

- Dataproc Metastore 2 is the new generation, offering horizontal scalability in addition to Dataproc Metastore 1 features, with a different pricing plan.
- Scalability: Dataproc Metastore 2 uses a horizontal scaling factor, manually controlled or set to autoscale; Dataproc Metastore 1 uses a developer tier or enterprise tier chosen when you set up the service.
- High availability: Dataproc Metastore 2 provides zonal HA without specific configuration or on-going management (backend databases and HMS servers are replicated across multiple zones in the region) and also supports regional HA and Disaster Recovery (DR); Dataproc Metastore 1 provides zonal HA by default in the same way.

### Use cases

- Assign meaning to your data: a centralized metadata repository shared among many ephemeral Managed Service for Apache Spark clusters, using OSS engines such as Apache Hive, Apache Spark and Presto.
- Build a unified view of your data: interoperability between Managed Service for Apache Spark, Knowledge Catalog and BigQuery, or open source-based partner offerings on Google Cloud.

### Features and benefits

- OSS compatibility: connect to Apache Hive, Apache Spark and Presto.
- Management: create or update a metastore within minutes, with fully configured monitoring and operation tasks.
- Integration: for example, BigQuery as the source of metadata for a Managed Service for Apache Spark cluster.
- Built-in security: IAM and Kerberos authentication.
- Simple import: import metadata stored in an external Hive Metastore.
- Automatic backups: configure automatic metastore backups.
- Performance monitoring: set performance tiers to respond to highly intensive workloads and spikes, without pre-warming or caching.
- Support: standard Google Cloud SLAs and support channels.

### Integrations with Google Cloud

- Managed Service for Apache Spark: serve metadata for OSS big data workloads.
- BigQuery: query BigQuery datasets in Managed Service for Apache Spark workloads.
- Knowledge Catalog: query structured and semi-structured data discovered in a Knowledge Catalog lake.
- Data Catalog: sync Dataproc Metastore with Data Catalog for search and discovery of metadata (Data Catalog metadata search and cataloging were shut down on June 1, 2026; see Notes).
- Logging and Monitoring: integrate with Cloud Monitoring and Logging.
- Authentication and IAM: standard OAuth authentication with granular IAM roles for individual resources.

## Notes

- In the borrowed block, `PROJECT_ID` is the project of the service, `LOCATION` the region of the service (the cluster uses the same region), and `SCOPES` (optional) is `cloud-platform` when the service uses the gRPC endpoint protocol.
- Dataproc and Google Cloud Serverless for Apache Spark are now branded Managed Service for Apache Spark; the source also uses the new name. The gcloud group stays `dataproc`.
- Pricing is not copied; see https://cloud.google.com/dataproc-metastore/pricing.
- Snippet taken from https://docs.cloud.google.com/dataproc-metastore/docs/attach-dataproc
- Source: https://docs.cloud.google.com/dataproc-metastore/docs/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Deprecated: Data Catalog metadata search and cataloging are shut down. The Data Catalog deprecations page lists Data Catalog with deprecated date "February 3, 2025" and shutdown date "June 1, 2026", and says the deprecation "applies to Data Catalog metadata search and cataloging features (such as custom entries, entry groups, and tag templates)" while "The Policy Tag Manager service (taxonomies and policy tags) ... isn't deprecated" (https://docs.cloud.google.com/data-catalog/docs/deprecations, as recorded in the gcp-knowledge-catalog skill, retrieved 2026-11-19). The Data Catalog sync of Dataproc Metastore described here is the earlier procedure; metadata search and cataloging now belong to Knowledge Catalog (formerly Dataplex Universal Catalog, see the gcp-knowledge-catalog skill).

## Related

- [core-concepts.md](./core-concepts.md)
- [attach-dataproc.md](./attach-dataproc.md)
- [create-service.md](./create-service.md)
- [version-policy.md](./version-policy.md)

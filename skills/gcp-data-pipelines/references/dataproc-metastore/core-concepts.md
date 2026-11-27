---
source: https://docs.cloud.google.com/dataproc-metastore/docs/core-concepts
---

# Dataproc Metastore core concepts

Concepts and terms needed to understand Dataproc Metastore: the two service generations (Dataproc Metastore 2 with a scaling factor, Dataproc Metastore 1 with service tiers), common terms, networking, and project configurations.

## Signature / Usage

### Dataproc Metastore versions

When you create a service, you choose a Dataproc Metastore 2 service or a Dataproc Metastore 1 service.

- **Dataproc Metastore 2** uses a scaling factor to determine how many resources the service uses at a given time; after creation, scale the service up or down by modifying the scaling factor. It is the new generation of the service, offering horizontal scalability in addition to Dataproc Metastore features, and has a different pricing plan.
- **Dataproc Metastore 1** uses service tiers, which provide a predictable, predetermined amount of resources.

Create a Dataproc Metastore 1 service with the defaults (example from the create-service page):

```bash
gcloud metastore services create SERVICE \
  --location=LOCATION
```

### Check your Dataproc Metastore version

In the Google Cloud console, the configuration table of a Dataproc Metastore 2 service contains **Edition Enterprise - Single Region**; for Dataproc Metastore 1 it contains **Tier: DEVELOPER** or **Tier: ENTERPRISE**.

### Common terms

- Services: **Apache Hive** (open source data warehouse system built on Apache Hadoop, with the SQL-like HiveQL); **Apache Hive metastore** (holds metadata about Hive tables, such as their schema and location); **Managed Service for Apache Spark** and its clusters, which connect to a Dataproc Metastore service (you can also use self-managed Apache Hive, Apache Spark or Presto clusters); **Dataproc Metastore service** (the metastore instance you create; you can have one or many); **Private Service Connect** (a private connection to metadata across VPC networks, an alternative to VPC peering); **VPC Service Controls** (perimeters that protect the resources and data of services you specify, mitigating the risk of data exfiltration).
- Concepts: **Tables** (managed internal or unmanaged external tables); **Hive warehouse directory** (default location where managed table data is stored); **Artifacts bucket** (a Cloud Storage bucket created in your project automatically with every service, for artifacts such as exported metadata and managed table data; by default it stores the default warehouse directory); **Endpoints** (one or more network endpoints, with URIs, through which clients access Hive Metastore metadata); **Endpoint protocols** (Apache Thrift and gRPC); **Metadata Federation** (access metadata stored in multiple Dataproc Metastore instances); **Auxiliary versions** (connect multiple Hive client versions to the same service).

## Notes

- Pricing differs between Dataproc Metastore 2 and Dataproc Metastore 1; see https://cloud.google.com/dataproc-metastore/pricing.
- Networking requirements: https://docs.cloud.google.com/dataproc-metastore/docs/access-service. Cross-project deployments: https://docs.cloud.google.com/dataproc-metastore/docs/cross-project-deployment. Hive metastore concepts: https://docs.cloud.google.com/dataproc-metastore/docs/hive-metastore.
- Managed Service for Apache Spark was previously named Dataproc.
- Snippet taken from https://docs.cloud.google.com/dataproc-metastore/docs/create-service
- Source: https://docs.cloud.google.com/dataproc-metastore/docs/core-concepts (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [create-service.md](./create-service.md)
- [endpoint-protocol.md](./endpoint-protocol.md)
- [hms-federation.md](./hms-federation.md)

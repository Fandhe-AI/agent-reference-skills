---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/analytics-hybrid-multicloud-pattern
---

# Analytics hybrid and multicloud pattern

Capitalizes on the split between transactional and analytics workloads: transactional workloads stay in the private computing environment, raw data is extracted and loaded into Google Cloud for analytical processing, and some results may be fed back.

## Signature / Usage

### The pattern

- Most enterprise workloads are either transactional (interactive applications like sales, financial processing, enterprise resource planning, communication) or analytics (applications that transform, analyze, refine or visualize data to aid decision-making).
- Analytics systems get data from transactional systems by querying APIs or accessing databases. In most enterprises the two tend to be separate and loosely coupled; the pattern capitalizes on this by running them in two different computing environments.
- Raw data is extracted from workloads in the private environment and loaded into Google Cloud for analytical processing; some results might be fed back to transactional systems.
- Data pipelines can be based on ETL or ELT, depending on available data quality and the targeted use case. Google Cloud data movement services are a complete suite of data ingestion, integration and replication services.
- Connecting Google Cloud with on-premises and other clouds enables use cases such as data streaming and database backups. For high-volume data transfer, Cloud Interconnect and Cross-Cloud Interconnect provide dedicated connectivity to on-premises and other cloud providers.

### Advantages

- Inbound traffic (private environment or other clouds into Google Cloud) might be free of charge.
- Analytics workloads process substantial data and can be bursty, so they suit public cloud: scale compute dynamically, process large datasets quickly, avoid upfront investments or overprovisioning.
- A rich set of services manages data across its whole lifecycle, from acquisition through processing and analysis to visualization; Cloud Storage suits building a data lake.
- A data lakehouse helps modernize the data platform, break down silos and standardize across storage formats (see BigLake).
- BigQuery Omni provides compute that runs locally to the storage on AWS or Azure and helps query data stored in Amazon S3 or Azure Blob Storage, letting data teams break down silos in multicloud analytics.

### Best practices

- Use the handover networking pattern to enable ingestion of data. If analytical results need to be fed back to transactional systems, you might combine the handover and gated egress patterns.
- Use Pub/Sub queues or Cloud Storage buckets to hand over data from transactional systems in the private environment to Google Cloud; they then serve as sources for data-processing pipelines.
- For ETL and ELT pipelines consider Cloud Data Fusion or Dataflow, depending on use case requirements; both are fully managed, cloud-first data processing services.
- To discover, classify and protect valuable data, consider Sensitive Data Protection capabilities such as de-identification techniques, which mask, encrypt and replace sensitive data such as PII with a randomly generated or pre-determined key, "where applicable and compliant".
- For the initial data transfer, choose the approach best suited for dataset size and available bandwidth (see Migration to Google Cloud: Transferring your large datasets).
- If long-term, high-volume data transfer between Google Cloud and other clouds is required, evaluate Cross-Cloud Interconnect (available in certain locations).
- If encryption is required at the connectivity layer, options depend on the hybrid connectivity solution: VPN tunnels, HA VPN over Cloud Interconnect, MACsec for Cross-Cloud Interconnect.
- Use consistent tooling and processes across environments; it can increase operational efficiency, "although it's not a prerequisite".

## Notes

- Data movement products and pipelines belong to `gcp-data-pipelines` / `gcp-bigquery` / `gcp-messaging-workflows` / `gcp-storage`; the handover and gated egress networking patterns are in the secure networking category of this skill.
- Name: the source says "BigLake"; the Lakehouse documentation (https://docs.cloud.google.com/lakehouse/docs/introduction, retrieved 2026-11-30) states that Google Cloud's Lakehouse was formerly named BigLake, and that API, gcloud group and IAM names keep `biglake`. Look for Lakehouse in current documentation, and keep `biglake` in commands and API names. Lakehouse is covered by gcp-bigquery.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/analytics-hybrid-multicloud-pattern (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [distributed-patterns.md](./distributed-patterns.md)
- [edge-hybrid-pattern.md](./edge-hybrid-pattern.md)

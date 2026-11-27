---
source: https://docs.cloud.google.com/datastream/docs/overview
---

# Datastream overview

Datastream is a serverless change data capture (CDC) and replication service that synchronizes data across heterogeneous databases and applications with minimal latency. It scales automatically without provisioning or managing resources.

## Signature / Usage

### List the locations where Datastream is available

```bash
gcloud datastream locations list
```

### Experience elements

- **Private connectivity configurations**: let Datastream communicate with a data source over a private network (internally within Google Cloud, or with external sources connected over VPN or Interconnect) through a Virtual Private Cloud (VPC) peering connection.
- **Connection profiles**: represent connectivity information to both a source and a destination, used by a stream.
- **Streams**: use the connection profiles to transfer CDC and backfill data from the source to the destination.

### Sources and destinations named on this page

- Database sources: MySQL, Oracle, PostgreSQL, AlloyDB for PostgreSQL, SQL Server, MongoDB and Spanner.
- Salesforce, and Preview sources such as Salesforce Marketing Cloud, Microsoft Dataverse, ServiceNow and Workday.
- Replicate data into BigQuery for near real-time analytics, or write change event streams into Cloud Storage for event-driven architectures.
- Integrating with Pub/Sub and Dataflow templates lets you load data into destinations such as Cloud SQL and Spanner.

## Notes

- Datastream also integrates with Knowledge Catalog for centralized metadata and lineage management across Google Cloud. Knowledge Catalog was formerly Dataplex Universal Catalog.
- Private connectivity options, status reporting and schema change handling support reliable replication for migrations and hybrid-cloud deployments.
- Use cases: replicating and synchronizing data with minimal latency; serverless scaling; integration with the Google Cloud data integration suite (Dataflow job templates read data from a Cloud Storage bucket and load it into destinations such as BigQuery, Spanner and Cloud SQL).
- The source has no code; the block lists the Datastream locations (gcloud 593.0.0 help example).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/datastream/locations/list (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/datastream/docs/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [behavior-overview.md](./behavior-overview.md)
- [create-connection-profiles.md](./create-connection-profiles.md)
- [create-a-stream.md](./create-a-stream.md)

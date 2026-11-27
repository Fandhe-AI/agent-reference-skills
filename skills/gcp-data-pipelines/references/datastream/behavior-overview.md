---
source: https://docs.cloud.google.com/datastream/docs/behavior-overview
---

# Datastream behavior and concepts

Datastream ingests source data from an RDBMS and other sources into BigQuery, Apache Iceberg tables and Cloud Storage in near real time. This page defines CDC, events, streams, unified types, the five entities, event delivery guarantees and high availability behavior.

## Signature / Usage

### Inspect the objects of a stream

```bash
gcloud datastream objects list --stream=my-stream \
  --location=us-central1
```

### Entities

- **Private connectivity configurations**: let Datastream communicate with data sources over a secure, private network connection through Virtual Private Cloud (VPC) peering. Private connectivity is optional; Datastream also supports other modes of connectivity over public networks.
- **Connection profiles**: connectivity information for a specific source or destination database.
- **Streams**: a source and destination connection profile pair, along with stream-specific settings.
- **Objects**: a portion of a stream. For example, a database stream has a data object for every table being streamed.
- **Events**: every data manipulation language (DML) change for a given object.

You can manage private connectivity configurations and connection profiles separately from streams for reuse.

### Event delivery

- The event order isn't guaranteed. Event metadata includes information that can be used to order the events.
- Event delivery occurs at least once. Event metadata includes data that can be used to remove any duplicate data in the destination.
- The event size is limited to 20 MB per event for BigQuery destinations and 100 MB per event for Cloud Storage destinations.

### Features

- **Serverless**: no installation, resource allocation or maintenance overhead; autoscaling allocates resources as data volumes change.
- **Unified Avro-based type schema**: all source-specific data types are converted into a unified Datastream type schema, based on Avro types.
- **Stream historical and CDC data**: both are streamed simultaneously in near real time.
- **Oracle CDC without additional licenses**: LogMiner-based CDC streaming from any Oracle source version 11.2 and later, without additional licenses or software installations.
- **BigQuery destination**: changes are replicated continuously to BigQuery tables in near real time.
- **Cloud Storage destination**: CDC data is written continuously to self-describing Avro or JSON files in Cloud Storage.
- **Centralized metadata management with Knowledge Catalog**: streams, connection profiles and connectivity configurations are automatically synchronized with Knowledge Catalog for search and browsing.

## Notes

- Destinations: BigQuery, Apache Iceberg tables and Cloud Storage. Before you use a source, configure authentication and additional source options. Each source generates events reflecting all DML changes, and each stream can backfill historical data and stream ongoing changes.
- High availability: Datastream is a regional service running in multiple zones in each region; a single-zone failure in any one region doesn't impact the availability or quality of the service in other zones.
- Disaster recovery: if a region fails, streams running in that region are unavailable for the duration of the outage. After it is resolved, Datastream continues from where it stopped, and data not yet written to the destination is retrieved again from the source. Duplicate data might exist in the destination.
- Historical data and real-time changes are replicated simultaneously; the event metadata indicates whether an event is from backfill or from CDC.
- Main scenarios: data integration (loading into BigQuery), streaming analytics (Dataflow pipelines for fraud detection, security event processing and anomaly detection), near real-time availability of data changes for AI and ML applications.
- The source has no code; the block lists the objects of a stream (gcloud 593.0.0 help example).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/datastream/objects/list (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/datastream/docs/behavior-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [destination-bigquery.md](./destination-bigquery.md)
- [create-a-stream.md](./create-a-stream.md)

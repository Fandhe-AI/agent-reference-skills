---
source: https://docs.cloud.google.com/dataproc-metastore/docs/hms-federation
---

# Metadata federation

Metadata federation lets you access multiple sources of metadata from a single gRPC endpoint. You create a federation service, then configure its metadata sources. Spark or Hive jobs can then read metadata across multiple metastores through one endpoint.

## Signature / Usage

Describe a federation service (example from the gcloud help):

```bash
gcloud metastore federations describe my-metastore-federation \
    --location=us-central1
```

### Metadata sources

When you create a federation service, you must add a metadata source. Backend metastores can be:

- A Dataproc Metastore instance: federation services are only available through gRPC endpoints, so create the metastore with a gRPC endpoint.
- A project containing one or more BigQuery datasets: grant the correct IAM roles to access the project, and add at least one Dataproc Metastore service as a source along with the BigQuery datasets.
- A Knowledge Catalog Lake (Preview; subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms): grant an IAM role that contains the `dataplex.lakes.get` permission, and add at least one Dataproc Metastore service as a source along with the lake.

For all sources, a federation service doesn't contain its own data (it serves metadata from one of its metadata sources) and can't be a source of metadata in another federation service.

### Source ordering

The federation service processes metadata requests in a priority order (source ordering). The metastore with the lowest rank is the primary metastore.

- If the request contains a database name, it is routed to the backend metastore that contains the database name; if more than one metastore contains it, to the metastore with the lowest rank.
- If the request creates or drops a database, it is routed to the metastore with the lowest rank.
- If the request doesn't contain a database name and doesn't create or drop a database, it is routed to the Dataproc Metastore instance with the lowest rank. The source's examples of requests that don't specify a database are `set_ugi` and `create_database`.
- If none of the metastores contain the database, the OSS engine responds with the equivalent of a not-found error.

## Notes

- Source: https://docs.cloud.google.com/dataproc-metastore/docs/hms-federation (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/metastore/federations/describe (gcloud 593.0.0 help); the source page has no code.
- The federation service exposes a gRPC version of the Hive Metastore interface, which supports read and write methods.
- The source lists `create_database` among the examples of requests that don't specify a database, although the same page routes requests that create a database to the lowest-rank metastore.
- Creating a federation service: https://docs.cloud.google.com/dataproc-metastore/docs/create-federation.

## Related

- [endpoint-protocol.md](./endpoint-protocol.md)
- [core-concepts.md](./core-concepts.md)

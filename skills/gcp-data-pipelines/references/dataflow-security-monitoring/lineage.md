---
source: https://docs.cloud.google.com/dataflow/docs/guides/lineage
---

# Dataflow data lineage

Data lineage tracks how data moves through your systems: where it comes from, where it is passed to and what transformations are applied. When enabled for a Dataflow job, Dataflow captures lineage events and publishes them to the Knowledge Catalog Data Lineage API. Lineage is enabled per job with the `enable_lineage` Dataflow service option.

## Signature / Usage

### Enable data lineage (Java)

```text
--dataflowServiceOptions=enable_lineage=true
```

### Enable data lineage (Python and Go)

```text
--dataflow_service_options=enable_lineage=true
```

### Enable data lineage (gcloud)

Use with `gcloud dataflow jobs run`, or with `gcloud dataflow flex-template run` for Flex Templates.

```text
--additional-experiments=enable_lineage=true
```

### Set the process ID and name

Java:

Adapted (not in the official docs): the value is quoted because it contains `;`, which ends a shell command (see Notes).

```text
--dataflowServiceOptions="enable_lineage=process_id=PROCESS_ID;process_name=DISPLAY_NAME"
```

Python and Go:

Adapted (not in the official docs): the value is quoted because it contains `;`, which ends a shell command (see Notes).

```text
--dataflow_service_options="enable_lineage=process_id=PROCESS_ID;process_name=DISPLAY_NAME"
```

gcloud:

Adapted (not in the official docs): the value is quoted because it contains `;`, which ends a shell command (see Notes).

```text
--additional-experiments="enable_lineage=process_id=PROCESS_ID;process_name=DISPLAY_NAME"
```

## Notes

- Service option parameters:
  - `process_id` — Description: A unique identifier that Knowledge Catalog uses to group job runs; Default: The job name
  - `process_name` — Description: A human-readable name for the data lineage process; Default: The job name prefixed with `"Dataflow "`
- Required roles to view lineage graphs:
  - Dataplex Catalog viewer (`roles/dataplex.catalogViewer`): on the Knowledge Catalog resource project
  - Data Lineage Viewer (`roles/datalineage.viewer`): on the project where you use Dataflow
  - Dataflow viewer (`roles/dataflow.viewer`): on the project where you use Dataflow
- Supported sources and sinks:
  - Apache Kafka
  - BigQuery: Streaming jobs in Python use the legacy `STREAMING_INSERT` method, which doesn't support data lineage; switch to the recommended `STORAGE_WRITE_API` method
  - Bigtable
  - Cloud Storage
  - JDBC (Java Database Connectivity)
  - Pub/Sub
  - Spanner: Change Stream is not supported
- Source: https://docs.cloud.google.com/dataflow/docs/guides/lineage (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes `--dataflowServiceOptions=enable_lineage=process_id=PROCESS_ID;process_name=DISPLAY_NAME` (and the same value for `--dataflow_service_options` and `--additional-experiments`) without quotes. On a shell command line the unquoted `;` ends the command, so `process_name=DISPLAY_NAME` would not reach the job; the whole value is quoted.
- Knowledge Catalog was formerly Dataplex Universal Catalog; browsing lineage and the Data Lineage API are covered by the `gcp-knowledge-catalog` skill.
- Supported in Apache Beam SDK versions 2.63.0 and later. Lineage must be enabled on a per-job basis; it can take a few minutes for lineage data to appear in Knowledge Catalog. Dataflow templates that use the supported sources and sinks capture and publish lineage events automatically.
- Caution from the source: lineage is enabled per project, not per service. After you enable the Data Lineage API, lineage is reported automatically for multiple Google Cloud services in the project, depending on their product-level lineage control. In Dataflow you also need to enable lineage at the job level.
- Disable: cancel the existing job and run a new version without the `enable_lineage` service option. Cancelling is irreversible for the running job; try it in a disposable project first.
- Billing: data lineage in Dataflow doesn't change your Dataflow bill but might incur additional charges on your Knowledge Catalog bill.
- View lineage in the Google Cloud console as a graph or table, or retrieve it as JSON from the Data Lineage API.
- The source's project setup step (enabling the Data Lineage API) is not included in the twin.

## Related

- [monitoring-overview.md](./monitoring-overview.md)

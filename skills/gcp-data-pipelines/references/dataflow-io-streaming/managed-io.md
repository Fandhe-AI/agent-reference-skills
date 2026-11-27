---
source: https://docs.cloud.google.com/dataflow/docs/guides/managed-io
---

# Dataflow managed I/O

Managed I/O lets Dataflow manage specific Apache Beam I/O connectors (sources and sinks). It has two components: an Apache Beam transform that provides a common key-value configuration API, and a Dataflow service that manages the connectors on your behalf, including upgrading them independently of the Apache Beam version. Supported connectors are Apache Iceberg, Apache Kafka and BigQuery.

## Signature / Usage

### Configuration API (Java)

The source shows these two blocks as the shape of the configuration API; they contain placeholders (`/*Which source to read*/`, `beam.managed.SOURCE`), so they are tagged `text`.

```text
Map config = ImmutableMap.<String, Object>builder()
    .put("config1", "abc")
    .put("config2", 1);

pipeline.apply(Managed.read(/*Which source to read*/).withConfig(config))
    .getSinglePCollection();
```

### Configuration API (Python)

```text
pipeline
| beam.managed.Read(
    beam.managed.SOURCE, # Example: beam.managed.KAFKA
    config={
      "config1": "abc",
      "config2": 1
    }
)
```

### Set the rolling upgrade window

Set the `managed_transforms_rolling_upgrade_window` service option to a number of days (10 to 90, inclusive) for a streaming job.

```text
--dataflowServiceOptions=managed_transforms_rolling_upgrade_window=DAYS
```

```text
--dataflow_service_options=managed_transforms_rolling_upgrade_window=DAYS
```

With gcloud, pass it through `--additional-experiments` on `gcloud dataflow jobs run` (or `gcloud dataflow flex-template run` for a Flex Template that uses Managed I/O).

```text
--additional-experiments=managed_transforms_rolling_upgrade_window=DAYS
```

### Disable rolling upgrades

Set the option to `never`. You can still trigger an update by launching a replacement job.

```text
--dataflowServiceOptions=managed_transforms_rolling_upgrade_window=never
```

```text
--dataflow_service_options=managed_transforms_rolling_upgrade_window=never
```

```text
--additional-experiments=managed_transforms_rolling_upgrade_window=never
```

## Options / Props

### Filtering parameters (sinks that support dynamic destinations; at most one per sink)

| Configuration parameter | Data type | Description |
|---|---|---|
| `drop` | list of strings | A list of field names to drop before writing to the destination. |
| `keep` | list of strings | A list of field names to keep when writing to the destination. Other fields are dropped. |
| `only` | string | The name of exactly one field to use as the top-level record to write when writing to the destination. All other fields are dropped. This field must be of row type. |

## Notes

- Requirements:
  - Apache Beam SDK for Java: 2.58.0 or later
  - Apache Beam SDK for Python: 2.61.0 or later
  - Backend: Dataflow Runner v2. Without Runner v2 the pipeline still runs but does not get the benefits of the managed I/O service
- Automatic upgrade points:
  - Job submission: Batch or streaming job uses the newest tested connector version
  - Rolling upgrades (streaming): Default window is 30 days (approximately every 30 days); notification written to the job message logs a week before the upgrade
  - Replacement jobs (streaming): Dataflow checks for updates on every replacement job, even with no code change
- Dynamic destinations: for some sinks, provide a template string such as `"tables.{field1}"`; at runtime the value of the field is substituted per record (for example `airport`=`SFO` with `"flights.{airport}"` writes to `flights.SFO`). Use dot-notation for nested fields, for example `{top.middle.nested}`.
- The upgrade process adds about two minutes to the startup time of the first job (per project) that uses managed I/O, and can be about half a minute for subsequent jobs.
- Rolling upgrades launch a replacement job, which can cause temporary downtime while the worker pool is replaced. To check status, look for log entries containing the string `Managed Transform(s)`.
- The Java configuration block is reproduced verbatim from the source as a shape illustration, not compilable code: `Managed.read(/*Which source to read*/)` has no source argument, and the builder chain ends at `.put("config2", 1);` without `.build()` (the Managed I/O examples on https://docs.cloud.google.com/dataflow/docs/guides/read-from-bigquery, retrieved 2026-11-28, end the same chain with `.build();` and pass `Managed.BIGQUERY`). The Python block uses the placeholder `beam.managed.SOURCE` ("Example: beam.managed.KAFKA").
- The source also shows a Go flag for disabling rolling upgrades and an upgrade-process diagram.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/managed-io (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [read-from-bigquery.md](./read-from-bigquery.md)
- [write-to-bigquery.md](./write-to-bigquery.md)
- [read-from-kafka.md](./read-from-kafka.md)

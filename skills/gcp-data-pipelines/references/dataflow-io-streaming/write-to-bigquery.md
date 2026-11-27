---
source: https://docs.cloud.google.com/dataflow/docs/guides/write-to-bigquery
---

# Write to BigQuery from Dataflow

Write Dataflow pipeline results to BigQuery with Managed I/O (automatic connector configuration and upgrades; it automatically chooses the best write method for batch or streaming jobs) or with the Apache Beam `BigQueryIO` connector for fine-grained control over write methods: BigQuery Storage Write API, batch file loads and streaming inserts.

## Signature / Usage

### Stream data to BigQuery with exactly-once semantics (Java)

Sets the write method to `STORAGE_WRITE_API` with a triggering frequency and collects failed rows with `getFailedStorageApiInserts`. Not all streaming pipelines need exactly-once; if duplicates are acceptable, use `STORAGE_API_AT_LEAST_ONCE` instead (generally more efficient, lower latency).

Adapted (not in the official docs): `main` returns `void` and calls `pipeline.run()` instead of returning a `PipelineResult`, so that the class can be launched as a Java entry point (see Notes).

```java
import com.google.api.services.bigquery.model.TableRow;
import org.apache.beam.sdk.Pipeline;
import org.apache.beam.sdk.PipelineResult;
import org.apache.beam.sdk.coders.StringUtf8Coder;
import org.apache.beam.sdk.io.gcp.bigquery.BigQueryIO;
import org.apache.beam.sdk.io.gcp.bigquery.BigQueryIO.Write;
import org.apache.beam.sdk.io.gcp.bigquery.BigQueryIO.Write.CreateDisposition;
import org.apache.beam.sdk.io.gcp.bigquery.BigQueryIO.Write.WriteDisposition;
import org.apache.beam.sdk.options.PipelineOptionsFactory;
import org.apache.beam.sdk.testing.TestStream;
import org.apache.beam.sdk.transforms.MapElements;
import org.apache.beam.sdk.values.TimestampedValue;
import org.apache.beam.sdk.values.TypeDescriptor;
import org.apache.beam.sdk.values.TypeDescriptors;
import org.joda.time.Duration;
import org.joda.time.Instant;

public class BigQueryStreamExactlyOnce {
  // Create a PTransform that sends simulated streaming data. In a real application, the data
  // source would be an external source, such as Pub/Sub.
  private static TestStream<String> createEventSource() {
    Instant startTime = new Instant(0);
    return TestStream.create(StringUtf8Coder.of())
        .advanceWatermarkTo(startTime)
        .addElements(
            TimestampedValue.of("Alice,20", startTime),
            TimestampedValue.of("Bob,30",
                startTime.plus(Duration.standardSeconds(1))),
            TimestampedValue.of("Charles,40",
                startTime.plus(Duration.standardSeconds(2))),
            TimestampedValue.of("Dylan,Invalid value",
                startTime.plus(Duration.standardSeconds(2))))
        .advanceWatermarkToInfinity();
  }

  public static void main(String[] args) {
    // Parse the pipeline options passed into the application. Example:
    //   --projectId=$PROJECT_ID --datasetName=$DATASET_NAME --tableName=$TABLE_NAME
    // For more information, see https://beam.apache.org/documentation/programming-guide/#configuring-pipeline-options
    PipelineOptionsFactory.register(ExamplePipelineOptions.class);
    ExamplePipelineOptions options = PipelineOptionsFactory.fromArgs(args)
        .withValidation()
        .as(ExamplePipelineOptions.class);
    options.setStreaming(true);

    // Create a pipeline and apply transforms.
    Pipeline pipeline = Pipeline.create(options);
    pipeline
        // Add a streaming data source.
        .apply(createEventSource())
        // Map the event data into TableRow objects.
        .apply(MapElements
            .into(TypeDescriptor.of(TableRow.class))
            .via((String x) -> {
              String[] columns = x.split(",");
              return new TableRow().set("user_name", columns[0]).set("age", columns[1]);
            }))
        // Write the rows to BigQuery
        .apply(BigQueryIO.writeTableRows()
            .to(String.format("%s:%s.%s",
                options.getProjectId(),
                options.getDatasetName(),
                options.getTableName()))
            .withCreateDisposition(CreateDisposition.CREATE_NEVER)
            .withWriteDisposition(WriteDisposition.WRITE_APPEND)
            .withMethod(Write.Method.STORAGE_WRITE_API)
            // For exactly-once processing, set the triggering frequency.
            .withTriggeringFrequency(Duration.standardSeconds(5)))
        // Get the collection of write errors.
        .getFailedStorageApiInserts()
        .apply(MapElements.into(TypeDescriptors.strings())
            // Process each error. In production systems, it's useful to write the errors to
            // another destination, such as a dead-letter table or queue.
            .via(
                x -> {
                  System.out.println("Failed insert: " + x.getErrorMessage());
                  System.out.println("Row: " + x.getRow());
                  return "";
                }));
    pipeline.run();
  }
}
```

## Options / Props

### Performance (Java SDK 2.49.0, one `e2-standard2` worker, no Runner v2; 100 M records, 1 kB, 1 column)

| 100 M records \| 1 kB \| 1 column | Throughput (bytes) | Throughput (elements) |
|---|---|---|
| [Storage Write](https://github.com/apache/beam/blob/release-2.50.0/it/google-cloud-platform/src/test/java/org/apache/beam/it/gcp/bigquery/BigQueryIOLT.java#L223) | 55 MBps | 54,000 elements per second |
| [Avro Load](https://github.com/apache/beam/blob/release-2.50.0/it/google-cloud-platform/src/test/java/org/apache/beam/it/gcp/bigquery/BigQueryIOLT.java#L194) | 78 MBps | 77,000 elements per second |
| [Json Load](https://github.com/apache/beam/blob/release-2.50.0/it/google-cloud-platform/src/test/java/org/apache/beam/it/gcp/bigquery/BigQueryIOLT.java#L201) | 54 MBps | 53,000 elements per second |

## Notes
- Corrected from the official docs: the source's `BigQueryStreamExactlyOnce` example declares `public static PipelineResult main(String[] args)` and ends with `return pipeline.run();`. The Java launcher only starts a `public static void main(String[] args)` method, so the class could not be run as written; the example here declares `void main` and calls `pipeline.run();`.

- `BigQueryIO` write methods:
  - `STORAGE_WRITE_API`: Direct writes to BigQuery storage using the Storage Write API (gRPC); combines streaming ingestion and batch loading; helps achieve exactly-once semantics
  - `STORAGE_API_AT_LEAST_ONCE`: Storage Write API (gRPC) with at-least-once semantics; lower latency for most pipelines; duplicate writes possible
  - `FILE_LOADS`: Writes staging files to Cloud Storage, then runs a BigQuery load job. Default for bounded `PCollections` (most batch pipelines)
  - `STREAMING_INSERTS`: Legacy streaming API with best-effort deduplication (some duplicates possible). Default for unbounded `PCollections`, but not recommended for new projects
- Parallelism:
  - `FILE_LOADS` and `STORAGE_WRITE_API`, streaming: Connector shards data into files or streams; call `withAutoSharding` (recommended)
  - `FILE_LOADS`, batch: Writes partitioned files, loaded into BigQuery in parallel
  - `STORAGE_WRITE_API`, batch: Each worker creates one or more streams, determined by the total number of shards
  - `STORAGE_API_AT_LEAST_ONCE`: One default write stream; multiple workers append to it
- Tuning methods:
  - `withAvroFormatFunction`: Use Avro for file loads (typically outperforms JSON)
  - `withLoadJobProjectId`: Run load jobs in a project other than the Dataflow job's project
  - `useBeamSchema`: Java: convert between Beam `Row` and BigQuery `TableRow` automatically
  - `withMaxBytesPerPartition`: Smaller load jobs for tables with thousands of fields
  - `withNumStorageWriteApiStreams`: Number of write streams for `STORAGE_WRITE_API`
  - `withNumFileShards`: Number of file shards for `FILE_LOADS`
  - `retryTransientErrors`: Recommended retry policy for streaming inserts (via `withFailedInsertRetryPolicy`)
  - `getFailedStorageApiInserts`: `WriteResult` method returning rows the Storage Write API could not write
- If you run in at-least-once streaming mode, set the write method to `STORAGE_API_AT_LEAST_ONCE`; `FILE_LOADS` is incompatible with at-least-once streaming mode.
- Load jobs use the shared BigQuery slot pool (free, capacity not guaranteed) or reserved slots; to use reserved slots, run the load job in a project with a reservation assignment of type `PIPELINE`.
- Streaming pipelines using file loads require windowing (no global window), BigQuery loads files best-effort on the shared slot pool (significant delay possible), and a failed load job (for example bad data or schema mismatch) fails the entire pipeline.
- Batch: try `FILE_LOADS` first for large pipelines. `STORAGE_WRITE_API` in batch is likely to exceed quota at large scale (1,000+ vCPUs) or with concurrent pipelines, because Apache Beam does not throttle the number of write streams. Small to medium pipelines (under 1,000 vCPUs) might benefit from `STORAGE_WRITE_API`, for example for a dead letter queue.
- Storage Write API (gRPC) streams can be exhausted with auto-sharding plus autoscaling and many destinations in long-running jobs; the source suggests `STORAGE_WRITE_API_AT_LEAST_ONCE` for this. The source writes both `STORAGE_API_AT_LEAST_ONCE` and `STORAGE_WRITE_API_AT_LEAST_ONCE`; the connector enum value in the methods list is `STORAGE_API_AT_LEAST_ONCE`.
- Row-level errors: with the Storage Write API, failed rows go to a separate `PCollection` (send to a dead-letter queue or table). With `FILE_LOADS` a load error fails the load job and the pipeline throws a runtime exception; the connector does not return individual failed rows.
- Use Google Cloud metrics to monitor Storage Write API (gRPC) quota usage.
- The source also shows two more Java examples (write to an existing table with `CREATE_NEVER` / `WRITE_APPEND`, and write to a new or existing table with `CREATE_IF_NEEDED` plus a schema); they were left out to stay within the size budget. Authentication uses Application Default Credentials. The example in the page above intentionally includes an invalid row (`Dylan,Invalid value`) to show the failed-insert path.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/write-to-bigquery (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Not defined in the source: the Java examples register and use `ExamplePipelineOptions`, a custom options interface that the source page neither defines nor links to. To run them, define a `public interface ExamplePipelineOptions` with the getters and setters the examples call (`getProjectId()`, `getDatasetName()`, `getTableName()`; for example `String getProjectId(); void setProjectId(String value);`). The exactly-once example also calls `options.setStreaming(true)`, which is declared by `org.apache.beam.sdk.options.StreamingOptions` (`public interface StreamingOptions extends ApplicationNameOptions, PipelineOptions` with `void setStreaming(boolean value)` in the Beam Java SDK source, https://github.com/apache/beam/blob/v2.60.0/sdks/java/core/src/main/java/org/apache/beam/sdk/options/StreamingOptions.java, retrieved 2026-11-28), so for that example the interface must extend `StreamingOptions` (`public interface ExamplePipelineOptions extends StreamingOptions`); for the other examples `extends PipelineOptions` is enough, as described for custom options on https://docs.cloud.google.com/dataflow/docs/guides/setting-pipeline-options (the `MyOptions` example there). The interface is not part of the Beam SDK.

## Related

- [read-from-bigquery.md](./read-from-bigquery.md)
- [managed-io.md](./managed-io.md)
- [exactly-once.md](./exactly-once.md)

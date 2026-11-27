---
source: https://docs.cloud.google.com/dataflow/docs/guides/read-from-bigquery
---

# Read from BigQuery in Dataflow

Apache Beam connectors read BigQuery tables and query results into Dataflow pipelines for batch or streaming processing. Use Managed I/O for standard workloads (it performs direct table reads, which offer the best read performance) or the `BigQueryIO` connector for advanced tuning.

## Signature / Usage

### Column projection and row filtering with Managed I/O (Java)

Reads the `"user_name"` and `"age"` columns and keeps only rows matching `"age > 18"`.

```java
import com.google.common.collect.ImmutableMap;
import java.util.List;
import org.apache.beam.sdk.Pipeline;
import org.apache.beam.sdk.managed.Managed;
import org.apache.beam.sdk.options.PipelineOptionsFactory;
import org.apache.beam.sdk.transforms.MapElements;
import org.apache.beam.sdk.values.Row;
import org.apache.beam.sdk.values.TypeDescriptors;

public class BigQueryReadWithProjectionAndFiltering {
  public static void main(String[] args) {
    // Parse the pipeline options passed into the application. Example:
    //   --projectId=$PROJECT_ID --datasetName=$DATASET_NAME --tableName=$TABLE_NAME
    // For more information, see https://beam.apache.org/documentation/programming-guide/#configuring-pipeline-options
    PipelineOptionsFactory.register(ExamplePipelineOptions.class);
    ExamplePipelineOptions options = PipelineOptionsFactory.fromArgs(args)
        .withValidation()
        .as(ExamplePipelineOptions.class);

    String tableSpec = String.format("%s:%s.%s",
        options.getProjectId(),
        options.getDatasetName(),
        options.getTableName());

    ImmutableMap<String, Object> config = ImmutableMap.<String, Object>builder()
        .put("table", tableSpec)
        .put("row_restriction", "age > 18")
        .put("fields", List.of("user_name", "age"))
        .build();

    // Create a pipeline and apply transforms.
    Pipeline pipeline = Pipeline.create(options);
    pipeline
        .apply(Managed.read(Managed.BIGQUERY).withConfig(config)).getSinglePCollection()
        .apply(MapElements
            .into(TypeDescriptors.strings())
            // Access individual fields in the row.
            .via((Row row) -> {
              String output = String.format("Name: %s, Age: %s%n",
                  row.getString("user_name"),
                  row.getInt64("age"));
              System.out.println(output);
              return output;
            }));
    pipeline.run().waitUntilFinish();
  }
}
```

### Read `TableRow` objects with `BigQueryIO` and direct table reads (Java)

`readTableRows` returns a `PCollection` of `TableRow` (a map of key-value pairs per row). Integer values are encoded as strings to match BigQuery's exported JSON format. To use an export job instead of direct reads, omit `withMethod`.

```java
import com.google.api.services.bigquery.model.TableRow;
import org.apache.beam.sdk.Pipeline;
import org.apache.beam.sdk.io.gcp.bigquery.BigQueryIO;
import org.apache.beam.sdk.io.gcp.bigquery.BigQueryIO.TypedRead.Method;
import org.apache.beam.sdk.options.PipelineOptionsFactory;
import org.apache.beam.sdk.transforms.MapElements;
import org.apache.beam.sdk.values.TypeDescriptor;

public class BiqQueryReadTableRows {
  public static void main(String[] args) {
    // Parse the pipeline options passed into the application. Example:
    //   --projectId=$PROJECT_ID --datasetName=$DATASET_NAME --tableName=$TABLE_NAME
    // For more information, see https://beam.apache.org/documentation/programming-guide/#configuring-pipeline-options
    PipelineOptionsFactory.register(ExamplePipelineOptions.class);
    ExamplePipelineOptions options = PipelineOptionsFactory.fromArgs(args)
        .withValidation()
        .as(ExamplePipelineOptions.class);

    // Create a pipeline and apply transforms.
    Pipeline pipeline = Pipeline.create(options);
    pipeline
        // Read table data into TableRow objects.
        .apply(BigQueryIO.readTableRows()
            .from(String.format("%s:%s.%s",
                options.getProjectId(),
                options.getDatasetName(),
                options.getTableName()))
            .withMethod(Method.DIRECT_READ)
        )
        // The output from the previous step is a PCollection<TableRow>.
        .apply(MapElements
            .into(TypeDescriptor.of(TableRow.class))
            // Use TableRow to access individual fields in the row.
            .via((TableRow row) -> {
              var name = (String) row.get("user_name");
              var age = (String) row.get("age");
              System.out.printf("Name: %s, Age: %s%n", name, age);
              return row;
            }));
    pipeline.run().waitUntilFinish();
  }
}
```

## Options / Props

### Performance (Java SDK 2.49.0, one `e2-standard2` worker, no Portable Runner; 100 M records, 1 kB, 1 column)

| 100 M records \| 1 kB \| 1 column | Throughput (bytes) | Throughput (elements) |
|---|---|---|
| [Storage Read](https://github.com/apache/beam/blob/release-2.50.0/it/google-cloud-platform/src/test/java/org/apache/beam/it/gcp/bigquery/BigQueryIOLT.java#L223) | 120 MBps | 88,000 elements per second |
| [Avro Export](https://github.com/apache/beam/blob/release-2.50.0/it/google-cloud-platform/src/test/java/org/apache/beam/it/gcp/bigquery/BigQueryIOLT.java#L194) | 105 MBps | 78,000 elements per second |
| [Json Export](https://github.com/apache/beam/blob/release-2.50.0/it/google-cloud-platform/src/test/java/org/apache/beam/it/gcp/bigquery/BigQueryIOLT.java#L201) | 110 MBps | 81,000 elements per second |

## Notes

- `BigQueryIO` read options:
  - Export job (default): `BigQueryIO` runs a BigQuery export job that writes table data to Cloud Storage, then reads from Cloud Storage. No additional cost, but export jobs have limits. Set the `--tempLocation` pipeline option to a Cloud Storage bucket for the exported files
  - Direct table reads: Uses the BigQuery Storage Read API and skips the export step; faster. Call `withMethod(Method.DIRECT_READ)`. Charged for Storage Read API usage; subject to Storage Read API quota limits
- Serialization methods:
  - Avro-formatted records: `read(SerializableFunction)`; you supply a function that parses `SchemaAndRecord` into a custom type
  - `TableRow` objects: `readTableRows`; convenient but generally lower performance than Avro
- Managed I/O BigQuery read configuration used above:
  - `table`: the table spec (`tableSpec` in the example)
  - `row_restriction`: `age > 18`
  - `fields`: list of column names (`List.of("user_name", "age")` in the example)
  - `query`: SQL query string (read a query result, view or materialized view)
- Parallelism: direct reads produce a dynamic number of streams based on the size of the export request, read in parallel; for export jobs BigQuery decides how many files are written and the connector reads them in parallel.
- With the Storage Read API you might see lease expiration and session timeout errors (`DEADLINE_EXCEEDED`, `Server Unresponsive`, `StatusCode.FAILED_PRECONDITION` on a session stream), usually in pipelines that run longer than 6 hours. To mitigate, switch to file exports.
- Parsing functions fail if they do not match the table schema: named columns must exist, types must be compatible, and nullable columns must be handled.
- The performance figures come from simple batch pipelines on the Java SDK, are only for comparing connectors, and are not representative of real-world pipelines or other SDKs.
- The source also shows a Managed I/O query-result example (Java) and an Avro-record `BigQueryIO` example (Java); both were left out to stay within the size budget. Authentication uses Application Default Credentials.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/read-from-bigquery (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Not defined in the source: the Java examples register and use `ExamplePipelineOptions`, a custom options interface that the source page neither defines nor links to. To run them, define a `public interface ExamplePipelineOptions extends PipelineOptions` with the getters and setters the examples call (`getProjectId()`, `getDatasetName()`, `getTableName()`; for example `String getProjectId(); void setProjectId(String value);`), as described for custom options on https://docs.cloud.google.com/dataflow/docs/guides/setting-pipeline-options (the `MyOptions` example there). The interface is not part of the Beam SDK.

## Related

- [write-to-bigquery.md](./write-to-bigquery.md)
- [managed-io.md](./managed-io.md)

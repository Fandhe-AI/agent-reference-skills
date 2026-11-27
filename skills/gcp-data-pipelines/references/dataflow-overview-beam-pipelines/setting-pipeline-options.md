---
source: https://docs.cloud.google.com/dataflow/docs/guides/setting-pipeline-options
---

# Set Dataflow pipeline options

How to set pipeline options that configure how and where a Dataflow job runs and which resources it uses, in the Apache Beam SDKs for Java, Python and Go, with the gcloud CLI, and with the REST API. Pipeline execution is separate from your Beam program's execution: the program constructs a pipeline for deferred execution by a runner (the Dataflow runner or the direct runner).

## Signature / Usage

Options can be set programmatically (by creating and modifying a `PipelineOptions` object; in Java use `PipelineOptionsFactory.fromArgs`) or on the command line.

### Command line (Java)

```bash
mvn -Pdataflow-runner compile exec:java \
  -Dexec.mainClass=org.apache.beam.examples.WordCount \
  -Dexec.args="--project=PROJECT_ID \
  --gcpTempLocation=gs://BUCKET_NAME/temp/ \
  --output=gs://BUCKET_NAME/output \
  --runner=DataflowRunner \
  --region=REGION"
```

### Command line (Python)

```bash
python -m apache_beam.examples.wordcount \
  --region DATAFLOW_REGION \
  --input gs://dataflow-samples/shakespeare/kinglear.txt \
  --output gs://STORAGE_BUCKET/results/outputs \
  --runner DataflowRunner \
  --project PROJECT_ID \
  --temp_location gs://STORAGE_BUCKET/tmp/
```

### Experimental options

The `experiments` option enables experimental or pre-GA Dataflow features (Java, Python and Go SDKs). This example sets the boot disk size to 80 GB.

Adapted (not in the official docs): `setExperiments` takes a `List<String>`, so the value is passed as `Arrays.asList("streaming_boot_disk_size_gb=80")`, and the `import java.util.Arrays;` line it needs is added (two changes in this fragment; see Notes).

```java
import java.util.Arrays;

options.setExperiments(Arrays.asList("streaming_boot_disk_size_gb=80"));
```

```python
beam_options = PipelineOptions(
  beam_args,
  experiments=['streaming_boot_disk_size_gb=80'])
```

```text
--experiments=streaming_boot_disk_size_gb=80
```

In a template, use `--additional-experiments`.

Adapted (not in the official docs): added the required `--gcs-location` flag and `--region`, which the source omitted (gcloud 593.0.0 help), and replaced the `EXPERIMENT[,...]` elision with a single `EXPERIMENT`; separate several experiments with commas.

```bash
gcloud dataflow jobs run JOB_NAME --gcs-location=GCS_LOCATION --region=REGION --additional-experiments=EXPERIMENT
```

Adapted (not in the official docs): added the required `--template-file-gcs-location` flag and `--region`, and replaced the `EXPERIMENT[,...]` elision with a single `EXPERIMENT`.

```bash
gcloud dataflow flex-template run JOB_NAME --template-file-gcs-location=TEMPLATE_FILE_GCS_LOCATION --region=REGION --additional-experiments=EXPERIMENT
```

### Required options for Dataflow (programmatic)

Java:

```java
// Create and set your PipelineOptions.
DataflowPipelineOptions options = PipelineOptionsFactory.as(DataflowPipelineOptions.class);

// For cloud execution, set the Google Cloud project, staging location,
// and set DataflowRunner.
options.setProject("my-project-id");
options.setStagingLocation("gs://my-bucket/binaries");
options.setRunner(DataflowRunner.class);

// Create the Pipeline with the specified options.
Pipeline p = Pipeline.create(options);
```

Python:

```python
import argparse

import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions

parser = argparse.ArgumentParser()
# parser.add_argument('--my-arg', help='description')
args, beam_args = parser.parse_known_args()

# Create and set your PipelineOptions.
# For Cloud execution, specify DataflowRunner and set the Cloud Platform
# project, job name, temporary files location, and region.
# For more information about regions, check:
# https://cloud.google.com/dataflow/docs/concepts/regional-endpoints
beam_options = PipelineOptions(
    beam_args,
    runner='DataflowRunner',
    project='my-project-id',
    job_name='unique-job-name',
    temp_location='gs://my-bucket/temp',
    region='us-central1')
# Note: Repeatable options like dataflow_service_options or experiments must
# be specified as a list of string(s).
# e.g. dataflow_service_options=['enable_prime']

# Create the Pipeline with the specified options.
with beam.Pipeline(options=beam_options) as pipeline:
  pass  # build your pipeline here.
```

### Command-line options in code (Java and Python)

Adapted (not in the official docs): `fromArgs(...).withValidation()` returns a builder, so `.as(MyOptions.class)` is added, as in the registration example later on this page.

```java
// Set your PipelineOptions to the specified command-line options
MyOptions options = PipelineOptionsFactory.fromArgs(args).withValidation().as(MyOptions.class);

// Create the Pipeline with the specified options.
Pipeline p = Pipeline.create(options);
```

```python
# Use Python argparse module to parse custom arguments
import argparse

import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions

# For more details on how to use argparse, take a look at:
#   https://docs.python.org/3/library/argparse.html
parser = argparse.ArgumentParser()
parser.add_argument(
    '--input-file',
    default='gs://dataflow-samples/shakespeare/kinglear.txt',
    help='The file path for the input text to process.')
parser.add_argument(
    '--output-path', required=True, help='The path prefix for output files.')
args, beam_args = parser.parse_known_args()

# Create the Pipeline with remaining arguments.
beam_options = PipelineOptions(beam_args)
with beam.Pipeline(options=beam_options) as pipeline:
  lines = (
      pipeline
      | 'Read files' >> beam.io.ReadFromText(args.input_file)
      | 'Write files' >> beam.io.WriteToText(args.output_path))
```

### Custom pipeline options

Java:

```java
public interface MyOptions extends PipelineOptions {
  @Description("My custom command line argument.")
  @Default.String("DEFAULT")
  String getMyCustomOption();
  void setMyCustomOption(String myCustomOption);
}
```

```java
PipelineOptionsFactory.register(MyOptions.class);
MyOptions options = PipelineOptionsFactory.fromArgs(args)
                                          .withValidation()
                                          .as(MyOptions.class);
```

Python:

```python
from apache_beam.options.pipeline_options import PipelineOptions

class MyOptions(PipelineOptions):
  @classmethod
  def _add_argparse_args(cls, parser):
    parser.add_argument(
        '--input',
        default='gs://dataflow-samples/shakespeare/kinglear.txt',
        help='The file path for the input text to process.')
    parser.add_argument(
        '--output', required=True, help='The path prefix for output files.')

```

## Notes

- Required options to run on Dataflow:
  - Java: `project`; `runner` (must be `DataflowRunner`); `gcpTempLocation` (Cloud Storage path for most temporary files; the bucket must already exist; falls back to `tempLocation`; if neither is set Dataflow creates a new bucket)
  - Python: `project`; `region`; `runner` (must be `DataflowRunner`); `temp_location`
  - Go: `project`; `region`; `runner` (must be `dataflow`); `staging_location`
- Placeholders:
  - `PROJECT_ID`: Your Google Cloud project ID.
  - `BUCKET_NAME` / `STORAGE_BUCKET`: The Cloud Storage bucket name.
  - `REGION` / `DATAFLOW_REGION`: A Dataflow region such as `us-central1` or `europe-west1`. The `--region` flag overrides the default region set in the metadata server, your local client, or environment variables.
- Execution modes:
  - Java: Typically asynchronous. To wait, set `DataflowRunner` and call `pipeline.run().waitUntilFinish()`.
  - Python: Typically asynchronous. To block, call `wait_until_finish()` on the `PipelineResult` returned from the runner's `run()`.
  - Go: Synchronous by default. To not block, start the job in a Go routine or use the `--async` flag (`jobopts` package).
- Classic templates that accept pipeline options must use the `ValueProvider` interface in pipeline code.
- Python: if the pipeline uses an unbounded data source such as Pub/Sub you must set the `streaming` option to true; Java and Go run in streaming mode automatically. Streaming jobs use a Compute Engine machine type with 2 or more vCPUs by default. For unbounded sources and sinks you must pick a windowing strategy before any aggregation such as `GroupByKey`.
- Go: setting pipeline options programmatically with `PipelineOptions` is not supported; use Go command-line arguments (`flag.Set()` and the `flag` package; parse options before `beam.Init()`). Java can read options in a `DoFn` with `ProcessContext.getPipelineOptions`; this is not supported in the Python SDK; Go uses `beam.PipelineOptions`.
- Local execution: `DirectRunner` / `direct` is the default runner; in Java, include `DirectRunner` as a dependency or on the classpath. Local datasets must fit in local memory.
- Typing `Ctrl+C` does not cancel a Dataflow job; the service keeps running it. Cancel it from the monitoring interface or the Dataflow command-line interface (destructive: try in a disposable project first).
- Dataflow jobs use Cloud Storage for temporary files; turn off soft delete on those buckets to avoid unnecessary storage costs.
- Java custom options: register the interface with `PipelineOptionsFactory` so `--help` lists it and validation checks compatibility; the pipeline then accepts `--myCustomOption=value`.
- The `PipelineOptions` copy is sent to each worker when Dataflow runs the pipeline.
- Other options (worker, networking, execution) for `gcloud dataflow jobs run`, `gcloud dataflow flex-template run` and `gcloud dataflow yaml run` are set with command-line flags; for the REST API see `projects.locations.jobs.create`, `projects.locations.templates.create` and `projects.locations.flexTemplates.launch`.
- Omitted: the Go code blocks (the source also shows Go command-line, flag and `go func()` examples), Java local example, and Java-only `fromArgs` prose.
- Omitted: the Python "launch locally" example (`args = beam_options.view_as(MyOptions)` followed by `beam.io.ReadFromText(args.input)`), because `MyOptions` is not defined in that block; the source defines it only in the separate custom options example shown above.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/setting-pipeline-options (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the Java example is `options.setExperiments("streaming_boot_disk_size_gb=80")`. In Apache Beam 2.60.0, `ExperimentalOptions` declares `List<String> getExperiments();` and `void setExperiments(@Nullable List<String> value);` (https://raw.githubusercontent.com/apache/beam/v2.60.0/sdks/java/core/src/main/java/org/apache/beam/sdk/options/ExperimentalOptions.java, retrieved 2026-11-28), so a `String` argument does not compile. The fragment passes `Arrays.asList(...)` and adds `import java.util.Arrays;`; it also ends the statement with `;`.
- Adapted from the official docs: Java `MyOptions options = PipelineOptionsFactory.fromArgs(args).withValidation();` assigned a builder to `MyOptions`; the later registration example in the same page uses `.as(MyOptions.class)`.
- Adapted from the official docs: the gcloud template commands `gcloud dataflow jobs run JOB_NAME --additional-experiments=EXPERIMENT[,...]` and `gcloud dataflow flex-template run JOB_NAME --additional-experiments=EXPERIMENT[,...]` lacked the required `--gcs-location` / `--template-file-gcs-location` flags (gcloud 593.0.0 help SYNOPSIS); `--region=REGION` was added (the help default is `us-central1`), and the `EXPERIMENT[,...]` list notation was replaced with a single `EXPERIMENT` (separate several experiments with commas).

## Related

- [pipeline-options.md](./pipeline-options.md)
- [service-options.md](./service-options.md)
- [deploying-a-pipeline.md](./deploying-a-pipeline.md)

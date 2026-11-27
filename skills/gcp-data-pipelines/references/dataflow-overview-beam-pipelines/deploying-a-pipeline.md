---
source: https://docs.cloud.google.com/dataflow/docs/guides/deploying-a-pipeline
---

# Deploy a Dataflow pipeline

Overview of running a pipeline locally or on Dataflow, preflight pipeline validation, and the operations and optimizations available for a deployed pipeline.

## Signature / Usage

### Run locally (Java)

```bash
  mvn compile exec:java \
      -Dexec.mainClass=org.apache.beam.examples.WordCount \
      -Dexec.args="--output=counts"
```

### Run locally (Python)

Adapted (not in the official docs): the source wrote `\ --output outputs` on one line, which passes a stray backslash argument; the command is split as in the Python quickstart.

```bash
python -m apache_beam.examples.wordcount \
  --output outputs
```

### Run on Dataflow (Java)

Run from your `word-count-beam` directory.

```bash
  mvn -Pdataflow-runner compile exec:java \
    -Dexec.mainClass=org.apache.beam.examples.WordCount \
    -Dexec.args="--project=PROJECT_ID \
    --gcpTempLocation=gs://BUCKET_NAME/temp/ \
    --output=gs://BUCKET_NAME/output \
    --runner=DataflowRunner \
    --region=REGION"
```

### Run on Dataflow (Python)

```bash
python -m apache_beam.examples.wordcount \
    --region DATAFLOW_REGION \
    --input gs://dataflow-samples/shakespeare/kinglear.txt \
    --output gs://STORAGE_BUCKET/results/outputs \
    --runner DataflowRunner \
    --project PROJECT_ID \
    --temp_location gs://STORAGE_BUCKET/tmp/
```

### Override preflight validation

Java:

```text
--dataflowServiceOptions=enable_preflight_validation=false
```

Python:

```text
--dataflow_service_options=enable_preflight_validation=false
```

Validation failures appear in the job logs with this text:

```text
The preflight pipeline validation failed for job JOB_ID.
```

## Notes

- Placeholders:
  - `PROJECT_ID`: Your Google Cloud project ID.
  - `BUCKET_NAME` / `STORAGE_BUCKET`: The Cloud Storage bucket name.
  - `REGION` / `DATAFLOW_REGION`: A Dataflow region, for example `us-central1` (Java) or `europe-west1` (Python). The `--region` flag overrides the default region set in the metadata server, your local client, or environment variables.
- Preflight validation checks:
  - Service Usage API: Whether the services needed to run the Dataflow job are enabled.
  - Cloud Resource Manager API: Whether you have the project-level configurations needed to run the job.
- Job optimizations and automatic tuning:
  - Parallelization and distribution: Dataflow automatically partitions data and distributes worker code to Compute Engine instances.
  - Fusion and combine optimizations: Dataflow builds an execution graph of your `PCollection`s and transforms and optimizes it; also optimizes costly operations such as aggregations.
  - Horizontal Autoscaling: Previously called Autoscaling; renamed with the introduction of Vertical Autoscaling.
  - Vertical Autoscaling: Automatic tuning of worker resources.
  - Dynamic work rebalancing: Redistributes work among workers during the job.
  - Streaming Engine: Moves streaming pipeline execution from the worker VMs (CPU, memory, Persistent Disk) to the Dataflow service backend.
  - FlexRS: Reduces batch processing costs with advanced scheduling, Dataflow Shuffle, and a combination of preemptible and regular VMs.
  - Shielded VM: Starting on June 1, 2022, the Dataflow service uses Shielded VM for all workers.
- Dataflow jobs use Cloud Storage to store temporary files. To avoid unnecessary storage costs, turn off soft delete on buckets that your Dataflow jobs use for temporary storage.
- When you run on Dataflow, Dataflow turns your Beam pipeline code into a Dataflow job and fully manages Compute Engine and Cloud Storage resources, spinning them up and down automatically.
- If the Service Usage API or Cloud Resource Manager API is enabled, validation runs; when a test finds problems Dataflow fails job submission early. Overriding validation launches the job despite validation errors, so use it deliberately.
- Corrected from the official docs: the Python local command was written `python -m apache_beam.examples.wordcount \ --output outputs` on one line; it is split as in the Python quickstart (create-pipeline-python.md).
- Python note from the source: this example runs the pipeline using a module file; for other Python implementations see Command line and environment in the Python documentation.
- You can set pipeline options in your pipeline code, manage dependencies (see the Manage pipeline dependencies page), monitor the job with the monitoring interface or the Dataflow command-line interface, and use SSH on worker VMs from the Console; after the job completes or fails Dataflow shuts down and cleans up the VMs.
- The source also shows the Go variants of the run commands and the Go preflight option; the Go run commands are omitted here (the local Go command in the source has the same single-line `\ --output outputs` continuation problem).
- Source: https://docs.cloud.google.com/dataflow/docs/guides/deploying-a-pipeline (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-pipeline-python.md](./create-pipeline-python.md)
- [pipeline-lifecycle.md](./pipeline-lifecycle.md)
- [setting-pipeline-options.md](./setting-pipeline-options.md)
- [service-options.md](./service-options.md)

---
source: https://docs.cloud.google.com/dataflow/docs/overview
---

# Dataflow overview

Dataflow is a Google Cloud service that provides unified stream and batch data processing at scale. You use it to create data pipelines that read from one or more sources, transform the data, and write it to a destination. It is a fully managed service built on the open source Apache Beam project.

## Signature / Usage

### Run an Apache Beam pipeline on the Dataflow runner

Specify the Dataflow runner; the runner uploads your executable code and dependencies to a Cloud Storage bucket and creates a Dataflow job, and Dataflow then allocates a pool of VMs to execute the pipeline.

```bash
python -m apache_beam.examples.wordcount \
    --region DATAFLOW_REGION \
    --input gs://dataflow-samples/shakespeare/kinglear.txt \
    --output gs://STORAGE_BUCKET/results/outputs \
    --runner DataflowRunner \
    --project PROJECT_ID \
    --temp_location gs://STORAGE_BUCKET/tmp/
```

### Typical use cases

- Data movement: data ingestion or replication across subsystems.
- ETL (extract-transform-load) workflows that ingest data into a data warehouse such as BigQuery.
- Backend support for business intelligence (BI) dashboards.
- Real-time machine learning (ML) analysis of streaming data.
- Sensor data processing or log data processing at scale.

### Ways to create and execute pipelines

- Write code using the Apache Beam SDKs (Java, Python and Go SDKs, plus multi-language pipelines).
- Deploy a Dataflow template (predefined pipeline). Google also provides a library of templates for common scenarios; some support JavaScript user-defined functions (UDFs).
- Use JupyterLab notebooks to develop and run pipelines iteratively.

### Example ETL and BI flow

1. Pub/Sub ingests data from an external system.
2. Dataflow reads the data from Pub/Sub and writes it to BigQuery, optionally transforming or aggregating it.
3. BigQuery acts as a data warehouse for ad hoc queries.
4. Looker provides real-time BI insights from the data stored in BigQuery.

## Notes

- Exactly-once processing of every record is the default. For streaming pipelines that can tolerate duplicates, at-least-once mode can reduce cost and improve latency.
- Dataflow allocates a pool of worker VMs per job and deletes them automatically when the job completes or is cancelled; you are billed for the compute resources the job uses (see the Dataflow pricing page; prices are not copied here).
- Dataflow can autoscale by adding or removing worker VMs and can dynamically rebalance work among the VMs.
- A pipeline defined in Apache Beam does not specify how it is executed; a runner does that. The same pipeline can later run on another runner such as Apache Flink or Apache Spark without rewriting the pipeline code.
- Monitoring: the Dataflow monitoring interface in the Google Cloud console shows a graph of the pipeline, execution details per stage, and profiling of CPU usage and memory allocation.
- The source also shows a diagram and links to the Job builder and template quickstarts (Console).
- Snippet taken from https://docs.cloud.google.com/dataflow/docs/guides/deploying-a-pipeline
- Source: https://docs.cloud.google.com/dataflow/docs/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [beam-programming-model.md](./beam-programming-model.md)
- [create-pipeline-python.md](./create-pipeline-python.md)
- [deploying-a-pipeline.md](./deploying-a-pipeline.md)
- [pipeline-lifecycle.md](./pipeline-lifecycle.md)

---
source: https://docs.cloud.google.com/dataflow/docs/guides/monitoring-overview
---

# Dataflow monitoring interface overview

The Dataflow monitoring interface in the Google Cloud console lets you see and interact with Dataflow jobs: list running, completed and failed jobs, view a graphical representation of a job's stages, view job metric graphs (data freshness, resource utilization, I/O requests), monitor the estimated cost, view pipeline logs, identify steps that cause lag and latency in sources and sinks, and understand pipeline errors.

## Signature / Usage

### List jobs from the command line

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/jobs/list (gcloud 593.0.0 help)

```bash
gcloud dataflow jobs list --region="europe-west1"
```

## Notes

- Monitoring interface components:
  - Project monitoring dashboard: A dashboard that monitors your Dataflow jobs at the project level.
  - Jobs list: A list of all running Dataflow jobs and all jobs run within the last 30 days, along with their status, region, elapsed time, and other information.
  - Job graph: A graphical representation of a pipeline, with a job summary, a job log, and information about each step.
  - Execution details: The execution stages of a job, data freshness for streaming jobs, and worker progress for batch jobs.
  - Job metrics: Charts that display metrics over the duration of a job.
  - Estimated cost: The estimated cost of a job, based on resource usage metrics.
  - Recommendations: Recommendations for improving job performance, reducing cost, and troubleshooting errors.
  - Autoscaling: Charts that help you understand the autoscaling behavior of streaming jobs.
  - Turnkey alerts: Pre-configured alert policies for streaming jobs that monitor backlog processing time and resource utilization.
  - Pipeline logs: Logs emitted by your pipeline and by the Dataflow service.
  - Data sampling: A tool that lets you observe sampled data at each step of a pipeline.
- Source: https://docs.cloud.google.com/dataflow/docs/guides/monitoring-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/jobs/list (gcloud 593.0.0 help); the overview page itself has no code block.
- Job data is sometimes intermittently unavailable; when data is missing, gaps appear in the job monitoring charts.
- The source suggests next steps: enable turnkey alerts for streaming jobs, use Cloud Monitoring for custom alerts and Dataflow metrics (see the `gcp-observability` skill for Cloud Monitoring itself), read about building production-ready data pipelines, and troubleshoot your pipeline.

## Related

- [job-graph.md](./job-graph.md)
- [lineage.md](./lineage.md)

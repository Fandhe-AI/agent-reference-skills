---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/workflow-schedule-solutions
---

# Workflow scheduling solutions

Google Cloud options for scheduling Managed Service for Apache Spark workflow templates: the workflow templates themselves, Cloud Scheduler, Cloud Run functions (formerly Cloud Functions) and Managed Airflow (Cloud Composer).

## Signature / Usage

Instantiate a template, the action each scheduler triggers (snippet taken from https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/use-workflows):

```bash
gcloud dataproc workflow-templates instantiate TEMPLATE_ID \
    --region=REGION
```

## Notes

- Workflow templates: a reusable workflow configuration that defines a graph of jobs with information on where to run them; a flexible and easy-to-use mechanism for managing and executing workflows.
- Cloud Scheduler: a fully managed enterprise-grade cron job scheduler for virtually any job, including batch, big data jobs and cloud infrastructure operations, with simple time-based scheduling (for example daily or hourly) and no code to write. Advantages: time-based instantiation of workflow templates based on familiar cron expressions; no code to write. Tutorial: https://docs.cloud.google.com/managed-spark/docs/tutorials/workflow-scheduler
- Cloud Run functions (the source's heading is "Cloud Functions"): a lightweight compute solution for single-purpose, stand-alone functions that respond to cloud events without managing a server or runtime environment; it can launch workflows in response to Pub/Sub events or file changes in Cloud Storage, and can be used with Cloud Scheduler for workflows that need time-based parameters. Advantages: workflow instantiation in response to data events such as new files in Cloud Storage or Pub/Sub events; minimal coding with the Go, Node.js or Python client libraries; dynamically generated workflows and workflow parameters. Tutorial: https://docs.cloud.google.com/managed-spark/docs/tutorials/workflow-function
- Managed Airflow (the source's heading is "Cloud Composer"): a managed Apache Airflow service to create, schedule, monitor and manage workflows. Advantages: time- and event-based scheduling; simplified calls to Managed Service for Apache Spark using operators; dynamically generated workflows and workflow parameters; data flows that span multiple Google Cloud products. Tutorial: [workflow-composer.md](./workflow-composer.md).
- The Cloud Scheduler and Cloud Run functions tutorials are separate pages outside this category.
- Cloud Composer is now Managed Service for Apache Airflow ("Managed Airflow"); the gcloud group stays `composer`. Formerly Dataproc; the gcloud group stays `dataproc`.
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/use-workflows
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/workflow-schedule-solutions (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [use-workflows.md](./use-workflows.md)
- [workflow-composer.md](./workflow-composer.md)

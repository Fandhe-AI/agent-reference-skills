---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/overview
---

# Workflow templates overview

The Managed Service for Apache Spark WorkflowTemplates API provides a mechanism for managing and executing workflows. A Workflow Template is a reusable workflow configuration that defines a graph of jobs with information on where to run them. Instantiating a template launches a Workflow, an operation that runs a Directed Acyclic Graph (DAG) of jobs on a cluster.

## Signature / Usage

Instantiate a template (snippet taken from https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/use-workflows):

```bash
gcloud dataproc workflow-templates instantiate TEMPLATE_ID \
    --region=REGION
```

## Notes

- Managed cluster: the workflow creates an "ephemeral" cluster to run the workflow jobs, then deletes the cluster when the workflow is finished.
- Cluster selector: the workflow runs on an existing cluster that matches all of the specified user labels previously attached to the cluster. If multiple clusters match all labels, the service selects the cluster with the most YARN available memory to run all workflow jobs. The selected cluster is not deleted at the end of the workflow.
- Parameterized: define parameters in the template, then pass different values for each run, so the template is not edited per run.
- Inline: instantiated with the `gcloud` command and workflow template YAML files, or with the `InstantiateInline` API; inline workflows do not create or modify workflow template resources.
- Workflows suit complex job flows: a job can depend on others so it starts only after its dependencies complete successfully.
- Use cases: automation of repetitive tasks (frequently used cluster configurations and jobs); a transactional fire-and-forget API model that replaces creating the cluster, submitting jobs, polling and deleting the cluster, with a single token to track progress from cluster creation to deletion, automated error handling and recovery, and simpler integration with Cloud Run functions and Managed Service for Apache Airflow; ephemeral (managed) clusters that run a single workload and cluster selectors that repeatedly run the same workload on longer-lived clusters without the amortized cost of creating and deleting clusters; granular IAM security, where creating clusters and submitting jobs require all-or-nothing IAM permissions but workflow templates use a per-template `workflowTemplates.instantiate` permission that does not depend on cluster or job permissions.
- Creating a workflow template does not create a cluster or submit jobs; the service creates or selects a cluster and runs the jobs when the template is instantiated.
- A workflow can select a specific cluster by matching the `goog-dataproc-cluster-name` label.
- Inline workflows can be useful for rapid prototyping or automation.
- For cluster selectors see https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/cluster-selectors; for inline workflows see https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/inline-workflows.
- Formerly called Dataproc workflow templates; the gcloud group stays `dataproc`.
- Snippet taken from https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/use-workflows
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [use-workflows.md](./use-workflows.md)
- [workflow-parameters.md](./workflow-parameters.md)
- [workflow-schedule-solutions.md](./workflow-schedule-solutions.md)
- [workflow-composer.md](./workflow-composer.md)

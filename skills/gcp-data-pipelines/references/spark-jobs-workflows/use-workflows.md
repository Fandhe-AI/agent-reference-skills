---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/use-workflows
---

# Use workflow templates

Set up and run a workflow by creating a workflow template, configuring a managed (ephemeral) cluster or selecting an existing cluster, adding jobs, and instantiating the template. This page also covers monitoring, terminating, updating and deleting workflows and templates.

## Signature / Usage

### Create a template

```bash
gcloud dataproc workflow-templates create TEMPLATE_ID \
    --region=REGION
```

### Configure a managed cluster

```bash
gcloud dataproc workflow-templates set-managed-cluster TEMPLATE_ID \
    --cluster-name=CLUSTER_NAME \
    --region=REGION \
    --master-machine-types="type=MACHINE_TYPE_1,rank=0" \
    --master-machine-types="type=MACHINE_TYPE_2,rank=1" \
    --worker-machine-types="type=PRIMARY_WORKER_MACHINE_TYPE_1,rank=0" \
    --worker-machine-types="type=PRIMARY_WORKER_MACHINE_TYPE_2,rank=1" \
    --num-workers=NUMBER \
    --service-account=SERVICE_ACCOUNT
```

### Add jobs

Add Hadoop job "foo" to the "my-workflow" template (pseudo-code; see Notes):

```text
gcloud dataproc workflow-templates add-job hadoop \
    --region=REGION \
    --step-id=foo \
    --workflow-template=my-workflow \
    -- space separated job args
```

Add job "bar", run after "foo" completes successfully:

```bash
gcloud dataproc workflow-templates add-job JOB_TYPE \
    --region=REGION \
    --step-id=bar \
    --start-after=foo \
    --workflow-template=my-workflow \
    -- space separated job args
```

Add job "baz", run after both "foo" and "bar" complete successfully:

```bash
gcloud dataproc workflow-templates add-job JOB_TYPE \
    --region=REGION \
    --step-id=baz \
    --start-after=foo,bar \
    --workflow-template=my-workflow \
    -- space separated job args
```

### Run a workflow

```bash
gcloud dataproc workflow-templates instantiate TEMPLATE_ID \
    --region=REGION
```

The command returns an operation ID. Example command and output:

```text
gcloud beta dataproc workflow-templates instantiate my-template-id \
    --region=us-central1
...
WorkflowTemplate [my-template-id] RUNNING
...
Created cluster: my-template-id-rg544az7mpbfa.
Job ID teragen-rg544az7mpbfa RUNNING
Job ID teragen-rg544az7mpbfa COMPLETED
Job ID terasort-rg544az7mpbfa RUNNING
Job ID terasort-rg544az7mpbfa COMPLETED
Job ID teravalidate-rg544az7mpbfa RUNNING
Job ID teravalidate-rg544az7mpbfa COMPLETED
...
Deleted cluster: my-template-id-rg544az7mpbfa.
WorkflowTemplate [my-template-id] DONE
```

### Monitor and list

```bash
gcloud dataproc operations describe OPERATION_ID \
    --region=REGION
```

```bash
gcloud dataproc operations list \
    --region=REGION \
    --filter="labels.goog-dataproc-operation-type=WORKFLOW AND status.state=RUNNING"
```

### Terminate a workflow

```bash
gcloud dataproc operations cancel OPERATION_ID \
    --region=REGION
```

### Delete a template

```bash
gcloud dataproc workflow-templates delete TEMPLATE_ID \
    --region=REGION
```

## Notes

- REST: create a template with `workflowTemplates.create` and a `WorkflowTemplate` (CMEK on workflow template job arguments: the `WorkflowTemplate.EncryptionConfig.kmsKey` field); configure a managed cluster with `WorkflowTemplatePlacement.ManagedCluster` in a `WorkflowTemplate` submitted with `workflowTemplates.create` or `workflowTemplates.update` (VM service account: `GceClusterConfig.serviceAccount`); add jobs with `WorkflowTemplate.OrderedJob` in a template submitted with create or update; run with `workflowTemplates.instantiate`; monitor with `operations.get`, list running workflows with `operations.list` and a label filter; terminate with `operations.cancel`; delete with `workflowTemplates.delete`.
- REST update: call `workflowTemplates.get` (returns the current template with the `version` field filled in with the current server version), edit the fetched template, then call `workflowTemplates.update`. As a guard against concurrent modifications, the update request must specify the current server version in the `workflowTemplate.version` field.
- gcloud updates: issue new `gcloud dataproc workflow-templates add-job`, `set-managed-cluster` or `set-cluster-selector` commands that reference an existing template ID.
- Flags: `--region` is the region where the template runs; `--kms-key` on `create` uses CMEK encryption on workflow template job arguments; for `--cluster-name` the service adds a suffix to ensure uniqueness; `--master-machine-types` / `--worker-machine-types` accept flexible VM ranked machine types for resiliency against resource unavailability; `--service-account` sets the VM service account for the managed cluster; `--step-id` is required for each job and must be unique within the workflow but not globally; `--start-after` takes the step IDs of jobs that must finish successfully first. `set-managed-cluster` uses flags inherited from `gcloud dataproc clusters create`, and `add-job` uses the job type and flags inherited from `gcloud dataproc jobs submit`.
- The `add-job hadoop` example is kept verbatim as text: it has neither `--class` nor `--jar`, and the gcloud 593.0.0 help for `gcloud dataproc workflow-templates add-job hadoop` requires exactly one of `--class=MAIN_CLASS` or `--jar=MAIN_JAR`; `space separated job args` stands for the job arguments. In the other two `add-job` examples `JOB_TYPE` stands for a job type such as `hadoop` or `spark`.
- All jobs run concurrently unless you specify job dependencies.
- The `--max-failures-per-hour` / `--max-failures-total` flags, the `maxFailuresPerHour` / `maxFailuresTotal` fields and the console **Max restarts per hour** option are not supported for workflow template jobs.
- A failure in any job fails the workflow: all concurrently executing jobs are failed and subsequent jobs are not started.
- Updates do not affect running workflows; the new template version applies only to new workflows.
- Ending a workflow cancels running workflow jobs and, if the workflow runs on a managed (ephemeral) cluster, deletes the managed cluster. Try cancel and delete operations in a disposable project first.
- The managed-cluster example repeats `--master-machine-types` and `--worker-machine-types` with different `rank` values. The gcloud 593.0.0 help documents each flag as `type=MACHINE_TYPE[,type=MACHINE_TYPE...][,rank=RANK]`, and its parser accepts the repeated form; `--num-workers=NUMBER` is an integer placeholder.
- Console: view existing templates and instantiated workflows on the Workflows page; the source also shows console steps for creating, running, monitoring, terminating, updating and deleting.
- Formerly called Dataproc; the gcloud group stays `dataproc`.
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/workflows/use-workflows (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [workflow-parameters.md](./workflow-parameters.md)
- [workflow-composer.md](./workflow-composer.md)
- [restartable-jobs.md](./restartable-jobs.md)

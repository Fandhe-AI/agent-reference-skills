---
source: https://docs.cloud.google.com/orchestration-pipelines/manage-orchestration-pipelines
---

# Manage orchestration pipelines

Manage orchestration pipelines deployed to runner environments with Google Cloud CLI commands: list and describe pipelines, deploy bundles, trigger manual runs, inspect run history and details, and pause or unpause scheduled runs. Once a run starts, all its tasks execute in the bundle version that started it, even if a newer version is deployed meanwhile.

## Signature / Usage

### View the list of pipelines

Run in the directory where `deployment.yaml` is located.

```bash
gcloud beta orchestration-pipelines list \
  --environment DEPLOYMENT_ENVIRONMENT \
  --bundle BUNDLE_NAME \
  --owner OWNER_NAME
```

```bash
gcloud beta orchestration-pipelines list \
  --environment example-deployment-environment \
  --bundle example-pipeline-bundle \
  --owner example-pipeline-owner
```

### View the detailed description of a pipeline

```bash
gcloud beta orchestration-pipelines describe \
  --environment DEPLOYMENT_ENVIRONMENT \
  --bundle BUNDLE_NAME \
  --pipeline PIPELINE_NAME
```

Adapted (not in the official docs): the official example under this heading calls `list` with `--pipeline`, which `list` does not accept; changed to `describe`, the command of the placeholder block above it.

```bash
gcloud beta orchestration-pipelines describe \
  --bundle example-pipeline-bundle \
  --pipeline example-pipeline \
  --environment example-deployment-environment
```

### Deploy a pipeline bundle

Adapted (not in the official docs): removed the trailing `\` line continuation after `--environment DEPLOYMENT_ENVIRONMENT`, which ends the command with a dangling backslash.

```bash
gcloud beta orchestration-pipelines deploy \
  --environment DEPLOYMENT_ENVIRONMENT
```

```bash
gcloud beta orchestration-pipelines deploy \
  --environment DEPLOYMENT_ENVIRONMENT \
  --local
```

### Trigger a manual run of a pipeline

The pipeline runs immediately, outside its defined schedule.

```bash
gcloud beta orchestration-pipelines trigger \
  --environment DEPLOYMENT_ENVIRONMENT \
  --bundle BUNDLE_NAME \
  --pipeline PIPELINE_NAME
```

### List run history of a pipeline

Includes runs across all previous pipeline versions.

```bash
gcloud beta orchestration-pipelines runs list \
  --environment DEPLOYMENT_ENVIRONMENT \
  --bundle BUNDLE_NAME \
  --pipeline PIPELINE_NAME
```

### List pipeline run details

```bash
gcloud beta orchestration-pipelines runs describe \
  --environment example-deployment-environment \
  --bundle example-pipeline-bundle \
  --pipeline example-pipeline \
  --run-id scheduled__2026-04-20T02:00:00+00:00
```

Example output:

```yaml
pipelineRuns:
- actions:
  - end_date: '2026-04-21T02:02:31.947672Z'
    execution_date: '2026-04-20T02:00:00Z'
    max_retries: 1
    metadata:
      airflow_dag_id: example-pipeline-bundle__v__33816e2690e93d03ee7b67d16765d9825549636c__example-pipeline
      airflow_task_instances:
      - end_date: '2026-04-21T02:02:31.947672Z'
        execution_date: '2026-04-20T02:00:00Z'
        max_retries: 1
        name: new_pyspark_task_1775735209136
        start_date: '2026-04-21T02:00:17.256040Z'
        state: SUCCEEDED
        try_number: 1
    name: new_pyspark_task_1775735209136
    start_date: '2026-04-21T02:00:17.256040Z'
    state: SUCCEEDED
    try_number: 1
  bundle_id: example-pipeline-bundle
  end_date: '2026-04-21T02:02:32.455241Z'
  execution_date: '2026-04-20T02:00:00Z'
  metadata:
    airflow_dag_id: example-pipeline-bundle__v__33816e2690e93d03ee7b67d16765d9825549636c__example-pipeline
  pipeline_id: example-pipeline
  pipeline_run_id: scheduled__2026-04-20T02:00:00+00:00
  start_date: '2026-04-21T02:00:00.952825Z'
  state: SUCCEEDED
  type: SCHEDULED
  version: 33816e2690e93d03ee7b67d16765d9825549636c
```

### Pause scheduled pipeline runs

Adapted (not in the official docs): removed the trailing `\` line continuation after `--pipeline PIPELINE_NAME`, which ends the command with a dangling backslash.

```bash
gcloud beta orchestration-pipelines pause \
  --environment DEPLOYMENT_ENVIRONMENT \
  --bundle BUNDLE_NAME \
  --pipeline PIPELINE_NAME
```

### Unpause scheduled pipeline runs

Adapted (not in the official docs): removed the trailing `\` line continuation after `--pipeline PIPELINE_NAME`, which ends the command with a dangling backslash.

```bash
gcloud beta orchestration-pipelines unpause \
  --environment DEPLOYMENT_ENVIRONMENT \
  --bundle BUNDLE_NAME \
  --pipeline PIPELINE_NAME
```

## Options / Props

### Command arguments

| Argument | Commands | Description |
|----------|----------|-------------|
| `--environment` | all | Deployment environment of the pipeline. |
| `--runner` | `list`, `describe`, `trigger`, `runs list`, `runs describe`, `pause`, `unpause` (instead of `--environment`) | Full resource ID of a runner environment, for example `//composer.googleapis.com/projects/example-project/locations/us-central1/environments/example-runner-environment`. |
| `--bundle` | `list` (optional), `describe`, `trigger`, `runs list`, `runs describe`, `pause`, `unpause` | Bundle that the pipeline belongs to. |
| `--owner` | `list` (optional) | List pipelines that belong to the specified owner. |
| `--pipeline` | `describe`, `trigger`, `runs list`, `runs describe`, `pause`, `unpause` | Name of the pipeline. |
| `--run-id` | `runs describe` | Run identifier, obtainable from the list of runs. |
| `--local` | `deploy` | Deploy the current local version instead of committed changes. |

### Pipeline details page tabs (Console)

| Tab | Content |
|-----|---------|
| Details | Pipeline ID, status, and source commit SHA. |
| Graph | Graph of the pipeline's actions; click nodes for action details. |
| YAML source | The pipeline definition. |
| Run history | History and status of pipeline runs. |

## Notes

- Source: https://docs.cloud.google.com/orchestration-pipelines/manage-orchestration-pipelines (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the example under "View the detailed description of a pipeline" reads `gcloud beta orchestration-pipelines list \` followed by `--bundle example-pipeline-bundle`, `--pipeline example-pipeline` and `--environment example-deployment-environment`; the placeholder block under the same heading uses `describe`, and the gcloud 593.0.0 beta help shows that `list` has no `--pipeline` flag, while `describe` requires `--bundle` and `--pipeline` and accepts `--environment`.
- Adapted from the official docs: the `deploy` placeholder block ends with `--environment DEPLOYMENT_ENVIRONMENT \` in the source (a line continuation with no following line); the trailing backslash was removed.
- Adapted from the official docs: the `pause` placeholder block ends with `--pipeline PIPELINE_NAME \` in the source; the trailing backslash was removed.
- Adapted from the official docs: the `unpause` placeholder block ends with `--pipeline PIPELINE_NAME \` in the source; the trailing backslash was removed.
- You can trigger only the latest deployed version of the pipeline in the bundle.
- Pipelines in local bundle versions are always paused when deployed and don't run on their schedule. A paused pipeline can still be triggered manually; doing so keeps it paused and creates a run outside the schedule. Unpause the pipeline to enable its schedule.
- A manual `trigger` starts execution immediately and may run costly engines (clusters, batches, BigQuery jobs). Try it in a disposable project first.
- The source also shows Console steps to list pipelines, view details and run history, and example `deploy` output; Console click-paths are omitted. The `deploy` output example is omitted.
- The gcloud 593.0.0 beta help also lists a `delete` command (`--bundle`, `--environment` or `--runner`) that this page does not describe.
- The source does not offer `--runner` for `deploy`, and the gcloud 593.0.0 beta help for `deploy` has no `--runner` flag (it requires `--environment`).
- The filled-in `example-*` examples for `deploy`, `trigger`, `runs list` and `pause` are omitted; this page keeps their placeholder blocks.

## Related

- [deploy-orchestration-pipelines.md](./deploy-orchestration-pipelines.md)
- [orchestration-pipelines-dsl-reference.md](./orchestration-pipelines-dsl-reference.md)
- [create-runner-environments.md](./create-runner-environments.md)

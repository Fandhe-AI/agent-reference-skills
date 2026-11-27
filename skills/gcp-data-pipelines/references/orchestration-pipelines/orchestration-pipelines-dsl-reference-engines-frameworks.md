---
source: https://docs.cloud.google.com/orchestration-pipelines/reference/orchestration-pipelines-dsl-reference
---

# Orchestration Pipelines DSL: pipeline action, engines and frameworks

The `pipeline` action (execute a data processing pipeline with the `dbt` or `dataform` framework) and the engines (`dataprocOnGce` > `existingCluster` / `ephemeralCluster`, `dataprocServerless`, `bigQuery`, `local`) and frameworks (`dbt` > `airflowWorker`, `dataform` > `airflowWorker`, `dataform` > `dataformService`) that determine which resources run an action. Top-level keys and the `python` action are in [orchestration-pipelines-dsl-reference.md](./orchestration-pipelines-dsl-reference.md); the `pyspark`, `notebook` and `sql` actions are in [orchestration-pipelines-dsl-reference-actions.md](./orchestration-pipelines-dsl-reference-actions.md).

## Signature / Usage

### `pipeline` action with dbt

```yaml
actions:
  - pipeline:
      name: "dbt-action"
      framework:
        dbt:
          airflowWorker:
            projectDirectoryPath: "dbt_project"
            selectModels: ["model_1", "model_2"]
```

### `pipeline` action with Dataform on an Airflow worker

```yaml
actions:
  - pipeline:
      name: "run_dataform"
      framework:
        dataform:
          airflowWorker:
            projectDirectoryPath: "dataform_local"
```

### `pipeline` action with the Dataform service

```yaml
actions:
  - pipeline:
      name: "run_dataform"
      framework:
        dataform:
          dataformService:
            location: "us-central1"
            projectId: "example-project"
            repositoryId: "example-repository"
            workflowInvocation:
              workflowConfig: "projects/example-project/locations/us-central1/repositories/example-repository/workflowConfigs/example-test"

  - pipeline:
      name: "run_dataform_compilation"
      framework:
        dataform:
          dataformService:
            location: "us-central1"
            projectId: "example-project"
            repositoryId: "example-repository"
            workflowInvocation:
              compilationResult: "projects/example-project/locations/us-central1/repositories/tets/compilationResults/8027975f-9692-42da-a13b-2267a4909f76"
              invocationConfig:
                serviceAccount: "example-account@example-project.iam.gserviceaccount.com"
```

### Engines

```yaml
engine:
  dataprocOnGce:
    ephemeralCluster:
      projectId: "example-project"
      location: "us-central1"
      clusterName: "example-ephemeral-cluster"
      resourceProfile:
        inline:
          config:
            masterConfig:
              numInstances: 1
              machineTypeUri: "n1-standard-4"
              diskConfig:
                bootDiskType: "pd-standard"
                bootDiskSizeGb: 1024
            workerConfig:
              numInstances: 2
              machineTypeUri: "n1-standard-4"
              diskConfig:
                bootDiskType: "pd-standard"
                bootDiskSizeGb: 1024
      properties:
        spark.submit.deployMode: "cluster"
```

```yaml
engine:
  dataprocServerless:
    location: "us-central1"
    resourceProfile:
      inline:
        environmentConfig:
          executionConfig:
            serviceAccount: "example-account@example-project.iam.gserviceaccount.com"
            networkUri: "projects/example-project/global/networks/default"
        runtimeConfig:
          version: "2.3"
          properties:
            spark.app.name: "run-notebook-on-dataproc-serverless"
            spark.executor.instances: "2"
            spark.driver.cores: "4"
```

```yaml
      engine:
        bigquery:
          location: "US"
          destinationTable: "example-project.example_dataset.example_table_query_results"
```

```yaml
    engine:
      local: {}
```

## Options / Props

### Action, engine and output combinations

| Action | Engine or Framework | Outputs to |
|---|---|---|
| `pyspark` | `dataprocOnGce` \> `existingCluster` | Managed Service for Apache Spark job logs |
| `pyspark` | `dataprocOnGce` \> `ephemeralCluster` | Managed Service for Apache Spark job logs |
| `pyspark` | `dataprocServerless` | Managed Service for Apache Spark Batch logs |
| `notebook` | `dataprocOnGce` \> `existingCluster` | Runner bucket, under the `composer_declarative_dags_resources` directory |
| `notebook` | `dataprocOnGce` \> `ephemeralCluster` | Managed Service for Apache Spark job logs |
| `notebook` | `dataprocServerless` | Runner bucket, under the `composer_declarative_dags_resources` directory |
| `sql` | `bigquery` | Table specified in the `destinationTable` parameter |
| `sql` | `dataprocServerless` | Managed Service for Apache Spark Batch logs. |
| `python` | `local` (local execution) | Logs |
| `pipeline` | `dbt` \> `airflowWorker` | Logs and BigQuery |
| `pipeline` | `dataform` \> `airflowWorker` | Specified table in BigQuery |
| `pipeline` | `dataform` \> `dataformService` | In Dataform |

### `pipeline` action keys

| Action | Key | Description |
|--------|-----|-------------|
| `pipeline` | `framework` | `dbt`, `dataform` > `airflowWorker`, `dataform` > `dataformService`. |

### Engine keys

| Engine | Key | Description |
|--------|-----|-------------|
| `dataprocOnGce` > `existingCluster` | `clusterName`, `location`, `projectId` | Cluster name, region, and project of an existing Managed Service for Apache Spark cluster. |
| `dataprocOnGce` > `existingCluster` | `properties` | Map of Spark job properties. |
| `dataprocOnGce` > `ephemeralCluster` | `clusterName`, `location`, `projectId` | Cluster created and deleted after executing the job. |
| `dataprocOnGce` > `ephemeralCluster` | `impersonationChain` | Service account impersonation chain used for running the action. |
| `dataprocOnGce` > `ephemeralCluster` | `resourceProfile` | Cluster resource profile (ClusterConfig fields): `inline`, `path` (file at a relative path), or `external_config_path` (file in a Cloud Storage bucket, resolved at each run). Overrides with the `override` key are deep-merged onto the profile. |
| `dataprocOnGce` > `ephemeralCluster` | `properties` | Map of Spark job properties. |
| `dataprocServerless` | `location` | Region where the Spark job executes. |
| `dataprocServerless` | `impersonationChain` | Service account impersonation chain used for running the action. |
| `dataprocServerless` | `resourceProfile` | `inline`, `path`, or `external_config_path`; keys `environmentConfig` and `runtimeConfig` (RuntimeConfig and EnvironmentConfig fields). Overrides with the `override` key are deep-merged. |
| `bigQuery` | `location` | Region where the destination table is located. |
| `bigQuery` | `destinationTable` | BigQuery table to output the data. |
| `bigQuery` | `impersonationChain` | Service account impersonation chain used for running the action. |
| `local` | (none) | Executes locally in the runner environment; see the `python` action for virtual environment options. |

### Framework keys

| Framework | Key | Description |
|-----------|-----|-------------|
| `dbt` > `airflowWorker` | `projectDirectoryPath` | Relative path to the folder containing the dbt project. Runs on an Airflow worker with `dbt-core`. |
| `dbt` > `airflowWorker` | `selectModels` | Models to include by name (equivalent to `dbt --select`). |
| `dbt` > `airflowWorker` | `tags` | Models to include by tag (equivalent to `dbt --select`). |
| `dataform` > `airflowWorker` | `projectDirectoryPath` | Relative path to the folder with Dataform workflow definitions. Runs on an Airflow worker using the Dataform core CLI. |
| `dataform` > `dataformService` | `location`, `projectId`, `repositoryId` | Location, project and repository ID of the Dataform repository. |
| `dataform` > `dataformService` | `workflowInvocation` | Configuration for the workflow invocation (for example `workflowConfig`, or `compilationResult` with `invocationConfig`). |

## Notes

- Source: https://docs.cloud.google.com/orchestration-pipelines/reference/orchestration-pipelines-dsl-reference (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the engine list names `dataprocOnGce` > `ephemeral`, while the table, keys and examples use `ephemeralCluster`.
- Source inconsistency: the engine headings and key lists write `bigQuery`, while the YAML examples use `bigquery`. Copied as written.
- Source inconsistency (suspected key-name mismatches left verbatim, not settled by a verification source): the `resourceProfile` text says `external_config_path` and `override`, while the examples use `externalConfigPath` and `overrides`.
- The `ephemeralCluster` engine uses a cluster that is "created and deleted after executing the job"; the source does not state the cleanup behaviour when the job fails. Try it in a disposable project first.
- For `existingCluster`, the source says you can manage the cluster in your deployment configuration or manually in Managed Service for Apache Spark, and recommends keeping the cluster regularly upgraded.
- Blocks omitted to save space: the full pipeline examples for `dbt` and the two `dataform` frameworks (only their `actions:` sections are shown), the `existingCluster` engine example, the external-path `dataprocServerless` engine example, and the `dbt` / `dataform` framework key examples.
- Managed Service for Apache Spark was formerly Dataproc / Dataproc Serverless (gcloud group `dataproc`). Dataform and BigQuery themselves are covered by the `gcp-bigquery` skill.

## Related

- [orchestration-pipelines-dsl-reference.md](./orchestration-pipelines-dsl-reference.md)
- [orchestration-pipelines-dsl-reference-actions.md](./orchestration-pipelines-dsl-reference-actions.md)
- [deploy-orchestration-pipelines.md](./deploy-orchestration-pipelines.md)

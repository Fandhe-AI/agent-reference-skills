---
source: https://docs.cloud.google.com/orchestration-pipelines/reference/orchestration-pipelines-dsl-reference
---

# Orchestration Pipelines DSL reference

Reference for the YAML pipeline definition (model version `1.0`): top-level keys, notifications, triggers, the common action keys and the `python` action. Pipelines are defined in the YAML format and must be stored in separate files, one per pipeline, in your repository. Each action must have an engine or a framework; the supported actions are `pyspark`, `notebook`, `sql`, `python` and `pipeline`. The `pyspark`, `notebook` and `sql` actions are in [orchestration-pipelines-dsl-reference-actions.md](./orchestration-pipelines-dsl-reference-actions.md); the `pipeline` action, engines and frameworks are in [orchestration-pipelines-dsl-reference-engines-frameworks.md](./orchestration-pipelines-dsl-reference-engines-frameworks.md). The latest examples are in the GoogleCloudPlatform/orchestration-pipelines repository on GitHub.

## Signature / Usage

### Notifications

Requires SendGrid email services configured in the runner environment.

```yaml
notifications:
  onPipelineFailure:
    email: ["user1@example.com", "user2@example.com"]
```

### Schedule trigger

```yaml
triggers:
  - schedule:
      interval: "0 5 * * *"
      startTime: "2025-10-01T00:00:00"
      endTime: "2026-10-01T00:00:00"
      catchup: false
      timezone: "UTC"
```

### `python` action with a virtual environment

```yaml
environment:
  requirements:
    inline:
      list: ["pandas>=2.0.0"]
```

```yaml
environment:
  requirements:
    path: "scripts/requirements.txt"
```

```yaml
modelVersion: "1.0"
pipelineId: "python-virtual-env"
description: "A pipeline that runs Python script on isolated virtual environment with specified dependencies."
runner: "airflow"
owner: "data-eng-team"
tags: ["python_virtual_environment", "example"]

defaults:
  projectId: "example-project"
  location: "us-central1"
  executionConfig:
    retries: 1

triggers:
  - schedule:
      interval: "0 5 * * *"
      startTime: "2025-10-01T00:00:00"
      endTime: "2026-10-01T00:00:00"
      catchup: false
      timezone: "UTC"

actions:
  - python:
      name: "first_script_run"
      executionTimeout: "30m"
      mainFilePath: "scripts/venv_test_script_1.py"
      pythonCallable: "main"
      engine:
        local: {}
      environment:
        systemSitePackages: true
        requirements:
          path: "scripts/requirements.txt"

  - python:
      name: "second_script_run"
      executionTimeout: "30m"
      mainFilePath: "scripts/venv_test_script_1.py"
      pythonCallable: "main"
      engine:
        local: {}
      environment:
        requirements:
          inline:
            list: ["pandas>=2.0.0"]
        systemSitePackages: true
      dependsOn: ["first_script_run"]

  - python:
      name: "third_script_run"
      executionTimeout: "30m"
      mainFilePath: "scripts/venv_test_script_2.py"
      pythonCallable: "main"
      engine:
        local: {}
      opKwargs:
        api_endpoint: "https://api.my-vendor.example.com/v1/status"
        api_key_secret_name: "my-vendor-api-key"
      dependsOn: ["first_script_run"]
```

## Options / Props

### Limitations

| Scope | Limitation |
|-------|------------|
| `pyspark` and `notebook` actions | Only one `requirements.txt` file for all `pyspark` and `notebook` actions. |
| `pyspark` and `notebook` actions | Windows is not supported for building packages through the `uv` tool. |
| `pyspark` and `notebook` actions | Only Python packages with prebuilt binaries are supported. |
| `sql` actions | The `inline` definition in the `query` key is not supported. |

### Pipeline definition top-level keys

| Key | Description |
|-----|-------------|
| `modelVersion` | Version of the pipeline definition model. The latest is `1.0`. |
| `pipelineId` | Unique identifier of the pipeline; stays the same across deployments and versions. |
| `description` | Mapped to the description of the Airflow DAG in the runner environment. |
| `owner` | Owner of the pipeline. |
| `tags` | String identifiers used for filtering pipelines. |
| `notifications` | Notifications on pipeline events. Supported: `onPipelineFailure` (email on pipeline failures). Requires SendGrid in the runner environment. |
| `runner` | Target orchestration engine. Reserved for future use; set to `airflow`. |
| `defaults` | Defaults such as `project_id`, `location` and `executionConfig` for all actions. `project_id` and `location` can be overridden per action; `executionConfig` cannot, and sets `retries` for all actions. |
| `triggers` | No value (manual trigger only) or `schedule` with a cron `interval`, `startTime`, `endTime`, `catchup`, `timezone`. |
| `actions` | Mapping of tasks to execute; each entry is one action. |

### Common action keys

| Key | Description |
|-----|-------------|
| `name` | Action name; mapped to the Airflow task name (or task group if the action needs more than one task). |
| `dependsOn` | Upstream action names. If an upstream action fails, dependent downstream actions are not executed. |
| `executionTimeout` | Timeout to execute the action. Examples: `1h`, `30m`, `40s`. |

### `python` action keys

| Key | Description |
|-----|-------------|
| `mainFilePath` | Relative path to the Python script file. |
| `pythonCallable` | Name of the Python callable to execute. |
| `opKwargs` | Mapping of keyword arguments for the operator. |
| `environment` (optional) | Execute within a dynamically created Python Virtual Environment: `requirements` (`inline` > `list` of PEP-508 requirements, or `path` to a PEP-508 file; resolved at runtime) and `systemSitePackages` (if `true`, inherits packages from the Airflow worker's site-packages). |
| `engine` | `local`: local execution at the runner environment. |

## Notes

- Source: https://docs.cloud.google.com/orchestration-pipelines/reference/orchestration-pipelines-dsl-reference (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Pipeline definitions can use variables, GitHub secrets and substitution; see the deploy page. The full proto definition is `orchestration_pipeline.proto` in the GoogleCloudPlatform/orchestration-pipelines repository.
- Source inconsistency: the supported actions list writes the `sql` action as "SQL query (`notebook`): Run a SQL query."; the action key used in the examples and the key list is `sql`.
- Keep credentials out of `opKwargs`; the source example passes only a secret name (`api_key_secret_name`).
- Managed Service for Apache Spark was formerly Dataproc / Dataproc Serverless (gcloud group `dataproc`).
- The source's single page was split into three pages here because of its length; all three share the same source URL.

## Related

- [orchestration-pipelines-dsl-reference-actions.md](./orchestration-pipelines-dsl-reference-actions.md)
- [orchestration-pipelines-dsl-reference-engines-frameworks.md](./orchestration-pipelines-dsl-reference-engines-frameworks.md)
- [deploy-orchestration-pipelines.md](./deploy-orchestration-pipelines.md)
- [manage-orchestration-pipelines.md](./manage-orchestration-pipelines.md)
- [overview.md](./overview.md)

---
source: https://docs.cloud.google.com/orchestration-pipelines/deploy-orchestration-pipelines
---

# Deploy orchestration pipelines

Create deployment environment configurations and deploy pipeline bundles. A project can have several deployment environments (for example development and production), each with a runner environment (in Preview, a Managed Service for Apache Airflow environment) and an optional artifact bucket. Pipelines are deployed in versioned pipeline bundles.

## Signature / Usage

### Initialize pipeline bundle scaffolding (run once)

Initialize the scaffolding only once: running it again would overwrite configuration changes. The scaffolding contains `orchestration-pipeline.yaml`, `deployment.yaml`, `.github/workflows/validate.yaml` and `.github/workflows/deploy.yaml`.

```bash
gcloud beta orchestration-pipelines init PIPELINE_NAME \
  --environment DEPLOYMENT_ENVIRONMENT \
  --composer-environment RUNNER_ENVIRONMENT \
  --artifacts-bucket ARTIFACTS_BUCKET_NAME \
  --project PROJECT_ID \
  --region REGION \
  --service-account SERVICE_ACCOUNT
```

```bash
gcloud beta orchestration-pipelines init example-pipeline \
  --environment development \
  --composer-environment production-runner-us-central1 \
  --artifacts-bucket production-artifacts \
  --project example-production-project \
  --region us-central1 \
  --service-account example-account@example-project.iam.gserviceaccount.com
```

### Runner environment in the deployment configuration

```yaml
environments:
  example-development-environment:
    project: "example-development-project"
    region: "us-central1"
    composer_environment: "example-runner-environment"
```

### Hello world action

Replace `actions: []` in the scaffolding pipeline with:

```yaml
actions:
  - python:
      name: "hello_world_script_run"
      executionTimeout: "30m"
      mainFilePath: "scripts/hello_world.py"
      pythonCallable: "main"
      engine:
        local: {}
```

Create a `scripts` subdirectory in the repository (the directory with `deployment.yaml`), and save the file as `scripts/hello_world.py` relative to that directory, the path that `mainFilePath` uses (see Notes):

```python
def main():
  print("Hello, World!")
```

### Validate pipelines

```bash
gcloud beta orchestration-pipelines validate
```

### Deploy a local bundle version

Pipelines in local bundle versions are always paused when deployed.

```bash
gcloud beta orchestration-pipelines deploy \
  --environment DEPLOYMENT_ENVIRONMENT \
  --local
```

### Deploy committed changes

```bash
gcloud beta orchestration-pipelines deploy \
  --environment DEPLOYMENT_ENVIRONMENT
```

### Add another pipeline

Add a pipeline definition file and assets, then add a `source` key in the deployment configuration:

```yaml
    pipelines:
      - source: example-pipeline.yaml
      - source: another-pipeline.yaml
```

### Custom variables per deployment environment

```yaml
environments:
  example-development-environment:
    project: "example-development-project"
    region: "us-central1"
    composer_environment: "development-runner-us-central1"
    artifact_storage:
      bucket: "development-artifacts"
      path_prefix: pipelines
    pipelines:
      - source: example-pipeline.yaml
    variables:
      service_account: "another-service-account@example-development-project.iam.gserviceaccount.com"
      network_uri: projects/example-development-project/global/networks/default

  example-production-environment:
    project: "example-production-project"
    region: "us-central1"
    composer_environment: "production-runner-us-central1"
    artifact_storage:
      bucket: "production-artifacts"
      path_prefix: pipelines
    pipelines:
      - source: example-pipeline.yaml
    variables:
      service_account: "example-account@example-project.iam.gserviceaccount.com"
      network_uri: projects/example-production-project/global/networks/vpc-main
```

A Managed Service for Apache Spark resource profile that reads these variables:

```yaml
profileId: serverless-standard
type: dataproc.session
definition:
  environmentConfig:
    execution_config:
      service_account: "{{ service_account }}"
      network_uri: "{{ network_uri }}"
```

### Deployment parameters as variables

The source tags this block `yaml`, but the unquoted `{{ project }}` and `{{ region }}` are not valid YAML until they are substituted, so it is shown as `text`.

```text
pipelineId: example-pipeline
description: Example pipeline
runner: 'airflow'
owner: 'data-eng-team'
modelVersion: '1.0'
defaults:
  projectId: {{ project }}
  location: {{ region }}
  executionConfig:
    retries: 1
```

### GitHub Action secrets (`DEPLOY_VAR_` prefix)

```yaml
jobs:
  deploy:
    runs-on: ubuntu-latest
    env:
      DEPLOY_VAR_API_KEY: ${{ secrets.API_KEY }}
```

### Substitute variables on the command line

```bash
gcloud beta orchestration-pipelines deploy \
  --environment example-deployment-environment \
  --local \
  --substitutions=VARIABLE_NAME_1=value_1,VARIABLE_NAME_2=value_2
```

```bash
gcloud beta orchestration-pipelines deploy \
  --environment example-deployment-environment \
  --local \
  --substitutions-file=substitutions.yaml
```

```yaml
VARIABLE_NAME_1: value_1
VARIABLE_NAME_2: value_2
```

### Substitute through environment variables

```bash
export DEPLOY_VAR_VARIABLE_NAME_1=value_1
```

## Options / Props

### `init` arguments

| Argument | Description |
|----------|-------------|
| `PIPELINE_NAME` | Name for the initial pipeline. |
| `--environment` | Name for the initial deployment environment. |
| `--composer-environment` | Name of the runner environment. |
| `--artifacts-bucket` | Cloud Storage bucket for pipeline action artifacts, without the `gs://` prefix. |
| `--project` | Project ID of the project where the runner environment is located. |
| `--region` | Region where the runner environment is located. |
| `--service-account` | Service account preset as a variable. Set to the runner environment's service account (`nodeConfig.serviceAccount` in the environment details). Usable, for example, as the `impersonationChain` value. |

### `validate` parameters

| Parameter | Description |
|-----------|-------------|
| `--mode` | `syntax-only` does not reach remote runner environments. Default is `full`. |
| `--environment` | Validate only a specific environment. |
| `--pipeline-paths` | Comma-separated list of paths to pipeline definition files. |
| `--substitutions`, `--substitutions-file` | Substitute deployment configuration parameters during validation. |

### Deploy types

| Type | Description |
|------|-------------|
| Local bundle (`--local`) | Deploys current pipeline assets, definitions and deployment configuration. Bundle ID is auto-generated from the working space name and md5 of the bundle files. Intended for development; use a separate deployment configuration for a staging runner environment. |
| Committed changes | Deploys committed changes; the bundle ID is linked to the git commit SHA. Intended for CI/CD (for example a GitHub Action) or a local Git repository. |

### Variables available from the deployment configuration

| Variable | Description |
|----------|-------------|
| `project` | Deployment configuration parameter. |
| `region` | Deployment configuration parameter. |
| `composer_environment` | Deployment configuration parameter. |
| `COMMIT_SHA` | Current commit SHA of the git repository; can be substituted when deploying a local bundle version so that actions depend on the correct file content. |

### Pipeline bundle rules

| Rule |
|------|
| Deploying a bundle deploys all pipelines and scripts of that version together. |
| Exactly one current version of the bundle (the latest deployed); runs started with a previous version continue uninterrupted. |
| You cannot manually trigger pipelines in versions other than the current one. |
| If a pipeline is deleted from a bundle and a new version is deployed, it does not run in the new version; actively running executions continue. |

## Notes

- Source: https://docs.cloud.google.com/orchestration-pipelines/deploy-orchestration-pipelines (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source says "Create a new subdirectory named `scripts` in your repository, and save the following file as `/scripts/hello_world.py`", while the action's `mainFilePath` is the relative path `"scripts/hello_world.py"`; the file goes to `scripts/hello_world.py` in the repository, not to the absolute path `/scripts/hello_world.py`.
- The `init` `--service-account` value is only a variable. The runner environment still runs every action with the service account specified when it was created, even if the variable is set to a different service account.
- `--local` deployments are always paused; scheduled triggers do not fire. Trigger a manual run instead.
- In the gcloud 593.0.0 beta help, `gcloud beta orchestration-pipelines deploy` requires `--environment=ENVIRONMENT` ("The target environment for the deployment.") and has no `--runner` flag, so pass `--environment`. (`--runner` exists for `list`, `describe`, `trigger`, `runs list`, `runs describe`, `pause`, `unpause` and `delete`.) The full resource path of the example environment is `//composer.googleapis.com/projects/example-development-project/locations/us-central1/environments/example-runner-environment`.
- Source inconsistency: the source says for both `deploy` commands "As an alternative, you can run this command for a specific runner environment. In this case, replace the `--environment` argument with the `--runner` argument and specify the full resource ID of your runner environment. Example: `//composer.googleapis.com/projects/example-project/locations/us-central1/environments/example-runner-environment`." The gcloud 593.0.0 beta help for `deploy` has no `--runner` flag and requires `--environment=ENVIRONMENT`; the instruction above follows the help.
- The deploy command also accepts `--pipeline`, `--validate`, `--version`, `--async`, `--[no-]paused` and `--rollback` in the gcloud 593.0.0 beta help; the source does not describe them.
- GitHub Action setup (from the source): create a separate service account for the workflow (a Google Account cannot be used; do not use the runner environment's service account because its permissions are too broad), assign roles that allow deployment and validation, create a service account key, and store it in the repository secret `GCP_SA_KEY`. Anyone who obtains that key can act with the workflow service account's roles, so grant it only the roles needed for deployment and validation.
- The `deployment.yaml` examples in the source also contain `...` elisions (for example around `variables`); only contiguous parts are shown here. The source's two-environment example and the full `jobs:` workflow with `steps:` are omitted because of those elisions. The source also shows example `deploy` command output (bundle ID, version ID, status) that is omitted here.
- The `{{ project }}` and `{{ region }}` values in the pipeline definition are deployment configuration variables; the source tags that block `yaml`, but it is not valid YAML before substitution, so it is shown as a `text` fence.
- The source passes secret values through GitHub secrets with the `DEPLOY_VAR_` prefix, and for local deployments through `--substitutions` / `--substitutions-file` or `DEPLOY_VAR_*` environment variables; keep secret values out of the committed files.
- Deployment replaces the current bundle version. Try it in a disposable project or a staging deployment environment first.
- Console-based steps for viewing and adding secrets are omitted.

## Related

- [manage-orchestration-pipelines.md](./manage-orchestration-pipelines.md)
- [create-runner-environments.md](./create-runner-environments.md)
- [orchestration-pipelines-dsl-reference.md](./orchestration-pipelines-dsl-reference.md)
- [overview.md](./overview.md)

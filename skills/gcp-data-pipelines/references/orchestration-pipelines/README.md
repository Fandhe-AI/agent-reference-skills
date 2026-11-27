# Orchestration Pipelines

| Name | Description | Path |
|------|-------------|------|
| Overview | Declarative YAML orchestration and deployment framework: scenarios, features, integrations | [overview.md](./overview.md) |
| Run on Managed Airflow | How Orchestration Pipelines uses Managed Airflow (Gen 3) as the runner | [run-orchestration-pipelines.md](./run-orchestration-pipelines.md) |
| Create runner environments | Managed Airflow runner environment, service account, preinstalled package versions | [create-runner-environments.md](./create-runner-environments.md) |
| Deploy orchestration pipelines | `gcloud beta orchestration-pipelines init / validate / deploy`, deployment config, variables and substitution | [deploy-orchestration-pipelines.md](./deploy-orchestration-pipelines.md) |
| Manage orchestration pipelines | list, describe, trigger, runs, pause and unpause commands | [manage-orchestration-pipelines.md](./manage-orchestration-pipelines.md) |
| DSL reference | Pipeline definition top-level keys, notifications, triggers, common action keys, `python` action, limitations | [orchestration-pipelines-dsl-reference.md](./orchestration-pipelines-dsl-reference.md) |
| DSL: pyspark, notebook and sql actions | `pyspark`, `notebook` and `sql` action keys and examples | [orchestration-pipelines-dsl-reference-actions.md](./orchestration-pipelines-dsl-reference-actions.md) |
| DSL: pipeline action, engines and frameworks | `pipeline` action with dbt / Dataform, engine keys (`dataprocOnGce`, `dataprocServerless`, `bigQuery`, `local`), framework keys, action / engine / output combinations | [orchestration-pipelines-dsl-reference-engines-frameworks.md](./orchestration-pipelines-dsl-reference-engines-frameworks.md) |

---
source: https://docs.cloud.google.com/orchestration-pipelines/overview
---

# Orchestration Pipelines overview

Orchestration Pipelines is a unified, declarative orchestration and automated deployment framework optimized for managing data and AI pipelines on Google Cloud. Pipelines and their deployment configurations are defined in a YAML-based Domain Specific Language (DSL). The framework abstracts the underlying infrastructure, so you focus on the logic of your data and AI workflows while Orchestration Pipelines handles deployment, versioning, and orchestration.

## Signature / Usage

### Validate pipelines before deployment (validation tooling)

```bash
gcloud beta orchestration-pipelines validate
```

## Options / Props

### Intended usage scenarios

| Scenario | Description |
|----------|-------------|
| Robust CI/CD for data pipelines | Automatically validate and deploy pipelines whenever changes are committed to a repository. |
| Multiple deployment environments | Separate configurations for development, staging, and production, each with its own runner settings and resources. |
| Preferred tools | Use your choice of IDEs (such as Colab, VS Code, or JupyterLab) and languages to develop pipelines that run across different engines. |
| Deployment consistency | Versioned pipeline bundles ensure that all assets and configurations for a specific release are deployed and executed together. |

### Key product features

| Feature | Description |
|---------|-------------|
| Declarative DSL | A YAML-based language for defining pipelines, actions, and deployment configurations. |
| Deployment Environments | Multiple environments, each configured with its own runner environment (such as Managed Service for Apache Airflow) and artifact storage. |
| Pipeline Bundles with Version Control and Reproducibility | Versioned packages containing pipeline definitions and associated assets (like Python scripts) deployed as a single unit. Every deployment is tracked, making it easy to roll back or reproduce specific runs. |
| Variable Substitution and Secret Management | Parameterize pipelines using custom variables, environment variables, and secrets from CI/CD providers. |
| Validation Tooling | Built-in commands to check the syntax and semantic correctness of pipelines before deployment. |
| Manual and Scheduled Triggers | Automated scheduling and manual execution of pipelines. |

### Supported frameworks and integrations

| Category | Supported |
|----------|-----------|
| Orchestration Engines | Managed Service for Apache Airflow (Gen 2 and Gen 3), including support for Airflow 2 and Airflow 3. |
| Compute and Data Engines | BigQuery, Managed Service for Apache Spark, Managed Service for Apache Spark, Dataform, DBT. |
| Development Environments | VS Code, and Antigravity through Google Cloud Data Agent Kit extension. |
| Git Providers | GitHub. |

## Notes

- Source: https://docs.cloud.google.com/orchestration-pipelines/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/orchestration-pipelines/deploy-orchestration-pipelines (the overview page has no code; this is the validation command behind the "Validation Tooling" feature).
- Source inconsistency: the compute and data engines list names "Managed Service for Apache Spark" twice; the DSL reference distinguishes Compute Engine clusters (`dataprocOnGce`) from serverless batches (`dataprocServerless`). Copied as written.
- Managed Service for Apache Airflow is the product formerly named Cloud Composer; the gcloud group (`composer`) and API are unchanged. Managed Service for Apache Spark was formerly Dataproc / Dataproc Serverless; the gcloud group is `dataproc`.
- The command group is `gcloud beta orchestration-pipelines` (beta track). The overview page states no launch stage; the deploy page says "In Preview, the only supported runner environment is a Managed Airflow environment" (https://docs.cloud.google.com/orchestration-pipelines/deploy-orchestration-pipelines, retrieved 2026-11-28).
- Dataform and BigQuery themselves are covered by the `gcp-bigquery` skill.

## Related

- [run-orchestration-pipelines.md](./run-orchestration-pipelines.md)
- [create-runner-environments.md](./create-runner-environments.md)
- [deploy-orchestration-pipelines.md](./deploy-orchestration-pipelines.md)
- [manage-orchestration-pipelines.md](./manage-orchestration-pipelines.md)
- [orchestration-pipelines-dsl-reference.md](./orchestration-pipelines-dsl-reference.md)

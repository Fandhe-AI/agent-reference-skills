---
source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/reliability
---

# AI and ML perspective: Reliability, automated end-to-end MLOps platform

Third core principle of the AI and ML perspective reliability document: a robust, scalable, reliable system needs an automated end-to-end MLOps platform covering data handling, continuous training, deployment, and production monitoring. Automation establishes repeatable processes, reduces manual toil, minimizes errors, ensures model quality and reproducibility, and enables continuous integration and delivery of AI and ML artifacts.

## Signature / Usage

### Automate the model development lifecycle

- Orchestrate the whole workflow as connected automated steps (data preparation and validation, training, evaluation, deployment, monitoring).
- Use Agent Platform Pipelines as the central orchestrator: define end-to-end workflows with modular components; automate runs by schedules or triggers like new data or code changes; automate parameterization and versioning for each run with a version history; monitor progress and resource usage with built-in logging and tracing, integrated with Monitoring alerts.
- Define ML pipelines programmatically with the Kubeflow Pipelines (KFP) SDK or TensorFlow Extended SDK.
- Orchestrate Dataflow, Agent Platform custom training, Model Registry, and Agent Platform endpoints.
- For generative AI workflows, orchestrate prompt management, batched inference, human-in-the-loop (HITL) evaluation, and coordination of ADK components.

### Manage infrastructure as code

IaC ensures consistency, enables rollbacks, and makes deployments repeatable for dynamic infrastructure needing specialized hardware like GPUs and Cloud TPU.

- **Automate resource provisioning** with Terraform: GKE clusters with node pools optimized for workloads (for example A100, H100, H200, or B200 GPUs for training and L4 GPUs for inference); Agent Platform endpoints for model serving with defined machine types and scaling policies; Cloud Storage buckets for data and artifacts.
- **Use configuration templates**: organize Terraform as modular templates; Cluster Toolkit provides example blueprints (Google-curated Terraform templates) to deploy ready-to-use HPC, AI, and ML clusters in Slurm or GKE; customize the code, keep it in version control, and integrate into CI/CD with Cloud Build.
- **Automate configuration changes**: in Kubernetes-centric environments manage Google Cloud resources as Kubernetes objects with Config Connector; define Agent Platform resources (datasets, models, endpoints), Cloud SQL instances, Pub/Sub topics, and Cloud Storage buckets in YAML manifests deployed to GKE; automate updates with CI/CD and templating for environment differences; implement IAM policies and service accounts through IaC.
- **Integrate with CI/CD**: Cloud Build and Infrastructure Manager; triggers on code commits; automated testing and validation (for example a script running Terraform `validate` and `plan`); store configurations as versioned artifacts; separate dev, staging, and prod environments with distinct configurations and automated promotion.

### Validate model behavior

- Set up continuous training pipelines triggered by new data and monitoring signals like data drift, or on a schedule. Use Agent Platform custom training for automated jobs (hyperparameter tuning trials, distributed training configurations); automate fine-tuning of foundation models in pipelines.
- Automate model versioning and securely store trained artifacts after each successful run (Cloud Storage or Model Registry).
- Define evaluation metrics and clear thresholds (minimum accuracy, maximum error rate, minimum F1 score); a model that meets the thresholds automatically passes evaluation and is considered for deployment. Automate with model evaluation in Agent Platform; include metrics for quality of generated output, factual accuracy, safety attributes, and adherence to specified style or format.
- Use Experiments on Gemini Enterprise Agent Platform to log parameters, code versions, dataset versions, and results; Agent Platform Vizier to automate hyperparameter search; Agent Platform TensorBoard to visualize training metrics.

### Validate inputs and outputs of AI and ML pipelines

Validate raw and processed data, configurations, arguments, and files at component boundaries to detect errors before they propagate.

- **Automate data validation**: TensorFlow Data Validation (TFDV) in ingestion and preprocessing; BigQuery for large-scale SQL-based data quality checks; Dataflow for complex programmatic validation on streaming or batch data. Monitor data distributions over time with TFDV and visualize trends with tools integrated with Monitoring to detect data drift; drift can automatically trigger retraining pipelines. Store validation results in BigQuery and archive validation artifacts in Cloud Storage.
- **Validate pipeline configurations and input data**: define schemas for YAML or JSON configuration files with schema validation libraries such as jsonschema for Python and validate before a run starts and before a component executes; validate command-line arguments and pipeline parameters with argument-parsing libraries like `argparse` (data types, valid values, required arguments); use built-in component input validation in Agent Platform Pipelines; store validated, versioned configuration files in Cloud Storage or Artifact Registry for reproducibility and audit.
- **Validate input and output files**: validate formats like CSV, Parquet, and image types with libraries; validate file sizes and checksums with Cloud Storage data validation and change detection; run file validation in Cloud Run functions (for example on file upload events) or within Dataflow pipelines; store results in BigQuery.

### Automate deployment and implement continuous monitoring

- **Manage model versions**: track versions and metadata in Model Registry; use a clear versioning scheme (such as semantic versioning) with metadata (training parameters, evaluation metrics, dataset version); store model files, pretrained weights, and serving container images in Artifact Registry with versioning and tagging; define stringent access-control policies for Model Registry and Artifact Registry; register and manage versions with the Agent Platform SDK or API.
- **Perform controlled deployment**: rolling deployment with traffic splitting on Agent Platform endpoints; on GKE use canary deployment (route a small subset of production traffic to a new version, continuously monitor performance and error rates, establish that the model is reliable, roll out to all traffic); A/B testing of AI agents (deploy two versions or different models to the same endpoint, split traffic, analyze results against business objectives); automated rollback to a previous stable version if alerts trigger or thresholds are missed; configure traffic splitting programmatically; use Monitoring across versions; CI/CD with Cloud Build (build containers, version artifacts, trigger deployment to Agent Platform endpoints) pulling from Artifact Registry; automated endpoint testing (prediction correctness, latency, throughput, API function) before shifting traffic; keep all configurations in version control.
- **Monitor continuously**: Model Monitoring on Agent Platform detects performance degradation, data drift (input distribution changes vs training), and prediction drift (model output changes); configure drift detection jobs with thresholds and alerts; monitor prediction latency, throughput, and error rates; define custom Monitoring metrics for business KPIs and integrate results for alerts and dashboards; configure notification channels (email, Slack, PagerDuty) and automated remediation; debug prediction logs with Logging; integrate with incident management.
- **Generative AI endpoints**: monitor output characteristics like toxicity and coherence; monitor feature serving for drift; implement granular prediction validation with custom logic; monitor prediction distributions and output schema; alert on unexpected outputs and shifts; track real-time validation events with Pub/Sub. Monitoring output must feed back into continuous training.

## Options / Props

| Deployment technique | Described behavior |
|----------------------|--------------------|
| Rolling deployment | Traffic splitting on Agent Platform endpoints |
| Canary deployment (GKE) | Small subset of production traffic to a new version, monitor, then roll out to all |
| A/B testing | Two versions or models on the same endpoint with split traffic, compared to business objectives |
| Automated rollback | Revert endpoint traffic to a previous stable version on alerts or missed thresholds |

## Notes

- MLOps product how-to belongs to `gcp-agent-platform-ml`; IaC to `gcp-iac`; Cloud Build and Artifact Registry to `gcp-devops`; data validation services to `gcp-bigquery` and `gcp-data-pipelines`.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/reliability (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says to use Model Monitoring on Agent Platform "to automatically detect performance degradation, data drift"; the Model Monitoring v2 documentation (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/set-up-model-monitoring, retrieved 2026-11-30) states that Model Monitoring v2 is in Preview under the Pre-GA Offerings Terms and supports tabular models only. An implementer must not assume Model Monitoring v2 can monitor generative AI endpoints or other non-tabular models. Model Monitoring is covered by gcp-agent-platform-ml.

## Related

- [reliability-scalable-infrastructure.md](./reliability-scalable-infrastructure.md)
- [reliability-modular-architecture.md](./reliability-modular-architecture.md)
- [reliability-governance-observability.md](./reliability-governance-observability.md)

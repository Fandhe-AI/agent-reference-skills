---
source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/performance-optimization
---

# AI and ML perspective: Performance optimization, experiments and training and serving infrastructure

Second and third core principles of the AI and ML perspective performance optimization document: run and track frequent experiments, and build and automate training and serving infrastructure.

## Signature / Usage

### Run and track frequent experiments

The experimentation platform must facilitate iterative development (idea to validated results with speed, reliability, and scale), let teams discover optimal configurations to trigger training jobs, provide controlled access to data, features, and tools, and support reproducibility and data lineage tracking.

#### Treat data as a service

Isolate experimental workloads from production and set security controls (see the table below).

#### Equip teams with appropriate tools

- **Interactive prototyping**: Colab Enterprise or managed JupyterLab instances on Gemini Enterprise Agent Platform Workbench.
- **Scalable model training**: managed service with distributed training and scalable compute (GPUs, Cloud TPU), reducing training time from days to hours and enabling more parallel experimentation.
- **In-database ML**: train models directly in BigQuery ML using SQL, eliminating data movement.
- **Tracking experiments**: log parameters, metrics, and artifacts for every run to build a searchable, comparable history.
- **Optimizing generative AI**: experiment with prompts, model selection, and fine-tuning; use Agent Studio on Gemini Enterprise Agent Platform for rapid prompt engineering and Model Garden to explore foundation models like Gemini.

#### Standardize for reproducibility and efficiency

- **Consistent environments with containers**: package training code and dependencies as Docker containers managed in Artifact Registry; Agent Platform provides prebuilt containers for serverless training.
- **Automate ML workflows as pipelines**: Gemini Enterprise Agent Platform Pipelines enforce consistency, ensure reproducibility, and automatically track artifacts and metadata in Agent Platform ML Metadata.
- **Automate provisioning with IaC**: Terraform to deploy standardized experimentation environments; use Terraform modules so every project follows standardized security, networking, and governance configurations.

### Build and automate training and serving infrastructure

#### Use specialized components for training

- **Data collection and preparation**: improve data discoverability with Knowledge Catalog; centralize feature engineering in Agent Platform Feature Store; preprocess with Dataflow.
- **Training execution**: follow the automated evaluation guidance; use the `CustomJob` resource in Agent Platform Managed Training to submit training jobs on one or more worker nodes without managing infrastructure (also for hyperparameter tuning jobs); optimize scheduling goodput with Dynamic Workload Scheduler or reservations; register models to Model Registry.
- **Training orchestration**: deploy training as pipeline stages in Agent Platform Pipelines (managed Kubeflow and TFX); each step is a containerized component with input parameters and output artifacts feeding later components.
  - *Core automation*: Kubeflow Pipelines components; Control Flows for advanced designs such as conditional gates; integrate pipeline compilation into CI/CD; execute the pipeline with Cloud Scheduler.
  - *Speed and cost efficiency*: the execution cache; specify the machine configuration per component by resource needs.
  - *Robustness*: configure retries for temporary issues; configure a failure policy to *fail fast*; configure email notifications for failures.
  - *Governance and tracking*: add pipeline runs to experiments; monitor pipeline logs and metrics.

#### Use specialized infrastructure for prediction

Automate repeatable task flows to reduce the toil of managing infrastructure and model deployments; a service-oriented approach focuses on speed and faster time to value.

- **Implement automatic deployment**: Agent Platform Pipelines have specialized components for deploying to Agent Platform endpoints and Kubeflow Control Flows to manage automatic deployment; use evaluation components to decide whether to deploy based on validation-set evaluation; batch prediction components automate batch inference deployment.
- **Managed scaling**: Agent Platform batch and online inference let you configure scaling behavior; Cloud Run supports autoscaling GPUs.
- **Latency and throughput on Agent Platform endpoints**: choose an appropriate machine type and endpoint type (dedicated private endpoints might help reduce latency); with Feature Store use Bigtable online serving for high-throughput, low-latency feature values and Vector Search for embeddings.
- **Resource utilization**: share resources across model deployments (several models on a single VM instead of one VM per model by default); assure or optimize availability with reservations, Dynamic Workload Scheduler, or Spot VMs.
- **Model deployment**: deploy several models to the same endpoint for gradual migration and A/B testing (Agent Platform decouples the endpoint layer from the models, allowing traffic splits between versions); use a rolling deployment strategy to replace a deployed model.
- **Monitor performance**: observe endpoint logs and inference metrics; Model Monitoring on Agent Platform v2 lets you monitor several versions of a model and iterate rapidly.

## Options / Props

| Technique | Description | Benefits |
|---|---|---|
| Resource isolation | Isolate the resources for different environments in separate Google Cloud projects. For example, provision the resources for development, staging, and production environments in separate projects like `ml-dev`, `ml-staging`, and `ml-prod`. | Resource isolation helps to prevent experimental workloads from consuming resources that production systems need. For example, if you use a single project for experiments *and* production, an experiment might consume all of the available NVIDIA A100 GPUs for Agent Platform Managed Training. This might cause interruptions in the retraining of a critical production model. |
| Identity and access control | Apply the principles of zero trust and least privilege and use workload-specific service accounts. Grant access by using predefined Identity and Access Management (IAM) roles like Agent Platform User (`roles/aiplatform.user`). | This approach helps to prevent accidental or malicious actions that might corrupt experiments. |
| Network security | Isolate network traffic by using Virtual Private Cloud (VPC) networks and enforce security perimeters by using VPC Service Controls. | This approach helps to protect sensitive data and prevents experimental traffic from affecting production services. |
| Data isolation | Store experimental data in separate Cloud Storage buckets and BigQuery datasets. | Data isolation prevents accidental modification of production data. For example, without data isolation, an experiment might inadvertently alter the feature values in a shared BigQuery table, which might lead to a significant degradation in model accuracy in the production environment. |

## Notes

- The source links a landing-zone resource hierarchy page for isolating environments: https://docs.cloud.google.com/architecture/landing-zones/decide-resource-hierarchy#option1 ; zero trust: https://docs.cloud.google.com/architecture/framework/security/implement-zero-trust
- Product how-to belongs to `gcp-agent-platform-ml` (Pipelines, ML Metadata, Feature Store, Model Registry), `gcp-agent-platform`, `gcp-bigquery`, `gcp-security` (VPC Service Controls), and `gcp-iac` (Terraform).
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/performance-optimization (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "Model Monitoring on Agent Platform v2" "lets you monitor several versions of a model and iterate rapidly"; the Model Monitoring v2 documentation (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/set-up-model-monitoring, retrieved 2026-11-30) states that Model Monitoring v2 is in Preview under the Pre-GA Offerings Terms and supports tabular models only. An implementer must not assume Model Monitoring v2 is generally available or covers non-tabular models. Model Monitoring is covered by gcp-agent-platform-ml.

## Related

- [performance-optimization-objectives-evaluation.md](./performance-optimization-objectives-evaluation.md)
- [performance-optimization-design-choices.md](./performance-optimization-design-choices.md)
- [performance-optimization-lineage-explainability.md](./performance-optimization-lineage-explainability.md)

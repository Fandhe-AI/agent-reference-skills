---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/introduction-mlops
---

# MLOps on Gemini Enterprise Agent Platform

Overview of the Agent Platform services that implement machine learning operations (MLOps) in an ML workflow: orchestration, training management, metadata, experiments, model registry, feature management, model monitoring and Ray. The tools are modular, so you can integrate them into existing systems as needed.

## Signature / Usage

### Track experiments from the SDK

```python
# In a real world scenario it's likely you would specify more parameters
# when you call aiplatform.init. This sample shows only how to use the
# parameter used to create an Experiment.

# Specify a name for the experiment
EXPERIMENT_NAME = "your-experiment-name"

# Create the experiment
aiplatform.init(experiment=EXPERIMENT_NAME)
```

## Notes

- MLOps needs and the services that address them:
  - Orchestrate workflows: Service: Gemini Enterprise Agent Platform Pipelines; Description: Serverless orchestrator for self-contained, container-native ML workflows within the Agent Platform ecosystem using Kubeflow Pipelines or TFX; the lowest-friction choice for pure model training and deployment loops
  - Orchestrate workflows: Service: Managed Service for Apache Airflow; Description: Fully managed Apache Airflow for end-to-end enterprise MLOps across heterogeneous systems (BigQuery or Dataflow data pipelines, training in Agent Platform, pushing predictions to external CRMs or data lakes); over 1,000 pre-built integrations; Orchestration Pipelines is a declarative YAML alternative to Airflow Python DAGs (PySpark jobs on Managed Service for Apache Spark, SQL jobs on BigQuery)
  - Manage and scale training jobs: Service: Custom training (serverless); Description: Default serverless platform that provisions resources on demand; for experimentation and variable workloads
  - Manage and scale training jobs: Service: Agent Platform training clusters; Description: Reserved clusters: persistent, dedicated environment for large-scale, predictable workloads; ensures resource availability, stable performance and cost optimization for high-utilization teams
  - Track metadata: Service: Vertex ML Metadata; Description: Record and query metadata, parameters and artifacts to analyze, debug and audit the ML system
  - Identify the best model: Service: Vertex AI Experiments; Description: Track and analyze model architectures, hyper-parameters and training environments
  - Identify the best model: Service: Vertex AI TensorBoard; Description: Track, visualize and compare ML experiments
  - Manage model versions: Service: Gemini Enterprise Agent Platform Model Registry; Description: Overview of models; evaluate models, deploy to an endpoint, create batch inferences, view model and version details
  - Manage features: Service: Vertex AI Feature Store; Description: Central repository for organizing, storing and serving ML features
  - Monitor model quality: Service: Gemini Enterprise Agent Platform Model Monitoring; Description: Monitors training-serving skew and inference drift; alerts when incoming inference data skews too far from the training baseline
  - Scale AI and Python applications: Service: Ray on Agent Platform; Description: Run open source Ray code on Agent Platform with minimal changes; integrates with other Google Cloud services such as Vertex AI Inference and BigQuery
- The source uses the names "Vertex AI Experiments", "Vertex AI TensorBoard", "Vertex AI Feature Store" and "Vertex ML Metadata" unchanged; the current names are Experiments on Gemini Enterprise Agent Platform and Feature Store on Gemini Enterprise Agent Platform. TensorBoard and ML Metadata have no new name in the name-changes table.
- Deprecated: the source links the Feature Store overview (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview) and does not say which Feature Store generation it means. The deprecations page states "Vertex AI Feature Store Optimized online serving is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the capability will be fully sunset and APIs will no longer be available." and "Vertex AI Feature Store (Legacy) is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the service will be fully sunset and APIs will no longer be available." (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28). Bigtable online serving is not deprecated.
- Model Monitoring: this page does not state a version. The Model Monitoring overview states "Model Monitoring v2 is in Preview" and "Model Monitoring v1 is Generally Available".
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/tracking-classes
- The generative-AI side of Agent Platform is covered by the `gcp-agent-platform` skill; Dataflow and Managed Service for Apache Spark by `gcp-data-pipelines`; BigQuery by `gcp-bigquery`.
- The borrowed snippet is a fragment as in the source: it assumes `from google.cloud import aiplatform` (shown on https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/introduction-mlops (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [introduction-interfaces.md](./introduction-interfaces.md)
- [tracking-classes.md](./tracking-classes.md)
- Pipelines: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/introduction
- Model Monitoring: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview
- Ray on Agent Platform: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray

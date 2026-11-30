---
source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/performance-optimization
---

# AI and ML perspective: Performance optimization, linking metrics to design choices

Fifth core principle of the AI and ML perspective performance optimization document: establish a clear link between design choices and performance outcomes, with a reliable record of the lineage of ML assets, deployments, model outputs, and the configurations and inputs that produced them.

## Signature / Usage

### Build a data and model lineage system

- Trace every model version back to the exact data, code, and configurations used to produce it. At scale this is hard, so use a lineage system that automates tracing and creates a clear, queryable record per experiment.
- Options for Agent Platform workloads: Agent Platform ML Metadata or Knowledge Catalog; both register events or artifacts for governance and support querying.

#### Default implementation: Agent Platform ML Metadata

- The first pipeline run or experiment in Agent Platform creates a default Agent Platform ML Metadata service; consumed and generated parameters and artifact metadata are automatically registered to a store.
- Data model: **Context** (a group of artifacts and executions representing an experimentation run); **Execution** (a step in a workflow, like data validation or model training); **Artifact** (an input or output entity, object, or piece of data); **Event** (a relationship between an artifact and an execution).
- By default it captures and tracks all input and output artifacts of a pipeline run and integrates them with Experiments on Agent Platform, Model Registry, and Agent Platform managed datasets. Autologging in Agent Platform Managed Training automatically logs to Experiments; use the built-in integrations between Experiments and ML Metadata.
- It provides a filtering syntax and operators to query artifacts, executions, and contexts (for example retrieve a model's registry link and its dataset or evaluation for an experiment run) and to compare pipeline runs, models, and experiment runs.

#### Alternative implementation: Knowledge Catalog

- Discovers metadata from Google Cloud resources including Agent Platform artifacts; a custom data source can be integrated.
- Knowledge Catalog can read metadata across multiple regions and organization-wide stores, whereas Agent Platform ML Metadata is a project-specific resource. It needs more setup effort but may fit when you need integration with the wider Google Cloud data portfolio and organization-wide stores.
- It discovers and harvests metadata for projects where the Data Lineage API is enabled; metadata is organized by projects, entry groups, entries, and aspects; a specific search syntax discovers artifacts; metadata artifacts can be mapped to Knowledge Catalog.

### Use explainability tools

Understanding why a model behaves a certain way is critical for performance optimization. Example: an image classification model trained only on images of red cars might identify "car" by color instead of spatial and shape attributes, degrading on cars of other colors.

#### Detect data biases

- In exploratory data analysis (EDA), identify issues such as class-imbalanced datasets and biases. For production retraining and experiments across datasets, we recommend a systematic EDA with **Automation** (as a training set grows, EDA must run automatically in the background) and **Wide coverage** (reveals insights about new features).
- Automate EDA with BigQuery or a managed data processing service like Dataflow; see the Agent Platform data bias metrics.

#### Understand model characteristics and behavior

See the tool table below.

## Options / Props

| Tool | Description | Purposes |
|---|---|---|
| **Example-based explanations** | You can use example-based explanations or nearest-neighbor search to understand a prediction by finding the most similar examples from the training data. This approach is based on the principle that similar inputs yield similar outputs. | - Identify and fix gaps in the training data by finding similar examples for an incorrect prediction. - Classify inputs that the model was not originally trained to recognize, by using neighbors from a reference set. - Identify anomalies by finding inputs that are significantly different from all of the known training examples. - Make data collection more efficient by identifying ambiguous cases, like when neighbors have mixed labels. Prioritize such cases for human review. |
| **Feature-based explanations** | For predictions that are based on tabular data or images, feature-based explanations show how much each feature affects a prediction when it's compared to a baseline. Explainability techniques and tabular explanations provide feature attribution methods depending on the model type and task. The methods typically rely on sampling and sensitivity analysis to measure how much the output changes in response to changes in an input feature. | - Identify biases that a validation step might miss. - Optimize performance by identifying the features that are most important for a prediction. To increase a model's quality and performance, ML engineers can intentionally add, remove, or engineer features. |
| **What-If Tool** | The What-If Tool was developed by Google's People + AI Research (PAIR) initiative to help you understand and visualize the behavior of image and tabular models. For examples of using the tool, see What-If Tool Web Demos. | - Debug and find the root cause of incorrect predictions. - Investigate how a model performs across different subsets of data by identifying biases through a fairness analysis. - Understand a model's behavior, particularly the relationship between a model's predictions and input features. - Compare predictions by using a visual comparison tool that requires either two models or a ground truth baseline. |

| Metadata option | Scope | Setup |
|-----------------|-------|-------|
| Agent Platform ML Metadata | Project-specific resource; default | Created automatically with the first pipeline run |
| Knowledge Catalog | Multiple regions and organization-wide stores | More setup effort; requires the Data Lineage API enabled for harvested projects |

## Notes

- The source links "Track the lineage of pipeline artifacts" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/lineage) for the detailed differences between the two options.
- ML Metadata and Experiments belong to `gcp-agent-platform-ml`.
- The "Metadata option" table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/performance-optimization (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Explainable AI: Vertex Explainable AI is deprecated as of March 16, 2026, and access to it will no longer be available on or after March 16, 2027 (https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview, retrieved 2026-11-30).

## Related

- [performance-optimization-objectives-evaluation.md](./performance-optimization-objectives-evaluation.md)
- [performance-optimization-experiments-infrastructure.md](./performance-optimization-experiments-infrastructure.md)
- [performance-optimization-design-choices.md](./performance-optimization-design-choices.md)

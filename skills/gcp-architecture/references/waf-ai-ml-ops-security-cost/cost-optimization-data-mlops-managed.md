---
source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/cost-optimization
---

# AI and ML perspective: Cost optimization (data governance, MLOps automation, managed services)

Second part of the AI and ML perspective cost optimization page: enforce data management and governance practices; automate and streamline with MLOps; use managed services and pre-trained models. Well-organized data encourages dataset reuse, avoids needless duplication, and reduces the effort to obtain high-quality data. A primary benefit of MLOps is "a reduction in costs for technology and personnel".

## Signature / Usage

### Enforce data management and governance practices

#### Establish and adopt a data governance framework

A data governance framework with clearly defined policies, procedures, and roles manages data through its lifecycle and helps improve data quality, enhance security, improve utilization, and reduce redundancy.

- Establish: choose and adapt an existing framework (for example those published by the EDM Council, with options for different industries and organization sizes) that fits your needs and priorities.
- Implement with Google Cloud:
  - Knowledge Catalog is an intelligent data fabric to unify distributed data and automate governance without consolidating datasets in one place (reduces cost to distribute and maintain data, facilitates discovery, promotes reuse). Organize data with data domains and data products; administer access with Google Groups and Knowledge Catalog IAM roles; enable auto data quality to streamline data quality processes.
  - Knowledge Catalog is also a fully managed, scalable metadata management service. Metadata from supported Google Cloud sources is ingested automatically; for sources outside Google Cloud create custom entries; enrich technical metadata with business metadata using aspects; ensure data scientists and ML practitioners have sufficient permissions to access Knowledge Catalog and use search.
  - BigQuery sharing exchanges data assets across organizations: set up data exchanges and ensure curated assets can be viewed as listings; use data clean rooms to securely manage access to sensitive data and partner with external teams; ensure data scientists and ML practitioners have sufficient permissions to view and publish datasets to BigQuery sharing.

#### Make datasets and features reusable throughout the ML lifecycle

Reusing datasets and features across ML projects accelerates model development, reduces infrastructure costs, and frees resources.

- Publish data products to maximize reuse across teams; they can be discovered and used through Knowledge Catalog and BigQuery sharing.
- For tabular and structured datasets, use Agent Platform Feature Store to promote reusability and streamline feature management through BigQuery.
- Store unstructured data in Cloud Storage and govern it with BigQuery object tables and signed URLs.
- Manage vector embeddings by including metadata in Vector Search indexes.

### Automate and streamline with MLOps

Automation avoids duplication of ML activities and reduces the workload of data scientists and ML engineers.

#### Automate and standardize data collection and processing

- **Choose data sources**: database options such as Cloud SQL, Spanner, AlloyDB for PostgreSQL, Firestore, and BigQuery (the choice depends on requirements such as latency on write access (static or dynamic), data volume (high or low), and data format (structured, unstructured, or semi-structured)); data lakes such as Cloud Storage with BigLake; Knowledge Catalog for governing data across sources; streaming events platforms such as Pub/Sub, Dataflow, or Apache Kafka; external APIs.
- **Choose an ingestion tool per source**:
  - Dataflow: batch and stream processing from various sources with ML-component integration; for an event-driven architecture combine it with Eventarc; use GPU and right-fitting capabilities to enhance MLOps and ML job efficiency.
  - Cloud Run functions: event-driven ingestion triggered by changes in data sources for real-time applications.
  - BigQuery: classical tabular data ingestion with frequent access.
- **Transformation and loading**: use Dataflow or Dataform to automate transformations like feature scaling, encoding categorical variables, and creating new features in batch, streaming, or real time; use Feature Store to automate feature creation and management and centralize features for reuse across models and projects.
- **Standardize**: use metadata management services like Knowledge Catalog to standardize data definitions and ensure consistency; use automated training pipelines and orchestration to enforce standardization and avoid the cost of maintaining multiple custom implementations.

#### Automate training pipelines and reuse existing assets

Automated training pipelines accelerate model development, ensure consistency, and reduce redundant effort. See the pipeline function table under Options / Props.

Expand reusability beyond pipelines:

- Feature Store: centralized repository to organize, store, and serve ML features for online and offline use; reuse across projects and models.
- Agent Platform datasets: create and manage datasets centrally to maximize reuse and reduce duplication; teams can search and discover them with Knowledge Catalog.
- Model Registry on Gemini Enterprise Agent Platform: store, manage, and deploy trained models; reuse them in subsequent pipelines or for online prediction.
- Custom containers: package training code and dependencies, store in Artifact Registry, for consistent and reproducible training environments across pipelines and projects.

#### Use Google Cloud services for model evaluation and tuning

These services reduce time to production and the resources needed for continuous training and monitoring.

- **Resource-efficient model evaluation and experimentation**:
  - Start AI projects with experiments before scaling. Track metadata such as dataset version, model parameters, and model type, in addition to code versioning, for reproducibility and comparison.
  - Use Experiments on Agent Platform before full-scale deployment or training jobs, to avoid missing information or deploying the wrong version. It streamlines and automates metadata tracking and discovery via a UI and API for production-ready workloads, and lets you analyze and compare performance metrics across models.
  - After training, continuously monitor performance and data drift with Model Monitoring on Gemini Enterprise Agent Platform, which directly accesses models in Model Registry and automates monitoring for data and results through online and batch predictions; results can be exported to BigQuery.
- **Choose optimal strategies to automate training**:
  - Hyperparameter tuning: use Agent Platform hyperparameter tuning (advanced algorithms explore the hyperparameter space); consider Bayesian optimization techniques, especially for complex models and large datasets.
  - Distributed training: for large datasets and complex models, use Agent Platform distributed training infrastructure to train on multiple machines and significantly reduce training time and associated costs. Tools: Agent Platform tuning (supervised fine-tuning of Gemini, Imagen, and other models); Agent Platform Managed Training or Ray on Gemini Enterprise Agent Platform for custom distributed training. Choose optimized ML frameworks like Keras and PyTorch that support distributed training and efficient resource use.
- **Use explainable AI**: understand why a model makes decisions and identify biases or improvement areas. Feature-based: analyze feature attributions to see which features are most influential (guides feature engineering, improves interpretability). Example-based: use nearest-neighbor search to return the training-set examples most similar to the input; similar inputs generally yield similar predictions.

### Use managed services and pre-trained models

Adopt an incremental approach to model selection and development to avoid the excessive cost of starting afresh every time; use ML frameworks, managed services, and pre-trained models.

#### Use notebooks for exploration and experiments

Notebook environments give an interactive, collaborative space to explore data, develop models, share knowledge, and iterate; they accelerate development, code reviews, and knowledge transfer and reduce duplicated effort. Instead of procuring and managing expensive hardware, use the scalable, on-demand Agent Platform Workbench and Colab Enterprise.

- Agent Platform Workbench: Jupyter notebook environment for the entire data science workflow; BigQuery and Cloud Storage integrations to access and explore data; scheduled executions to automate recurring model updates; run a notebook on a Managed Service for Apache Spark cluster to process data quickly; run a notebook as a step in Agent Platform Pipelines.
- Colab Enterprise: collaborative, managed notebook environment with Google Cloud security and compliance capabilities; ideal if priorities include collaborative development and reducing infrastructure management effort; share a notebook with a single user, Google group, or Google Workspace domain with access controlled through IAM; integrates with Agent Platform and BigQuery features and Gemini AI-powered assistance.
- Integrate notebooks with version control tools like Git to track changes and revert.

#### Start with existing and pre-trained models

Starting with pre-trained models eliminates training from scratch and significantly reduces cost and development time.

- Reduce training and development costs: select an appropriate model or API per ML task and combine them into an end-to-end process. Model Garden groups models into: Google models like the Gemini family and Imagen; open models like Gemma and Llama; third-party models from partners like Anthropic.
- Google Cloud AI and ML APIs (integrate AI capabilities without building models): Cloud Vision API (image analysis, content moderation, automated data entry); Cloud Natural Language API (customer feedback analysis, content categorization, social media trends); Speech-to-Text API (audio to text, wide range of languages and dialects); Document AI API (extract, classify, understand data in documents); Dialogflow API (chatbots and voice assistants); Gemini API (access to Google's most capable general-purpose AI model).
- Reduce tuning costs: fine-tune pre-trained models on specific datasets to reduce data and compute needs:
  - Learning transfer: use knowledge from a pre-trained model for a new task; less data and compute time.
  - Adapter tuning (parameter-efficient tuning): adapt models to new tasks or domains without full fine-tuning; significantly lower compute and a smaller dataset.
  - Supervised fine tuning: adapt model behavior with a labeled dataset; simplifies management of underlying infrastructure and the development effort of a custom training job.
- Explore and experiment with Agent Studio on Gemini Enterprise Agent Platform to rapidly test, prototype, and deploy generative AI applications: integration with Model Garden (quick access to the latest models, efficient deployment); unified access to specialized models and APIs (chat, text, media, translation, speech).

#### Use managed services to train or serve models

Managed services reduce the cost of training and simplify infrastructure management.

- Agent Platform Managed Training: fully managed environment to train at scale; prebuilt containers with popular ML frameworks or your own custom containers; Google Cloud handles provisioning, scaling, and maintenance.
- Agent Platform Inference: handles infrastructure scaling, load balancing, and request routing; high availability and performance without manual intervention.
- Ray on Gemini Enterprise Agent Platform: fully managed Ray cluster for complex custom AI workloads that perform many computations (hyperparameter tuning, model fine-tuning, distributed model training, and reinforcement learning from human feedback) without managing your own infrastructure.
- For efficient resource utilization, see "Optimize resource allocation" in [cost-optimization.md](./cost-optimization.md).

## Options / Props

### Training pipeline functions

| Function | Google Cloud services and features |
|---|---|
| Orchestration: Define complex ML workflows consisting of multiple steps and dependencies. You can define each step as a separate containerized task, which helps you manage and scale individual tasks with ease. | - To create and orchestrate pipelines, use Agent Platform Pipelines or Kubeflow Pipelines. These tools support simple data transformation, model training, model deployment, and pipeline versioning. They let you define dependencies between steps, manage data flow, and automate the execution of the entire workflow. - For complex operational tasks with heavy CI/CD and extract, transform, and load (ETL) requirements, use Managed Service for Apache Airflow. If you prefer Airflow for data orchestration, Managed Airflow is a compatible managed service that's built on Airflow. - For pipelines that are managed outside of Agent Platform Pipelines, use Workflows for infrastructure-focused tasks like starting and stopping VMs or integrating with external systems. - To automate your CI/CD process, use Cloud Build with Pub/Sub. You can set up notifications and automatic triggers for when new code is pushed or when a new model needs to be trained. - For a fully-managed, scalable solution for pipeline management, use Cloud Data Fusion. |
| Versioning: Track and control different versions of pipelines and components to ensure reproducibility and auditability. | Store Kubeflow pipeline templates in a Kubeflow Pipelines repository in Artifact Registry. |
| Reusability: Reuse existing pipeline components and artifacts, such as prepared datasets and trained models, to accelerate development. | Store your pipeline templates in Cloud Storage and share them across your organization. |
| Monitoring: Monitor pipeline execution to identify and address any issues. | Use Logging and Monitoring. For more information, see Monitor resources continuously with dashboards, alerts, and reports. |

### Ingestion tool choice

| Tool | Use for |
|------|---------|
| Dataflow | Batch and stream processing from various sources with ML-component integration; with Eventarc for event-driven architecture |
| Cloud Run functions | Event-driven ingestion triggered by data source changes, for real-time applications |
| BigQuery | Classical tabular data ingestion with frequent access |

## Notes

- Model Monitoring scope: the Model Monitoring documentation (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview, retrieved 2026-11-30) states that "Model Monitoring lets you run monitoring jobs as needed or on a regular schedule to track the quality of your tabular models" and that "Model Monitoring v2 is in Preview" (v1 is generally available). Do not assume that Model Monitoring v2 is generally available or that it covers non-tabular or generative models; for generative AI, use the Gen AI evaluation service and Cloud Monitoring metrics. Model Monitoring is covered by gcp-agent-platform-ml.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/cost-optimization (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Explainable AI: Vertex Explainable AI is deprecated as of March 16, 2026, and access to it will no longer be available on or after March 16, 2027 (https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview, retrieved 2026-11-30).
- Split from the same source page as [cost-optimization.md](./cost-optimization.md); this page covers the H2 sections "Enforce data management and governance practices", "Automate and streamline with MLOps", and "Use managed services and pre-trained models".
- The "Ingestion tool choice" table in Options / Props summarizes the source's prose; the source has no such table.
- Product-level how-to belongs to `gcp-bigquery`, `gcp-data-pipelines` (Dataflow, Managed Airflow, Data Fusion), `gcp-agent-platform-ml`, `gcp-agent-platform` (Model Garden, Gemini, Agent Studio).

## Related

- [cost-optimization.md](./cost-optimization.md)
- [operational-excellence.md](./operational-excellence.md)
- [ai-ml.md](./ai-ml.md)

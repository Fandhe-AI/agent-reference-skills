---
source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/operational-excellence
---

# AI and ML perspective: Operational excellence

Principles and recommendations to build and operate robust AI and ML systems on Google Cloud, aligned with the operational excellence pillar of the Well-Architected Framework. They help set up foundational elements such as observability, automation, and scalability. "Operational excellence within the AI and ML domain is the ability to seamlessly deploy, manage, and govern the AI and ML systems and pipelines that help drive your organization's strategic objectives."

Core principles: build a robust foundation for model development; automate the model development lifecycle; implement observability; build a culture of operational excellence; design for scalability.

## Signature / Usage

### Build a robust foundation for model development

A strong foundation enables consistent workflows, automates critical steps to reduce errors, and ensures models can scale with demand and be updated, improved, and retrained seamlessly.

#### Define the problems and the required outcomes

- Before any AI or ML project, "you must have a clear understanding of the business problems to be solved and the required outcomes".
- Outline the business objectives and break them down into measurable key performance indicators (KPIs).
- Document problem definitions and hypotheses in a Jupyter notebook environment with Gemini Enterprise Agent Platform Workbench.
- Use Git for versioning of code and documents, and to document projects, goals, and assumptions.
- Develop and manage prompts for generative AI applications with Agent Studio on Gemini Enterprise Agent Platform.

#### Collect and preprocess the necessary data

- Preprocessing and transformation: Dataflow (Apache Beam), Managed Service for Apache Spark (Apache Spark), or BigQuery if an SQL-based process is appropriate.
- Validate schemas and detect anomalies with TensorFlow Data Validation (TFDV); use automated data quality scans in BigQuery where applicable.
- For generative AI, data quality includes accuracy, relevance, diversity, and alignment with the required output characteristics.
- Where real-world data is insufficient or imbalanced, generate synthetic data to improve robustness and generalization. Use BigQuery DataFrames to create synthetic datasets from existing patterns or to augment training data. Synthetic data is "particularly valuable for generative AI" because it can improve prompt diversity and robustness.
- For fine-tuning datasets for generative AI models, consider the synthetic data generation capabilities in Gemini Enterprise Agent Platform.
- For fine-tuning or reinforcement learning from human feedback (RLHF), ensure labels accurately reflect the quality, relevance, and safety of generated outputs.

#### Select an appropriate ML approach

- Consider model complexity and computational needs.
- Depending on the task (classification, regression, generation): Agent Platform custom training for custom model building, AutoML for simpler ML tasks, pretrained models from Model Garden for common applications (text, image, code generation).
- Fine-tune a pretrained foundation model to reach optimal performance for a specific use case.
- For high-performance custom training, configure Cloud TPU or GPU resources to accelerate training and inference of deep-learning models such as LLMs and diffusion models.

#### Set up version control for code, models, and data

- Code: use tools like GitHub or GitLab (collaboration, branching strategies, CI/CD integration).
- Container images and pipeline components: Artifact Registry (scalable storage, versioning, integrates with Cloud Build and Cloud Deploy).
- Data artifacts (training and evaluation datasets): BigQuery or Cloud Storage for storage and versioning.
- Metadata and pointers to data locations: your version control system or a separate data catalog.
- Feature data consistency and versioning: Agent Platform Feature Store.
- Model artifacts (binaries and metadata): Model Registry on Gemini Enterprise Agent Platform (store, organize, deploy model versions).
- Model reliability: Model Monitoring on Gemini Enterprise Agent Platform to detect data drift, track performance, and identify anomalies in production. For generative AI systems, monitor shifts in output quality and safety compliance.

### Automate the model development lifecycle

Automation reduces manual effort, standardizes processes, and lowers the risk of errors; it enables faster iteration, consistent deployment across environments, and more reliable outcomes.

#### Use a managed pipeline orchestration system

- Use Gemini Enterprise Agent Platform Pipelines to automate every step of the ML lifecycle from data preparation to training, evaluation, and deployment.
- Automate recurring tasks with scheduled pipeline runs, monitor workflows with execution metrics, and develop reusable pipeline templates.
- For generative AI, which often needs steps like prompt engineering, response filtering, and human-in-the-loop evaluation, Agent Platform Pipelines can automate these steps, including evaluation of generated outputs against quality metrics and safety guidelines. Automated workflows can also include data augmentation techniques to improve prompt diversity and robustness.

#### Implement CI/CD pipelines

- Use Cloud Build to automate building, testing, and deployment of ML models; it is particularly effective when running test suites for application code (infrastructure, dependencies, model packaging).
- ML systems need extra steps: stress test the models under varying loads, perform bulk evaluations across diverse datasets, validate data integrity before retraining. Simulate realistic workloads with Locust, Grafana k6, or Apache JMeter; identify bottlenecks by monitoring latency, error rate, and resource utilization in Cloud Monitoring.
- For generative AI, testing must include evaluations specific to the generated content type (text quality, image fidelity, code functionality), using automated metrics such as perplexity for language models or human-in-the-loop evaluation for aspects like creativity and safety.
- Integrate Cloud Build with other services: Agent Platform Pipelines for automated model evaluation, BigQuery for large-scale data analysis, Dataflow pipeline validation for feature validation.
- Use Agent Platform for continuous training to retrain automatically on new data. For generative AI, retraining might mean automatically updating models with new training data or prompts; use Agent Platform Model Garden to select the latest base models available for tuning.

#### Implement safe and controlled model releases

- Use a release approach that detects issues early, validates performance, and rolls back quickly.
- Package ML models and applications into container images and deploy with Cloud Deploy; models can be deployed to Agent Platform endpoints.
- Use controlled releases such as canary releases. For applications that use managed models like Gemini, "we recommend that you gradually release new application versions to a subset of users before the full deployment", especially because generative AI outputs can vary.
- For fine-tuned models, use Cloud Deploy to manage model-version deployment with a canary strategy. For both managed and fine-tuned models, the goal is to test changes with a limited audience before releasing to all users.
- Validation: Experiments on Gemini Enterprise Agent Platform to compare new models against existing ones; Agent Platform model evaluation to assess performance. For generative AI, define evaluation metrics aligned with the use case and potential risks; the Gen AI evaluation service can assess toxicity, coherence, factual accuracy, and adherence to safety guidelines.
- Rollback plan: for traditional ML, Model Monitoring on Agent Platform detects data drift and performance degradation. For generative AI, track relevant metrics and set up alerts for shifts in output quality or emergence of harmful content using Agent Platform model evaluation with Cloud Logging and Monitoring; configure alerts on generative AI-specific metrics to trigger rollback. Use insights from Model Registry to track lineage and revert to the most recent stable version.

### Implement observability

AI and ML behavior changes over time due to data or environment changes and model updates; this is especially true for generative AI because outputs can be highly variable and subjective.

#### Monitor performance continuously

- Use metrics and success criteria for ongoing post-deployment evaluation.
- Model Monitoring on Agent Platform: track performance, identify training-serving skew and prediction drift, and receive alerts that trigger retraining or other interventions.
- For skew monitoring, construct a golden dataset that represents the ideal data distribution, use TFDV to analyze training data and establish a baseline schema, and configure Model Monitoring to compare input data distribution against the golden dataset.
- Traditional ML metrics: accuracy, precision, recall, F1-score, AUC-ROC, log loss. Define custom alert thresholds in Model Monitoring.
- Generative AI: use the Gen AI evaluation service to continuously monitor production output; enable automatic evaluation metrics for response quality, safety, instruction adherence, grounding, writing style, and verbosity; incorporate human-in-the-loop evaluation for quality, relevance, safety, and adherence to guidelines.
- Create feedback loops that automatically retrain models with Agent Platform Pipelines when Model Monitoring triggers an alert.

#### Evaluate models during development

- Thoroughly evaluate LLMs and other generative AI models before deployment, using Agent Platform model evaluation.
- Agent Platform rapid evaluation lets Google Cloud automatically run evaluations from your dataset and prompts.
- Define and integrate custom metrics specific to the use case; integrate human-in-the-loop workflows with Agent Platform Model Evaluation.
- Use adversarial testing to identify vulnerabilities and failure modes; use subgroup analysis and counterfactual generation to identify and mitigate biases.
- Use insights from development-phase evaluations to define the production model monitoring strategy.

#### Monitor for availability

- Use Monitoring for health and performance of deployed endpoints and infrastructure. For Agent Platform endpoints, track request rate, error rate, latency, and resource utilization, and alert on anomalies.
- Monitor underlying infrastructure (Compute Engine instances, Google Kubernetes Engine (GKE) clusters, Cloud TPU and GPUs); get automated optimization recommendations from Active Assist.
- If you use autoscaling, monitor its behavior to ensure it responds appropriately to traffic changes.
- Track status of model deployments, including canary releases and rollbacks, by integrating Cloud Deploy with Monitoring. Monitor security threats and vulnerabilities with Security Command Center.

#### Set up custom alerts for business-specific thresholds

Set up custom alerting based on thresholds specific to business objectives:

- Logging: collect, store, and analyze logs from all components.
- Monitoring: custom dashboards and custom metrics; alerts integrated with incident management tools like PagerDuty or Slack.
- Error Reporting: automatically capture and analyze errors and exceptions.
- Cloud Trace: analyze performance of distributed systems; useful for latency between pipeline components.
- Cloud Profiler: continuously analyze production code performance (CPU or memory bottlenecks).

### Build a culture of operational excellence

Shift focus from just building models to building sustainable, reliable, and impactful AI solutions; prioritize automation, standardization, and ethical considerations.

- **Champion automation and standardization**: embed automation and standardized practices into every lifecycle stage; automation reduces manual errors, standardization makes processes repeatable and scalable across teams and projects.
- **Prioritize continuous learning and improvement**: encourage teams to stay up to date with AI and ML advances and to learn from past projects.
- **Cultivate accountability and ownership**: clearly defined roles, responsibilities, and metrics for success; transparent ways to measure progress.
- **Embed AI ethics and safety considerations**: consider ethics at every stage; foster discussions on fairness, bias, and societal impact; clear principles and accountability mechanisms.

### Design for scalability

#### Plan for capacity and quotas

- Assess future growth with business stakeholders and define infrastructure requirements.
- Use Monitoring to analyze historical utilization, identify trends, and project needs; run regular load tests.
- Know the Google Cloud quotas for services you use (Compute Engine, Agent Platform, Cloud Storage); proactively request increases through the Google Cloud console, justified with forecasting and load-test data. Monitor quota usage and alert as usage approaches limits.
- Optimize for demand: rightsize resources, use Spot VMs for fault-tolerant batch workloads, implement autoscaling.

#### Prepare for peak events

- Document your peak event strategy and conduct regular drills.
- Configure autoscaling policies in Compute Engine and GKE to scale up aggressively on spikes; for predictable peaks, consider predictive autoscaling; use custom Monitoring metrics to trigger autoscaling on application-specific signals.
- Distribute traffic with Cloud Load Balancing (choose the type per application needs; global load balancing for geographically distributed users); for complex microservices-based architectures consider Cloud Service Mesh.
- Cache static content at the edge with Cloud CDN.
- Cache frequently accessed data with a fully managed in-memory datastore: Memorystore for Valkey, Memorystore for Redis, or Memorystore for Redis Cluster.
- Decouple components with Pub/Sub (real-time messaging) and Cloud Tasks (asynchronous task execution).

#### Scale applications for production

- Managed services: Agent Platform distributed training and Gemini Enterprise Agent Platform Inference. Inference lets you configure machine types for prediction nodes when deploying to an endpoint or requesting batch predictions; for some configurations you can add GPUs. Choose machine type and accelerators to optimize latency, throughput, and cost.
- Ray on Gemini Enterprise Agent Platform scales complex AI and Python applications and custom workloads across distributed resources: it handles cluster management, task scheduling, and data transfer; integrates with Agent Platform training, prediction, and pipelines; provides fault tolerance and autoscaling; offers a unified framework for distributed training, hyperparameter tuning, reinforcement learning, and model serving. Use Ray for distributed data preprocessing with Dataflow or Managed Service for Apache Spark, accelerated training, scalable hyperparameter tuning, reinforcement learning, and parallelized batch prediction.

## Options / Props

| Concern | Google Cloud products the source names |
|---------|----------------------------------------|
| Problem definition, notebooks | Gemini Enterprise Agent Platform Workbench, Agent Studio |
| Data preprocessing | Dataflow, Managed Service for Apache Spark, BigQuery, TFDV, BigQuery DataFrames |
| ML approach | Agent Platform custom training, AutoML, Model Garden, Cloud TPU, GPUs |
| Versioning | Artifact Registry, BigQuery, Cloud Storage, Agent Platform Feature Store, Model Registry |
| Orchestration and CI/CD | Agent Platform Pipelines, Cloud Build, Cloud Deploy, Agent Platform endpoints |
| Evaluation | Experiments, Agent Platform model evaluation, Gen AI evaluation service, rapid evaluation |
| Monitoring and alerting | Model Monitoring, Monitoring, Logging, Error Reporting, Cloud Trace, Cloud Profiler, Active Assist, Security Command Center |
| Scaling | Compute Engine / GKE autoscaling, Cloud Load Balancing, Cloud Service Mesh, Cloud CDN, Memorystore, Pub/Sub, Cloud Tasks, Spot VMs, Ray on Gemini Enterprise Agent Platform |

## Notes

- Model Monitoring scope: the Model Monitoring documentation (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview, retrieved 2026-11-30) states that "Model Monitoring lets you run monitoring jobs as needed or on a regular schedule to track the quality of your tabular models" and that "Model Monitoring v2 is in Preview" (v1 is generally available). Do not assume that Model Monitoring v2 is generally available or that it covers non-tabular or generative models; for generative AI, use the Gen AI evaluation service and Cloud Monitoring metrics. Model Monitoring is covered by gcp-agent-platform-ml.
- Source inconsistency: the source says to focus on "metrics like accuracy, precision, recall, F1-score, AUC-ROC, and log loss" and to "Define custom thresholds for alerts in Model Monitoring on Agent Platform"; the Model Monitoring documentation (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview, retrieved 2026-11-30) lists the monitoring objectives as "Input feature data drift" ("Measures the distribution of input feature values compared to a baseline data distribution"), "Output inference data drift" and "Feature attribution", and states that it tracks "the quality of your tabular models". Model Monitoring alert thresholds apply to these distribution and attribution metrics, not to accuracy, precision, recall, F1-score, AUC-ROC or log loss, which need ground-truth labels. To alert on those quality metrics, compute them with model evaluation on labeled production data and send them to Cloud Monitoring; use Model Monitoring for drift and attribution. Model Monitoring and model evaluation are covered by gcp-agent-platform-ml, and Cloud Monitoring by gcp-observability.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/operational-excellence (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Product-level how-to belongs to the product skills: `gcp-agent-platform-ml` (MLOps, Pipelines, Model Registry, Feature Store, Model Monitoring), `gcp-agent-platform` (Gemini, Agent Studio), `gcp-observability`, `gcp-devops` (Cloud Build, Cloud Deploy, Artifact Registry), `gcp-data-pipelines`.

## Related

- [ai-ml.md](./ai-ml.md)
- [security-goals-and-data.md](./security-goals-and-data.md)
- [cost-optimization.md](./cost-optimization.md)

---
source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/performance-optimization
---

# AI and ML perspective: Performance optimization, objectives and evaluation

The performance optimization document of the Well-Architected Framework AI and ML perspective gives principles and recommendations to optimize the performance of AI and ML workloads on Google Cloud, aligned with the performance optimization pillar. This page covers the overview and the first core principle; the other principles are in sibling pages.

## Signature / Usage

### Overview

- AI and ML performance directly affects business drivers like revenue, costs, and customer satisfaction. Performance optimization often involves trade-offs (for example a design choice giving the required performance might raise costs); "the recommendations in this document prioritize performance over other considerations".
- Decisions on model architecture, parameters, and training strategy must consider the entire lifecycle and the deployment environment: very large LLMs can be highly performant on massive training infrastructure but might not perform well in capacity-constrained environments like mobile devices.
- Core principles: (1) Establish performance objectives and evaluation methods; (2) Run and track frequent experiments; (3) Build and automate training and serving infrastructure; (4) Match design choices to performance requirements; (5) Link performance metrics to design and configuration choices.

### Establish performance objectives and evaluation methods

Translate business goals into measurable KPIs (total revenue, costs, conversion rate, retention or churn rate, customer satisfaction, employee satisfaction).

#### Define realistic objectives

- Per SRE best practices, service objectives must reflect a performance level that satisfies typical customers and be realistic in scale and feature performance. Unrealistic objectives waste resources for minimal gains; the highest-performing model might not give optimal business outcomes because it may need more time and cost to train and run.
- Distinguish and prioritize quality and performance objectives. *Quality* refers to inherent characteristics that determine the value of an entity. *Performance* refers to how efficiently and effectively an entity functions or carries out its intended purpose.
- You must translate business goals into technical requirements that determine quality and performance metrics when selecting models and deciding how to train them.
- Gemini Enterprise Agent Platform provides an evaluation service for standardized, repeatable tracking of quality metrics. *Prediction efficiency* indicates how well a model performs in production or at inference time; monitor with Cloud Monitoring and Model Monitoring on Gemini Enterprise Agent Platform.
- Fraud detection example. Unrealistic objective: detect 100% of fraudulent transactions accurately within one nanosecond at a peak of 100 billion transactions per second. Realistic objective: detect fraudulent transactions with 95% accuracy in 100 milliseconds for 90% of online predictions during US working hours at a peak volume of one million transactions per second. Metrics: classification quality via recall, F1 score, and accuracy; speed via inference latency; because detecting potentially fraudulent transactions might be more valuable than accuracy, a realistic goal might be a high recall with a p90 latency below 100 milliseconds.

#### Monitor performance at all stages of the model lifecycle

Monitoring KPIs and deviations helps decide when to stop a training job, whether production performance is degrading, and improves cost and time-to-market.

- **During experimentation and training**: ML engineers must visualize quality and performance metrics per trial, model graphs and metrics such as histograms of weights and biases, and training data, and profile training algorithms on different hardware. Recommendations: TensorBoard for model quality (compatible with XGBoost, JAX, Flax, PyTorch, XLA-based frameworks on Cloud TPU, TensorFlow); Experiments on Gemini Enterprise Agent Platform integrated with managed Agent Platform TensorBoard for experiment tracking (we recommend the principle of least privilege so multiple teams and individuals can track experiments); Agent Platform exports metrics to Monitoring for training and experimentation efficiency; the Ops Agent or NVIDIA Data Center GPU Manager (DCGM) for NVIDIA GPU monitoring; an interactive shell session in the training container for deep debugging of a Managed Training job.
- **Serving, streaming prediction**: after exporting a model to Model Registry, create an Agent Platform endpoint. Model Monitoring identifies large changes in the distribution of input or output features and monitors feature attributions against a baseline (the training set or past production traffic); a changed serving distribution might imply reduced predictive performance. Choose a monitoring objective (input feature drift, output drift, feature attribution); Model Monitoring v2 monitors models on Agent Platform and on self-hosted services like GKE, at model level rather than endpoint level. For generative AI serving, Gemini models provide built-in metrics like time to first token (TTFT) in Metrics Explorer, and the model observability dashboard shows throughput, latency, and error rates.
- **Serving, batch prediction**: run standard evaluation jobs in the Agent Platform evaluation service; Model Monitoring supports batch inferences; for Batch workloads use the metrics in Metrics Explorer.

#### Automate evaluation for reproducibility and standardization

To ensure reproducibility and scalability, you must automate the evaluation process. Steps: (1) define quantitative and qualitative indicators; (2) choose appropriate data sources and techniques; (3) standardize the evaluation pipeline.

- *Computation-based metrics* use numeric formulas; training loss may differ from business-relevant evaluation metrics (a supervised fraud model might train with cross-entropy loss, but recall is more relevant for inference). The evaluation service provides recall, precision, and area under the precision-recall curve (AuPRC). *Qualitative indicators* (fluency, entertainment value) can't be computed objectively; use LLM-as-a-judge or human labeling services like Labelbox.
- An evaluation is statistically significant only on a minimum volume of varied examples. Approaches: **Golden dataset** (trusted, consistent, accurate samples reflecting the production probability distribution); **LLM-as-a-judge** (relevant only where an LLM can evaluate the model); **User feedback** captured as part of production traffic. Use BigQuery (SQL commands for inference tasks like natural language processing and machine translation) or Cloud Storage (cost-efficient for large datasets) as data sources, including for the evaluation service.
- Standardize the pipeline with: the Agent Platform evaluation service (primitives to track model performance in the ML lifecycle); the Gen AI evaluation service (evaluate any generative model or application and benchmark against your own criteria; also prompt engineering, RAG, and AI agent optimization); Agent Platform automatic side-by-side (AutoSxS) tool (pairwise model-based evaluation); Kubeflow evaluation components.

## Options / Props

| Evaluation tool | Purpose |
|-----------------|---------|
| Agent Platform evaluation service | Ready-to-use primitives to track model performance in the ML lifecycle |
| Gen AI evaluation service | Evaluate any generative model or application against your own criteria |
| AutoSxS | Pairwise model-based evaluation |
| Kubeflow model evaluation components | Run model evaluations in pipelines |

| Evaluation data approach | Description |
|--------------------------|-------------|
| Golden dataset | Trusted, consistent, accurate samples reflecting production distribution |
| LLM-as-a-judge | An LLM evaluates generative model output |
| User feedback | Direct feedback captured as part of production traffic |

## Notes

- Model Monitoring scope: the Model Monitoring documentation (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview, retrieved 2026-11-30) states that "Model Monitoring lets you run monitoring jobs as needed or on a regular schedule to track the quality of your tabular models" and that "Model Monitoring v2 is in Preview" (v1 is generally available). Do not assume that Model Monitoring v2 is generally available or that it covers non-tabular or generative models; for generative AI, use the Gen AI evaluation service and Cloud Monitoring metrics. Model Monitoring is covered by gcp-agent-platform-ml.
- Product how-to belongs to `gcp-agent-platform` and `gcp-agent-platform-ml` (evaluation, Experiments, Model Monitoring) and `gcp-observability`; the source has a trailing Contributors list, not distilled.
- This document was distilled from one official page and split into four pages along its H2 sections.
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/performance-optimization (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [performance-optimization-experiments-infrastructure.md](./performance-optimization-experiments-infrastructure.md)
- [performance-optimization-design-choices.md](./performance-optimization-design-choices.md)
- [performance-optimization-lineage-explainability.md](./performance-optimization-lineage-explainability.md)

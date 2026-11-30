---
source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/cost-optimization
---

# AI and ML perspective: Cost optimization (measure costs and optimize resource allocation)

Principles and recommendations to optimize the cost of AI systems throughout the ML lifecycle, aligned with the cost optimization pillar of the Well-Architected Framework. To maximize business value and align spending with business goals, "you need to understand the cost drivers, proactively optimize costs, set up spending controls, and adopt FinOps practices". This page covers the first two principles; the other three are in [cost-optimization-data-mlops-managed.md](./cost-optimization-data-mlops-managed.md).

Core principles: define and measure costs and returns; optimize resource allocation; enforce data management and governance practices; automate and streamline with MLOps; use managed services and pre-trained models.

## Signature / Usage

### Define and measure costs and returns

Define and measure both cloud resource costs and the business value of AI and ML initiatives. Billing and cost management tools named: Cloud Billing reports and tables; Data Studio dashboards, budgets, and alerts; Cloud Monitoring; Cloud Logging.

#### Establish business goals and KPIs

Align technical choices with business goals and KPIs.

- **Define strategic objectives and ROI-focused KPIs**: align projects with objectives like revenue growth, cost reduction, customer satisfaction, and efficiency; engage stakeholders; define objectives that are specific, measurable, attainable, relevant, and time-bound (SMART). Example SMART objective: "Reduce chat handling time for customer support by 15% in 6 months by using an AI chatbot".
- KPI categories to measure progress and ROI:
  - Costs for training, inference, storage, and network resources, including unit costs (cost per inference, data point, or task); track with Cloud Billing reports and Monitoring dashboards.
  - Business value metrics: revenue growth, cost savings, customer satisfaction, efficiency, accuracy, adoption; track with BigQuery analytics and Looker dashboards.
  - Industry-specific metrics: retail (revenue lift and churn); healthcare (patient time and patient outcomes); finance (fraud reduction).
  - Project-specific metrics, tracked with Experiments on Gemini Enterprise Agent Platform and evaluation: predictive AI (accuracy and precision); generative AI (adoption, satisfaction, content quality); computer vision AI (accuracy).
- **Foster a culture of cost awareness and continuous optimization**: adopt FinOps principles so each project has estimated costs and ways to measure actual costs throughout its lifecycle; costs and business benefits must have assigned owners and clear accountability.
- **Drive value and continuous optimization through iteration and feedback**: map applications to business goals and measure ROI; validate ROI hypotheses with pilot projects and an iterative cycle:
  1. Monitor continuously and analyze data (KPIs and costs, deviations and optimization opportunities).
  2. Make data-driven adjustments (strategies, models, infrastructure, resource allocation).
  3. Refine iteratively (adapt objectives and KPIs to what you learned and evolving needs).
  4. Establish a feedback loop (review performance, costs, and value with stakeholders).

#### Manage billing data with Cloud Billing and labels

- Organize and label resources:
  - Structure projects and resources in a hierarchy reflecting organizational structure and AI and ML workflows (organizations, folders, projects) to track costs at different levels.
  - Apply meaningful labels: project, team, environment, model name, dataset, use case, performance requirements.
  - Keep labeling conventions consistent across all AI and ML projects.
- Use billing-related tools:
  - Export billing data to BigQuery for detailed analysis and reporting.
  - Write custom SQL in BigQuery to aggregate costs by labels, projects, or time periods and attribute costs to activities such as model training, hyperparameter tuning, or inference.
  - Use BigQuery analytics to identify cost anomalies or unexpected spending spikes.
  - Use the anomaly detection dashboard in Cloud Billing to identify and manage unexpected costs.
  - Use Google Cloud's cost allocation feature to distribute costs across teams or departments by resource usage (accountability and transparency).
  - Explore prebuilt Cloud Billing reports; filter and customize them for specific AI and ML projects or services.

#### Monitor resources continuously with dashboards, alerts, and reports

- **Create a reporting system**: create scheduled reports and share them with stakeholders.
  - Monitoring collects metrics from applications, infrastructure, and services like Compute Engine, Google Kubernetes Engine (GKE), and Cloud Run functions; use the prebuilt dashboard or custom dashboards (model performance, API calls, business-level KPIs).
  - Logging centralizes logs. Use logs to: track costs and utilization of CPU, memory, storage, and network; identify over-provisioning (unnecessary costs) and under-provisioning (slower training, possible performance issues); identify idle or underutilized resources such as VMs and GPUs and shut down or rightsize them; identify cost spikes.
  - Looker or Data Studio for interactive dashboards and reports connected to sources such as BigQuery and Monitoring.
- **Set alert thresholds based on key KPIs**: determine thresholds that trigger alerts (meaningful thresholds help avoid alert fatigue); create alerting policies in Monitoring, for example when accuracy drops below a threshold or latency exceeds a limit; alerts based on log data can notify about potential cost issues in real time.

### Optimize resource allocation

Align resource allocation with workload needs to avoid unnecessary expenses while giving workloads the resources they need.

#### Use autoscaling to dynamically adjust resources

Benefits: cost and performance optimization (no paying for idle resources while still having resources at peak load); improved efficiency; increased agility (quick response to changing demands, high availability).

- Training: use managed services like Gemini Enterprise Agent Platform or GKE (built-in autoscaling for training jobs); configure autoscaling policies to scale training instances on metrics like CPU utilization, memory usage, and job queue length; use custom scaling metrics to fine-tune behavior.
- Inference: deploy on scalable platforms like Gemini Enterprise Agent Platform Inference, GPUs on GKE, or Cloud TPU on GKE; autoscale replicas on request rate, latency, and resource utilization; use load balancing to distribute traffic evenly and ensure high availability.

#### Start with small models and datasets

Test ML hypotheses at small scale and iterate. Benefits: reduced costs from the start; faster iteration; reduced complexity; efficient resource utilization (less chance of over-provisioning).

- **Use sample data first**: train on a representative subset of data.
- **Experiment by using notebooks**: start with smaller instances and scale as needed; Gemini Enterprise Agent Platform Workbench is a managed Jupyter notebook environment suited to experimentation.
- **Start with simpler or pre-trained models**: use Model Garden to discover pre-trained models (fewer computational resources); increase complexity gradually as performance requirements demand. Use pre-trained models for tasks like image classification and natural language processing, and fine-tune on smaller datasets initially to save training costs. Use BigQuery ML for structured data; it lets you create and deploy models inside BigQuery and can be cost-effective for initial experimentation because of the pay-per-query pricing model.
- **Scale for resource optimization**: start with smaller instances and adjust size or number when necessary.

#### Discover resource requirements through experimentation

Resource requirements vary significantly; discover them through systematic experimentation and right-size training and serving resources.

1. **Start with a baseline**: from initial estimates; use the Google Cloud pricing calculator for new workloads or an existing billing report.
2. **Understand your quotas**: before extensive experiments, learn project quotas for the resources and APIs you plan to use; quotas determine the range of configurations you can realistically test.
3. **Experiment systematically**: adjust number of CPUs, memory, number and type of GPUs and Cloud TPU, and storage capacity; Gemini Enterprise Agent Platform Managed Training and Agent Platform Inference let you try different machine types and configurations.
4. **Monitor utilization, cost, and performance**: for each configuration track utilization, cost, and key metrics such as training time, inference latency, and model accuracy. Use the Agent Platform console for utilization and performance, Monitoring for detailed metrics, Cloud Billing reports and Monitoring dashboards for costs, and profiling tools like Agent Platform TensorBoard to find bottlenecks.
5. **Analyze costs**: compare cost and performance per configuration to find the most cost-effective option.
6. **Establish resource thresholds and improvement targets based on quotas**: define thresholds where scaling yields diminishing returns (for example minimal reduction in training time or latency for a significant cost increase); consider project quotas; determine the point where the cost and potential quota implications of further scaling are no longer justified by performance gains.
7. **Refine iteratively**: repeat with refined configurations; always keep resource usage within allocated quotas and aligned with cost-benefit thresholds.

#### Use MLOps to reduce inefficiencies

MLOps is "a set of practices that automate and streamline the ML lifecycle, from model development to deployment and monitoring".

- **Align MLOps with cost drivers**: identify the primary cost drivers in the ML lifecycle, then prioritize MLOps features that address the most impactful drivers.
- **Implement MLOps for cost optimization** (common practices):
  - Version control (Git) for code, data, and models: reproducibility, collaboration, avoids costly rework.
  - CI/CD with Cloud Build and Artifact Registry: automate building, testing, and deployment; efficient resource use and fewer manual interventions.
  - Observability with Monitoring and Logging: track production model performance, identify issues, alert for proactive intervention; maintain accuracy, optimize allocation, prevent costly downtime.
  - Model retraining with Gemini Enterprise Agent Platform Pipelines: retrain periodically or when performance degrades; keeps models accurate and efficient and prevents unnecessary resource consumption.
  - Automated testing and evaluation with Agent Platform evaluation: catch errors early, prevent costly production issues, reduce manual testing.
- Further reading named: "MLOps: Continuous delivery and automation pipelines in machine learning" (https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning).

## Options / Props

| Lever | Practice named in the source |
|-------|------------------------------|
| Cost attribution | Resource hierarchy (organizations, folders, projects), consistent labels, billing export to BigQuery, cost allocation |
| Cost visibility | Cloud Billing reports, anomaly detection dashboard, Monitoring dashboards, Looker / Data Studio |
| Training autoscaling | Agent Platform or GKE; scale on CPU utilization, memory usage, job queue length; custom scaling metrics |
| Inference autoscaling | Agent Platform Inference, GPUs on GKE, Cloud TPU on GKE; scale on request rate, latency, resource utilization; load balancing |
| Small-scale start | Sample data, notebooks on smaller instances, pre-trained models from Model Garden, BigQuery ML for structured data |
| Right-sizing | Baseline, quotas, systematic experiments, utilization / cost / performance tracking, diminishing-returns thresholds |

## Notes

- Source inconsistency: the source says to use managed services like Gemini Enterprise Agent Platform or GKE "which offer built-in autoscaling capabilities for training jobs" and to "Configure autoscaling policies to scale the number of training instances based on metrics like CPU utilization, memory usage, and job queue length"; the Agent Platform API (Discovery document aiplatform v1, google-api-python-client 2.202.0) defines the custom training worker pool field replicaCount as "The number of worker replicas to use for this worker pool", with no autoscaling setting for training jobs, while the Ray on Agent Platform documentation (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/open-source/ray, retrieved 2026-11-30) states that Ray cluster worker pools "support both autoscaling and manual scaling". A custom training job runs with the fixed number of replicas that you set per worker pool; for training that scales with demand, use a Ray cluster on Agent Platform with autoscaling worker pools, or GKE with the cluster autoscaler. The autoscaling metrics in the source (CPU utilization, memory usage, job queue length) are not settings of a custom training job. Custom training and Ray on Agent Platform are covered by gcp-agent-platform-ml, and GKE by gcp-gke.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/cost-optimization (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Split from one source page along its H2 sections; "Use MLOps to reduce inefficiencies" is an H3 under "Optimize resource allocation" in the source and is kept here.
- Prices are not copied; the source links the Google Cloud pricing calculator (https://cloud.google.com/products/calculator).
- Billing, quota, and labeling product details belong to `gcp-foundation`; BigQuery ML to `gcp-bigquery`; MLOps products to `gcp-agent-platform-ml`; Monitoring and Logging to `gcp-observability`.

## Related

- [cost-optimization-data-mlops-managed.md](./cost-optimization-data-mlops-managed.md)
- [operational-excellence.md](./operational-excellence.md)
- [ai-ml.md](./ai-ml.md)

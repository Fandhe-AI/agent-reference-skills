---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview
---

# Model Monitoring overview (v1 and v2)

Model Monitoring (Model Monitoring on Gemini Enterprise Agent Platform) runs monitoring jobs as needed or on a regular schedule to track the quality of tabular models, and informs you when metrics surpass a specified threshold (for example drift: deviations of production data from the data the model was trained on). "Model Monitoring v2 is in Preview and is the latest offering that associates all monitoring tasks with a model version. In contrast, Model Monitoring v1 is Generally Available and is configured on Gemini Enterprise Agent Platform endpoints."

## Signature / Usage

### Create a Model Monitoring v1 job (gcloud)

The source page has no code. Model Monitoring v1 jobs (model deployment monitoring jobs on an endpoint) are created with `gcloud ai model-monitoring-jobs create`; this help example creates a job with drift detection for all the deployed models under endpoint 123:

```bash
gcloud ai model-monitoring-jobs create --project=example \
    --region=us-central1 --display-name=my_monitoring_job \
    --emails=a@gmail.com,b@gmail.com --endpoint=123 \
    --prediction-sampling-rate=0.2 \
    --feature-thresholds=feat1=0.1,feat2=0.2,feat3=0.2,feat4=0.3
```

### How v2 is set up

1. Register your models in Model Registry. If you are serving models outside of Agent Platform, you don't need to upload the model artifact.
2. Create a model monitor associated with a model version and define the model schema (for some models, such as AutoML models, the schema is provided for you).
3. Optionally specify default configurations in the model monitor: monitoring objectives, a training dataset, a monitoring output location, and notification settings.
4. Run a monitoring job on demand or schedule regular jobs for continuous monitoring. A job uses the model monitor's defaults unless you provide a different monitoring configuration (for example different objectives or a different comparison dataset).

## Options / Props

### Model Monitoring v2 monitoring objectives

| Objective | Description | Feature data type | Supported metrics |
|---|---|---|---|
| Input feature data drift | Measures the distribution of input feature values compared to a baseline data distribution. | **Categorical**: boolean, string, categorical | L-Infinity; Jensen Shannon Divergence |
| Input feature data drift | Measures the distribution of input feature values compared to a baseline data distribution. | **Numerical**: float, integer | Jensen Shannon Divergence |
| Output inference data drift | Measures the model's inferences data distribution compared to a baseline data distribution. | **Categorical**: boolean, string, categorical | L-Infinity; Jensen Shannon Divergence |
| Output inference data drift | Measures the model's inferences data distribution compared to a baseline data distribution. | **Numerical**: float, integer | Jensen Shannon Divergence |
| Feature attribution | Measures the change in contribution of features to a model's inference compared to a baseline. For example, you can track if a highly important feature suddenly drops in importance. | All data types | SHAP value (SHapley Additive exPlanations) |

## Notes

- Versions: "If you need production-level support and want to monitor a model that's deployed on an Agent Platform endpoint, use Model Monitoring v1. For all other use cases, use Model Monitoring v2, which provides all the capabilities of Model Monitoring v1 and more." Model Monitoring v1 is maintained as is and existing v1 users aren't required to migrate; both versions can run concurrently during a migration to avoid monitoring gaps.
- Model Monitoring v2 is subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support.
- v2 feature attribution: attribution scores are proportional to the contribution of a feature to the inference, typically signed, and add up to the model's inference score; a change in a key feature's attribution score often signals a change that can impact accuracy.
- v2 pricing: you are not charged for Model Monitoring v2 during the Preview; you are still charged for other services such as Cloud Storage, BigQuery, Agent Platform batch inferences, Agent Platform Explainable AI and Cloud Logging.
- v1 monitors inference input data for feature skew (training-serving skew: the production feature distribution deviates from the training distribution; requires the original training data) and drift (inference drift: the production distribution changes significantly over time; for when the training data isn't available). Both can be enabled, for categorical and numerical features. When a feature exceeds the alerting threshold, Model Monitoring v1 sends an email alert.
- v1 drift calculation uses TensorFlow Data Validation (TFDV). The baseline is the training data distribution (skew) or a past production distribution (drift); it is calculated when you create the Model Monitoring job and only recalculated if you update the job's training dataset. Categorical features use the number or percentage of instances of each value; numerical features use equal intervals of the value range. The distance score is the L-infinity distance (categorical) or the Jensen-Shannon divergence (numerical); a score above your threshold is identified as skew or drift.
- v1 considerations: an inference request sampling rate monitors a subset of production inputs for cost efficiency; the monitoring frequency determines the monitoring window size of logged data analyzed in each run; alerting thresholds are set per feature, and "By default, every categorical and numerical feature is monitored, with threshold values of 0.3." On an endpoint that hosts multiple models, the type of detection, monitoring frequency and fraction of input requests monitored are shared across all models; other configuration parameters can differ per model.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/ai/model-monitoring-jobs/create (gcloud 593.0.0 help). The help's required flags are `--display-name`, `--emails`, `--endpoint` and `--prediction-sampling-rate`; `--monitoring-frequency` defaults to 24 (hours).
- Vertex Explainable AI (used for feature attributions) is deprecated: "Vertex Explainable AI is deprecated. Beginning on March 16, 2026, no new features will be added. On March 16, 2027, the capability will be fully sunset and APIs will no longer be available." (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28).
- The source also shows three v2 notebook tutorials (custom model batch inference, custom model online inference, models outside Agent Platform) and v1 distribution images; they are not reproduced. Cloud Logging is in `gcp-observability`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [set-up-model-monitoring.md](./set-up-model-monitoring.md)
- [set-up-model-monitoring-create.md](./set-up-model-monitoring-create.md)
- [manage-model-monitors.md](./manage-model-monitors.md)
- [explainable-ai-overview.md](./explainable-ai-overview.md)

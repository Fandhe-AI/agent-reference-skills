---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/set-up-model-monitoring
---

# Create a Model Monitoring v2 model monitor

A *model monitor* associates monitoring details with a model version registered in Model Registry (Model Monitoring v2, Preview). "You can create only one model monitor per model version." Specify the model name, its version and its schema (for some models, such as AutoML models, the schema is provided for you). Monitoring objectives, a training dataset, a monitoring output location and notification settings are optional; Model Monitoring v2 uses them as the defaults when you run a monitoring job.

## Signature / Usage

### Create a model monitor (Python SDK)

Adapted (not in the official docs): removed the `...` placeholder lines in `EXPLANATION_SPEC` (a `SyntaxError` in the source), and passed `EXPLANATION_SPEC` as `explanation_spec` instead of `DEFAULT_FEATURE_ATTRIBUTION_SPEC`: the `ModelMonitor` `explanationSpec` field is an `ExplanationSpec` in the `aiplatform.v1beta1` Discovery document, while `DEFAULT_FEATURE_ATTRIBUTION_SPEC` is a `FeatureAttributionSpec` already passed as `feature_attribution_spec`.

```python
from vertexai.resources.preview import ml_monitoring
from google.cloud.aiplatform_v1beta1.types import ExplanationSpec, ExplanationParameters, ExplanationMetadata

# Define Monitoring Schema. For AutoML models, this is optional if the schema information is available.
MONITORING_SCHEMA=ml_monitoring.spec.ModelMonitoringSchema(
  feature_fields=[
      ml_monitoring.spec.FieldSchema(
          name="sepal_length_cm",
          data_type="float"
      ),
      ml_monitoring.spec.FieldSchema(
          name="sepal_width_cm",
          data_type="float"
      ),
      ml_monitoring.spec.FieldSchema(
          name="petal_length_cm",
          data_type="float"
      ),
      ml_monitoring.spec.FieldSchema(
          name="petal_width_cm",
          data_type="float"
      )
  ],
  prediction_fields = [
      ml_monitoring.spec.FieldSchema(
          name="predicted_species",
          data_type="categorical"
      )
  ]
)

TRAINING_DATASET = ml_monitoring.spec.MonitoringInput(
  gcs_uri=GCS_INPUT_URI,
  data_format=DATA_FORMAT,
)

DEFAULT_FEATURE_DRIFT_SPEC=ml_monitoring.spec.DataDriftSpec(
  categorical_metric_type="l_infinity",
  numeric_metric_type="jensen_shannon_divergence",
  default_categorical_alert_threshold=0.1,
  default_numeric_alert_threshold=0.1,
)

DEFAULT_PREDICTION_OUTPUT_DRIFT_SPEC=ml_monitoring.spec.DataDriftSpec(
  categorical_metric_type="l_infinity",
  numeric_metric_type="jensen_shannon_divergence",
  default_categorical_alert_threshold=0.1,
  default_numeric_alert_threshold=0.1,
)

DEFAULT_FEATURE_ATTRIBUTION_SPEC=ml_monitoring.spec.FeatureAttributionSpec(
  default_alert_threshold=0.0003,
  feature_alert_thresholds={"sepal_length_cm":0.0001},
)

EXPLANATION_SPEC=ExplanationSpec(
  parameters=ExplanationParameters(
      {"sampled_shapley_attribution": {"path_count": 2}}
  ),
  metadata=ExplanationMetadata(
      inputs={
          "sepal_length_cm": ExplanationMetadata.InputMetadata({
              "input_tensor_name": "sepal_length_cm",
              "encoding": "IDENTITY",
              "modality": "numeric",
          }),
      },
  )
)

DEFAULT_OUTPUT_SPEC = ml_monitoring.spec.output.OutputSpec(
  gcs_base_dir=GCS_OUTPUT_BASE_DIR
)

DEFAULT_NOTIFICATION_SPEC = ml_monitoring.spec.NotificationSpec(
  user_emails=['email@example.com']
)

my_model_monitor = ml_monitoring.ModelMonitor.create(
  display_name=MONITORING_JOB_DISPLAY_NAME,
  model_name=MODEL_RESOURCE_NAME,
  model_version_id=MODEL_VERSION_ID,
  model_monitoring_schema=MONITORING_SCHEMA,
  # The following fields are optional for creating the model monitor.
  training_dataset=TRAINING_DATASET,
  tabular_objective_spec=ml_monitoring.spec.TabularObjective(
      feature_drift_spec=DEFAULT_FEATURE_DRIFT_SPEC,
      prediction_output_drift_spec=DEFAULT_PREDICTION_OUTPUT_DRIFT_SPEC,
      feature_attribution_spec=DEFAULT_FEATURE_ATTRIBUTION_SPEC,
  ),
  explanation_spec=EXPLANATION_SPEC,
  output_spec=DEFAULT_OUTPUT_SPEC,
  notification_spec=DEFAULT_NOTIFICATION_SPEC
)
```

## Notes

- Preview. Model Monitoring v2 is subject to the "Pre-GA Offerings Terms"; "Model Monitoring v2 supports tabular models only." Pre-GA features are available "as is" and might have limited support.
- Output location: if you specify one, the monitoring service agent (`service-PROJECT_NUMBER@gcp-sa-vertex-mm.iam.gserviceaccount.com`) must have write access to it. If you don't, Model Monitoring creates a default Cloud Storage bucket in your project to store monitoring results, and you don't need to modify service agent permissions.
- Optional settings: monitoring objectives (for each objective, the metric to monitor and a threshold for alerts), a training dataset (to monitor drift from the training data), a monitoring output location (a Cloud Storage bucket), and email addresses plus optional Cloud Monitoring notification channels.
- Corrected from the official docs: `EXPLANATION_SPEC` had `...` lines after the `"sepal_length_cm": ExplanationMetadata.InputMetadata({...}),` entry and after `inputs={...},`, and `ModelMonitor.create` was passed `explanation_spec=DEFAULT_FEATURE_ATTRIBUTION_SPEC`.
- `GCS_INPUT_URI`, `DATA_FORMAT`, `GCS_OUTPUT_BASE_DIR`, `MONITORING_JOB_DISPLAY_NAME`, `MODEL_RESOURCE_NAME` and `MODEL_VERSION_ID` are placeholders that the source does not define.
- Vertex Explainable AI (used here for feature attributions) is deprecated: "Vertex Explainable AI is deprecated. Beginning on March 16, 2026, no new features will be added. On March 16, 2027, the capability will be fully sunset and APIs will no longer be available." (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28).
- The source also shows Console steps (**Monitoring** > **Configure monitoring**), omitted here. Cloud Monitoring notification channels are in `gcp-observability`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/set-up-model-monitoring (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [set-up-model-monitoring.md](./set-up-model-monitoring.md)
- [model-monitoring-overview.md](./model-monitoring-overview.md)
- [manage-model-monitors.md](./manage-model-monitors.md)

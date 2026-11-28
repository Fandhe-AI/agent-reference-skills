---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/manage-model-monitors
---

# Update and delete Model Monitoring v2 model monitors

How to update a model monitor's default configuration for monitoring jobs and how to delete a model monitor. This page describes Model Monitoring v2, which is in Preview.

## Signature / Usage

### Update a model monitor (Python SDK)

The following example updates the model schema:

```python
monitor_2.update(model_monitoring_schema=MODEL_MONITORING_SCHEMA)
```

### Delete a model monitor (Python SDK)

Adapted (not in the official docs): joined the `from ...` and `import model_monitor` lines, which the source splits into two lines (a `SyntaxError`), and wrote `force=True` for the source's `force=true` (a `NameError` in Python).

```python
from google.cloud.aiplatform.private_preview.centralized_model_monitoring import model_monitor

my_model_monitor.delete(force=True)
```

## Notes

- Preview: the page describes Model Monitoring v2, which is subject to the "Pre-GA Offerings Terms" in the General Service Terms; Pre-GA features are available "as is" and might have limited support.
- Updatable specifications (Python SDK): display name, training dataset, model schema, default monitoring objectives, default monitoring output specification, default monitoring notification specification, and default explanation specification for feature attribution.
- You cannot change the model version a model monitor is associated with; create a new model monitor instead.
- The source deletes model monitors "to prevent authorized users from inadvertently running monitoring jobs on unused model monitors". Deleting a model monitor deletes any associated monitoring data except the metrics and statistics exported by Monitoring, which remain in Cloud Monitoring and in your Cloud Storage. Try the deletion (with `force=True` as in the source) in a disposable project first.
- Corrected from the official docs: the source wrote `from google.cloud.aiplatform.private_preview.centralized_model_monitoring` and `import model_monitor` on two lines, and `my_model_monitor.delete(force=true)`.
- The source's Console delete steps end with "Click **Edit configuration** to update the model monitor." and show no delete action, so the Console flow is not reproduced here.
- The module path `google.cloud.aiplatform.private_preview.centralized_model_monitoring` is kept as written in the source and is not confirmed in the official docs; the set-up page of the same source set imports `ml_monitoring` from `vertexai.resources.preview` instead. `my_model_monitor`, `monitor_2` and `MODEL_MONITORING_SCHEMA` are not defined in the source snippets.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/manage-model-monitors (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [set-up-model-monitoring.md](./set-up-model-monitoring.md)
- [set-up-model-monitoring-create.md](./set-up-model-monitoring-create.md)
- [model-monitoring-overview.md](./model-monitoring-overview.md)

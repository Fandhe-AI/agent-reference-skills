---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/model-registry-bqml
---

# BigQuery ML models in Model Registry

After you register BigQuery ML models in the Model Registry, you can manage them with your other ML models for versioning, evaluation and deployment, and deploy a registered BigQuery ML model to an endpoint for online inference. You choose which BigQuery ML models to register.

## Signature / Usage

Getting an online inference from a deployed registered model:

Adapted (not in the official docs): added `--project=PROJECT_ID` (Notes).

```bash
gcloud ai endpoints predict ENDPOINT_ID \
  --region=LOCATION_ID \
  --project=PROJECT_ID \
  --json-request=request.json
```

## Notes

- Limitations:
  - You can't register remote models.
  - Imported XGBoost models, `ARIMA_PLUS` models and `ARIMA_PLUS_XREG` models can be registered in Model Registry, but they can't be deployed in Agent Platform.
- BigQuery ML lets you create and execute ML models in BigQuery with standard SQL queries; the registration procedure is documented in "Manage BigQuery ML models in Gemini Enterprise Agent Platform" (https://docs.cloud.google.com/bigquery/docs/managing-models-vertex). BigQuery ML itself is covered by the `gcp-bigquery` skill.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions (same scope; this page has no code).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/model-registry-bqml (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the `get-online-predictions` page's `gcloud ai endpoints predict` has no `--project`, so it acts on the active gcloud configuration's project; the example names `--project=PROJECT_ID`.

## Related

- [model-registry-introduction.md](./model-registry-introduction.md)
- [get-online-predictions.md](./get-online-predictions.md)

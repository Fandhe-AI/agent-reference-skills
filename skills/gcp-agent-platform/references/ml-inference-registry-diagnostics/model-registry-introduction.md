---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction
---

# Model Registry introduction

Model Registry on Gemini Enterprise Agent Platform is a central repository for managing the lifecycle of ML models: organize, track and train new versions, and assign a model version to an endpoint directly from the registry or through aliases. It supports custom models, all AutoML data types (tabular and image) and BigQuery ML models.

## Signature / Usage

Typical workflow stages in Model Registry:

- Import models to Model Registry.
- Create new models, assign a model version the default alias, ready for production.
- Add other aliases or labels to help you manage and organize your models and model versions.
- Deploy your models to an endpoint for online inference.
- Run batch inference, and start your model evaluation pipeline.
- View your model details and performance metrics from the model details page.

Deploying a registered model to an endpoint. This example assumes a new, empty endpoint that only this flow deploys to, because `--traffic-split=0=100` sends all of the endpoint's traffic to the model being deployed. For an endpoint that is already serving a model, use the traffic-split example in `deploy-model-api.md` instead:

Adapted (not in the official docs): added `--project=PROJECT_ID`, and the display name is read from `deployed-model-name.txt` (save it there first) (Notes).

```bash
deployed_model_name=$(cat deployed-model-name.txt) && [ -n "$deployed_model_name" ] ||
{ echo "deployed-model-name.txt is missing or empty" >&2; false; } &&
gcloud ai endpoints deploy-model ENDPOINT_ID\
  --region=LOCATION_ID \
  --project=PROJECT_ID \
  --model=MODEL_ID \
  --display-name="$deployed_model_name" \
  --min-replica-count=MIN_REPLICA_COUNT \
  --max-replica-count=MAX_REPLICA_COUNT \
  --traffic-split=0=100
```

## Notes

- From the model version details page you can evaluate, deploy to an endpoint, set up batch inference, and view specific model details.
- BigQuery ML models trained in BigQuery ML can be registered without exporting them from BigQuery ML or importing them into Model Registry (see `model-registry-bqml.md`).
- Search and discover Agent Platform models across projects and regions with Knowledge Catalog (a platform for storing, managing and accessing metadata); see the Knowledge Catalog page "About data catalog management in Knowledge Catalog" (https://docs.cloud.google.com/dataplex/docs/catalog-overview).
- Model Registry was Vertex AI Model Registry before the rename to Gemini Enterprise Agent Platform.
- The source also shows a Colab / Colab Enterprise / Workbench notebook link (not copied) and links to the import, versioning, alias and copy-model pages (separate pages, not in this category).
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-api (same scope; the introduction page has no code).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/introduction (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the `deploy-model-api` page's `gcloud ai endpoints deploy-model` has no `--project`, so it acts on the active gcloud configuration's project; the example names `--project=PROJECT_ID`. Display names are free text, so `--display-name` comes from `deployed-model-name.txt` through a quoted variable, so spaces, apostrophes and `$(...)` in the name stay literal. Project, region, network and numeric IDs stay placeholders because their formats are restricted.

## Related

- [model-registry-bqml.md](./model-registry-bqml.md)
- [deploy-model-api.md](./deploy-model-api.md)
- [get-predictions.md](./get-predictions.md)

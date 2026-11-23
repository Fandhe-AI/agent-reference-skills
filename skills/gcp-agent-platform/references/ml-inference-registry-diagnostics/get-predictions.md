---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-predictions
---

# Get inferences overview

An inference is the output of a trained ML model. Agent Platform offers two methods: online inferences (synchronous, against a model deployed to an `Endpoint`) and batch inferences (asynchronous, sent directly to the `Model` resource, with no endpoint deployment needed).

## Signature / Usage

Online inference from a deployed model:

Adapted (not in the official docs): added `--project=PROJECT_ID` (Notes).

```bash
gcloud ai endpoints predict ENDPOINT_ID \
  --region=LOCATION_ID \
  --project=PROJECT_ID \
  --json-request=request.json
```

### Test your model locally

Deploy a `LocalModel` to a `LocalEndpoint` with the Agent Platform SDK for Python during development and testing. This iterates faster and avoids online endpoint deployment and inference costs. Local deployment is for local development and testing, not for production. Even if your client is not written in Python, you can use the Agent Platform SDK for Python to launch the container and server and test requests from your client.

### Get inferences from custom trained models

Import your model first; it becomes a `Model` resource visible in Model Registry. Then either get batch inferences, or deploy the model to an endpoint and get online inferences.

## Notes

- Method:
  - Online inference: Request target: Synchronous request to a model deployed to an `Endpoint`; Resource: `Endpoint`, `Model`; When to use: Requests in response to application input or timely inference; compute resources are associated with the model for low latency
  - Batch inference: Request target: Asynchronous request sent directly to the `Model` resource; Resource: `BatchPredictionJob`; When to use: No immediate response needed; process accumulated data with a single request
- Before sending an online request you must deploy the `Model` resource to an endpoint.
- The source says batch requests are "made to a model that isn't deployed to an endpoint" and go "directly to the `Model` resource", so batch needs no endpoint deployment. A `Model` that already has deployments is not excluded: the REST field `BatchPredictionJob.model` says "Starting this job has no impact on any existing deployments of the Model and their resources."
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions (same scope; this page has no code).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-predictions (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the `get-online-predictions` page's `gcloud ai endpoints predict` has no `--project`, so it acts on the active gcloud configuration's project; the example names `--project=PROJECT_ID`.

## Related

- [get-online-predictions.md](./get-online-predictions.md)
- [deploy-model-api.md](./deploy-model-api.md)
- [choose-endpoint-type.md](./choose-endpoint-type.md)
- [model-registry-introduction.md](./model-registry-introduction.md)

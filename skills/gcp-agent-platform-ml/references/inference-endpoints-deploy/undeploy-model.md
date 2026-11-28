---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/undeploy-model
---

# Undeploy a model and delete the endpoint

Undeploy a model from an endpoint, then optionally delete the endpoint. An endpoint can only be deleted after all models have been undeployed from it.

## Signature / Usage

### List endpoints

```bash
gcloud ai endpoints list \
    --project=PROJECT_ID \
    --region=LOCATION_ID
```

### List the models deployed to an endpoint

```bash
gcloud ai endpoints describe ENDPOINT_ID \
    --project=PROJECT_ID \
    --region=LOCATION_ID
```

### Undeploy a model from the endpoint

```bash
gcloud ai endpoints undeploy-model ENDPOINT_ID \
    --project=PROJECT_ID \
    --region=LOCATION_ID \
    --deployed-model-id=DEPLOYED_MODEL_ID
```

### Optional: delete the online inference endpoint

```bash
gcloud ai endpoints delete ENDPOINT_ID \
    --project=PROJECT_ID \
    --region=LOCATION_ID
```

## Notes

- Placeholders: `PROJECT_ID` is your project name, `LOCATION_ID` the region where you are using Gemini Enterprise Agent Platform, `ENDPOINT_ID` the endpoint ID (from `list`), and `DEPLOYED_MODEL_ID` the model ID (from `describe`).
- Best practice: when replacing a model after shifting traffic to a new model version (such as during automated CI/CD rollouts), wait at least 10--15 minutes after updating the traffic split to 100% before running `undeploy-model`, so in-flight requests complete and regional routing configuration synchronizes before previous model resources are deallocated.
- Undeploying a model and deleting an endpoint are destructive operations; try them in a disposable project first.
- The source also shows the Google Cloud console steps (Endpoints page, **Undeploy model from endpoint**, then **Delete endpoint** from the Online prediction page).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/undeploy-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [rolling-deployment.md](./rolling-deployment.md)
- [create-public-endpoint.md](./create-public-endpoint.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/ai/endpoints/undeploy-model

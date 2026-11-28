---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console
---

# Deploy a model to a public endpoint in the Google Cloud console

In the Google Cloud console you can create a public endpoint and deploy one or more models to it, either from the Online prediction page or from the Model Registry page (the Models page, **Deploy & Test** tab).

## Signature / Usage

### Deploy from the Online prediction page

Open **Online prediction** in the Agent Platform section, click **Create**, then fill the **New endpoint** pane (name, access type **Standard**, optional **Enable dedicated DNS**) and the **Model settings** pane (model, model version, **Traffic split**). Repeat the model settings for each additional model.

### Deploy from the Model Registry page

Open the model's details page, select the **Deploy & Test** tab, click **Deploy to endpoint**, choose **Create new endpoint** or **Add to existing endpoint**, set traffic split and compute settings, click **Done** and **Continue**, then **Deploy**.

### Equivalent endpoint creation with the gcloud CLI

```bash
gcloud ai endpoints create \
    --region=LOCATION_ID \
    --display-name=ENDPOINT_NAME
```

## Notes

- Dialog settings: **Endpoint name**; access type **Standard**; **Enable dedicated DNS** creates a dedicated (not shared) public endpoint. **Traffic split**: when deploying to an existing endpoint with models, update the percentages of the new and the already deployed models so that they add up to 100%; for a new endpoint, accept 100. **Minimum number of compute nodes**: the nodes that need to be available to the model at all times; the count can increase to handle traffic but never goes higher than the **Maximum number of compute nodes**, which you enter to use autoscaling. **Machine type**: larger machine resources increase inference performance and costs. **Accelerator type** and **Accelerator count** display if you enabled accelerator use when you imported or created the model; the count is per node, not the total in the deployment. **Service account**: optional custom service account for the deployment.
- You can deploy multiple models to one endpoint, or the same model to multiple endpoints.
- You are charged for the nodes used, whether to handle inference load or for standby (minimum) nodes, even without inference traffic.
- The region where the model deploys is shown before you click **Deploy**; it must be the region where you created your model.
- Name mapping: Vertex AI Online Inference is Gemini Enterprise Agent Platform Online Inference.
- Choosing an endpoint type, deploying through the API and getting online predictions are covered by `gcp-agent-platform` (generative-AI side); this skill covers ML-model endpoint creation, compute and autoscaling.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/create-public-endpoint
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/deploy-model-console (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-public-endpoint.md](./create-public-endpoint.md)
- [configure-compute.md](./configure-compute.md)
- [autoscaling.md](./autoscaling.md)
- [undeploy-model.md](./undeploy-model.md)

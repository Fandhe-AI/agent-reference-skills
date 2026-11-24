---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hugging-face-models
---

# Use Hugging Face Models

Model Garden can serve Hugging Face text embeddings, text-to-image, text generation, and image-text-to-text models. You can deploy supported models to Agent Platform or to Google Kubernetes Engine (GKE).

## Signature / Usage

### Deploy in Agent Platform (console)

1. In Model Garden, go to **Open models on Hugging Face** and click **Show more**.
2. Select a model.
3. Optional: set **Deployment environment** to Agent Platform and specify deployment details.
4. Click **Deploy**.

For GKE, select **GKE** as the **Deployment environment** and follow the deployment instructions.

### Deploy a Hugging Face model (REST)

To tune a deployment beyond the one-click defaults, use the Colab notebooks (vLLM, TGI, TEI, HF PyTorch inference).

Replace `LOCATION`, `PROJECT_ID`, `MODEL_ID` (`PUBLISHER_NAME/MODEL_NAME`) and `ACCESS_TOKEN` (gated models only; otherwise delete that line), save the body as `request.json`, send it, then delete the file:

Adapted (not in the official docs): the token is moved into `model_config` and `accept_eula` is a boolean (Notes).

```bash
cat > request.json << 'EOF'
{
  "hugging_face_model_id": "MODEL_ID",
  "model_config": {
    "hugging_face_access_token": "ACCESS_TOKEN",
    "accept_eula": true
  }
}
EOF
```

Adapted (not in the official docs): the token is kept out of curl's arguments (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION:deploy" )
```

When done, undeploy the model, then delete the endpoint (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/undeploy-model).

## Options / Props

### Supported Hugging Face tasks

| Task |
|---|
| `text-generation` |
| `text2text-generation` |
| `text-to-image` |
| `feature-extraction` |
| `sentence-similarity` |
| `image-text-to-text` |

### Deployment settings tiers

| Tier | Examples |
|---|---|
| Detailed model card, verified settings | google/gemma-3-27b-it, meta-llama/Llama-4-Scout-17B-16E-Instruct, Qwen/QwQ-32B, BAAI/bge-m3, intfloat/multilingual-e5-large-instruct, black-forest-labs/FLUX.1-dev, HuggingFaceFW/fineweb-edu-classifier |
| Verified settings, no detailed card | NousResearch/Genstruct-7B |
| Settings generated automatically from model metadata | Some latest trending models in text generation, text embeddings, text to image, image text to text |

## Notes

- Choose Agent Platform for end-to-end MLOps, value-added ML features, and a serverless experience (source wording; these steps still deploy the model to an endpoint, and "Self-deployed models aren't serverless" per deploy-model-garden.md); choose GKE if you have Kubernetes investments, in-house MLOps expertise, or need granular control over complex workloads.
- Supported by Agent Platform means the model is tested and deployable, not that it is free of vulnerabilities or malicious code. Google runs the Hugging Face Malware Scanner daily on each repository and removes flagged models from the gallery. "We recommend that you conduct your own security verifications before deploying any model in your production environment."
- A model may be missing because it isn't a top trending model, isn't compatible with a supported serving container (for example the vLLM container for `text-generation` and `image-text-to-text`), or has an unsupported pipeline task. Options: deploy it yourself with the Colab notebooks, submit a feature request through your support engineer, or check back later.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/use-models
- Corrected from the official docs: the token moves from curl's arguments to a header file (call-open-model-apis.md Notes).
- Corrected from the official docs: the source body has `hugging_face_access_token` at the top level and `"accept_eula": "true"`; in Discovery (`aiplatform.v1`) the token is `DeployRequestModelConfig.huggingFaceAccessToken` and `acceptEula` a boolean, as google-cloud-aiplatform 2.10.0 sets them (`_model_garden.py` 632-636).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/open-models/use-hugging-face-models (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-model-garden.md](./deploy-model-garden.md)
- [deploy-custom-vllm.md](./deploy-custom-vllm.md)
- [self-deployed-models.md](./self-deployed-models.md)

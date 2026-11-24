---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models
---

# Model Garden Overview

Model Garden is an AI/ML model library that helps you discover, test, customize, and deploy models and assets from Google and Google partners. It groups all available models in one place, gives a consistent deployment pattern across model types, and integrates with model tuning, evaluation, and serving in Gemini Enterprise Agent Platform.

## Signature / Usage

### Explore models

Open the Model Garden page in the Google Cloud console (https://console.cloud.google.com/agent-platform/model-garden) to view the available Agent Platform and open source foundation, tunable, and task-specific models. Click a model card to learn more about a model.

### Restrict which models users can access (borrowed snippet)

The YAML below replaces the whole policy when applied, so first read the current one with `gcloud org-policies describe vertexai.allowedModels --organization=ORGANIZATION_ID` and keep its existing rules (add to an existing unconditional `values` rule, not a second one; review the access change before replacing `allowAll` / `denyAll`), any `condition` on them, and `inheritFromParent`, plus any `dryRunSpec` and the `spec.etag` (and any top-level `etag`) you read, in the file you apply (start from the fetched policy); if the update fails with `ABORTED`, re-read the policy and merge your change.

A Model Garden organization policy can allow or deny specific models and actions at the organization, folder, or project level:

Adapted (not in the official docs): `rules` is a list (`- values:`), as in the Organization Policy v2 schema (Notes).

```yaml
name: organizations/ORGANIZATION_ID/policies/vertexai.allowedModels
spec:
  rules:
  - values:
      deniedValues:
      - publishers/meta/models/llama3:deploy
      - publishers/google/models/gemini-3.5-flash:tune
      - publishers/hf-google/models/gemma-2b:deploy
```

## Options / Props

### Model categories

| Category | Description |
|---|---|
| Foundation models | Pretrained multitask large models that can be tuned or customized for specific tasks using Agent Studio, Agent Platform API, and the Agent Platform SDK. |
| Fine-tunable models | Models that you can fine-tune using a custom notebook or pipeline. |
| Task-specific solutions | Most of these prebuilt models are ready to use. Many can be customized using your own data. |

### Filters in the filter pane

| Filter | Description |
|---|---|
| Tasks | The task that you want the model to perform. |
| Model collections | Models that are managed by Google, partners, or you. |
| Providers | The provider of the model. |
| Features | The features that you want in the model. |

### Charges for open source models in Model Garden

| Item | Charged as |
|---|---|
| Model tuning | Compute resources used, at the same rate as custom training. |
| Model deployment | Compute resources used to deploy the model to an endpoint (predictions pricing). |
| Colab Enterprise | See the Colab Enterprise pricing page. |

## Notes

- Model security scanning: Google tests and benchmarks the serving and tuning containers it provides, and applies active vulnerability scanning to container artifacts. Third-party models from featured partners undergo model checkpoint scans to ensure authenticity. Third-party models from HuggingFace Hub are scanned by HuggingFace and its third-party scanner for malware, pickle files, Keras Lambda layers, and secrets; models deemed unsafe are flagged and blocked from deployment in Model Garden. Models deemed suspicious or able to potentially execute remote code are indicated in Model Garden but can still be deployed; "We recommend you perform a thorough review of any suspicious model before deploying it within Model Garden."
- The source also lists deployment and serving options (Python SDK, CLI, REST API, console, Hex-LLM on Cloud TPUs, vLLM, xDiT, HuggingFace serving, Spot VMs / reservations), tuning notebooks, and evaluation videos as links only.
- Gemini Enterprise Agent Platform was formerly named Vertex AI.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/control-model-access
- Corrected from the official docs: that page writes `values:` directly under `rules:`. The Organization Policy v2 Discovery document (revision 20261119, https://orgpolicy.googleapis.com/$discovery/rest?version=v2) types `spec.rules` as an array, and the official constraints guide writes `rules:` followed by `- values:` (https://docs.cloud.google.com/resource-manager/docs/organization-policy/using-constraints, retrieved 2026-11-24).
- Applying a policy is a full overwrite: for `policies.patch`, the Organization Policy v2 Discovery document (revision 20261119) says "the supplied policy will perform a full overwrite of all fields", and returns `google.rpc.Code.ABORTED` "if the ETag supplied in the request doesn't match the persisted ETag of the policy". `describe` is from gcloud 593.0.0 help.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [control-model-access.md](./control-model-access.md)
- [self-deployed-models.md](./self-deployed-models.md)
- [use-partner-models.md](./use-partner-models.md)
- [use-open-models.md](./use-open-models.md)
- [use-hugging-face-models.md](./use-hugging-face-models.md)

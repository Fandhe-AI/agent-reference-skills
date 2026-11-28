---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/use-terraform-vertex-ai
---

# Terraform support for Gemini Enterprise Agent Platform

Terraform is a declarative infrastructure-as-code tool for provisioning resources and permissions for Google Cloud services, including Agent Platform. You describe the infrastructure in configuration files, Terraform generates an execution plan, and applies it by calling the Agent Platform API: it creates missing resources, updates resources whose configuration differs and leaves matching ones unchanged.

## Signature / Usage

### Example: a Vertex AI TensorBoard instance

The `google_vertex_ai_tensorboard` resource creates a non-encrypted Vertex AI TensorBoard instance. To apply or remove a Terraform configuration, see Basic Terraform commands (https://docs.cloud.google.com/docs/terraform/basic-commands).

```hcl
resource "google_vertex_ai_tensorboard" "default" {
  display_name = "vertex-ai-tensorboard-sample-name"
  region       = "us-central1"
}
```

## Options / Props

### Terraform resources for Agent Platform

| Product or service | Terraform resource |
|--------------------|--------------------|
| Agent Runtime on Gemini Enterprise Agent Platform | `google_vertex_ai_reasoning_engine` |
| Agent Platform Workbench | `google_workbench_instance` |
| Agent Platform managed datasets | `google_vertex_ai_dataset` |
| Online inferences (AutoML and custom training) | `google_vertex_ai_endpoint` |
| Model Garden | `google_vertex_ai_endpoint_with_model_garden_deployment` |
| Agent Platform Feature Store | `google_vertex_ai_feature_group` |
| Agent Platform Feature Store | `google_vertex_ai_feature_group_feature` |
| Agent Platform Feature Store | `google_vertex_ai_feature_online_store` |
| Agent Platform Feature Store | `google_vertex_ai_feature_online_store_featureview` |
| Vertex ML Metadata | `google_vertex_ai_metadata_store` |
| Vector Search | `google_vertex_ai_index` |
| Vector Search | `google_vertex_ai_index_endpoint` |
| Vector Search | `google_vertex_ai_index_endpoint_deployed_index` |
| Vertex AI TensorBoard | `google_vertex_ai_tensorboard` |

## Notes

- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/tensorboard-setup. The source page itself has no code; it links Terraform configuration samples on GitHub (`terraform-google-modules/terraform-docs-samples`, `vertex_ai/...`) for Workbench, datasets, endpoints, ML metadata store, indexes and TensorBoard, and registry pages for each resource.
- Deprecated: the Feature Store rows link to the Feature Store overview (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview) and do not say whether an online store uses Bigtable online serving or Optimized online serving. The deprecations page states "Vertex AI Feature Store Optimized online serving is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the capability will be fully sunset and APIs will no longer be available." (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28). Bigtable online serving is not deprecated.
- Terraform itself, the `google` provider and HCL are documented by HashiCorp; Terraform on Google Cloud is covered by the `gcp-iac` skill. The generative-AI side (Agent Runtime, including provisioning agents with Terraform, Model Garden and Vector Search) is covered by `gcp-agent-platform`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/use-terraform-vertex-ai (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [introduction-interfaces.md](./introduction-interfaces.md)
- Terraform registry: https://registry.terraform.io/providers/hashicorp/google/latest/docs/

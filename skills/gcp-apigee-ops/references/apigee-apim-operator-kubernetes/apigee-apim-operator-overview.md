---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-overview
---

# Apigee Operator for Kubernetes overview

The Apigee Operator for Kubernetes (APIM Operator) lets you perform API management tasks, such as defining API products and operations, with Kubernetes tools such as `kubectl`. It uses APIM custom resources to keep your Google Kubernetes Engine (GKE) cluster synchronized with the Apigee runtime. The source's page banner says it applies to Apigee and Apigee hybrid (Apigee Edge is documented separately); see the Requirements table and Notes for the hybrid restriction. It is designed to be used with the Apigee runtime and is not a standalone product.

## Signature / Usage

### How it works

The operator uses the GKE gateway of an Application Load Balancer, together with a traffic extension, as the policy enforcement point (PEP). The traffic extension calls out to Apigee through the Apigee Extension Processor, and Apigee acts as the policy decision point (PDP). You describe the traffic extension in one of two ways:

- Create an `APIMExtensionPolicy`: the operator creates the required traffic extension on the GKE gateway with the appropriate configuration. Recommended if you have no other traffic extensions or do not want to create one yourself. Do not use it if other traffic extensions on the GKE gateway must work with the Apigee traffic extension.
- Use an `ApigeeBackendService`: recommended if you create and manage Cloud Load Balancing traffic extensions and want to add Apigee as an extension in your traffic extension resource. Required if the Apigee traffic extension has to work together with other traffic extensions. Requires GKE version 1.34.x or later.

### Example: install the CRDs chart

The overview page has no code of its own. Install of the operator CRDs (from the install page):

```bash
helm install apigee-apim-crds -n apim \
  oci://us-docker.pkg.dev/apigee-release/apigee-k8s-tooling-helm-charts/apigee-apim-operator-crds \
  --version 1.1.2 \
  --atomic
```

## Options / Props

### Requirements

| Item | Requirement |
|------|-------------|
| GKE | Cluster with GKE version 1.27 or later |
| Apigee | Apigee version `1-15-0-apigee-4` or later; "It can't be used with Apigee hybrid at this time." |
| Helm | Helm version 3.13.3 or later |
| `ApigeeBackendService` | GKE version 1.34.x or later |

### Known limitations

| Limitation | Detail |
|------------|--------|
| API types | Only REST APIs are supported. gRPC and GraphQL are not supported. |
| Gateways | A maximum of 25 regional or global GKE Gateway resources with API management policies attached. |
| APIM extension policies | A maximum of 50 per environment; to add more, create a new environment. |
| Attachment | API management policies attach only to Gateway resources, not HTTPRoutes. Alternative: apply policies conditionally on a route (basepath or header) with the conditional policy feature of the `ApimTemplate` resource. |
| Regions | Region expansion is not supported; once configured, the operator can't be expanded to additional regions. |
| `ApigeeBackendService` | Requires GKE 1.34.x or later, and all gateway resources must be deployed in the `default` namespace. |
| API version | The API version changed from the public preview (now `apim.googleapis.com/v1`). The GA version is not compatible with or upgradeable from the public preview version. |

## Notes

- Benefits listed by the source: simplified API management with Kubernetes resource definitions, policy enforcement at the load balancer level, Kubernetes RBAC on Apigee custom resource definitions, integration with CRDs and Helm charts, and less context switching.
- Source inconsistency: the page banner says "applies to Apigee and Apigee hybrid", while the Requirements say the operator "can't be used with Apigee hybrid at this time"; the install page banner says it applies to Apigee "but not to Apigee hybrid".
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-install
- Distance: GKE Gateway, GKE clusters and Workload Identity are owned by `gcp-gke`; Service Extensions traffic extensions by `gcp-load-balancing`; the Apigee runtime policies by `gcp-apigee`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [apigee-apim-operator-before-you-begin.md](./apigee-apim-operator-before-you-begin.md)
- [apigee-apim-operator-install.md](./apigee-apim-operator-install.md)

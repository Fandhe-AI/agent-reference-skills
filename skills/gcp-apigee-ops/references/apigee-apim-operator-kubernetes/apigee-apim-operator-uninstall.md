---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-uninstall
---

# Uninstall the Apigee Operator for Kubernetes

Remove the API management policies, then uninstall the operator Helm chart, then the CRDs chart. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Remove the API management policies

Delete every `yaml` Kubernetes resource applied to the cluster, in reverse order. If you followed the `APIMExtensionPolicy` and add-policies guides, delete the resources for these files in this order: `apigee-gateway-policy-withSA.yaml`, `new-admin-template.yaml`, `template-rule.yaml`, `apigee-policies.yaml`, `apim-policies.yaml`, `api-product.yaml`, `global-ext-lb1-apim-policy.yaml`. The last file comes from the official [Create an APIMExtensionPolicy](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-apimextension) page, which is not included in this skill. If you followed the routing step on [apigee-apim-operator-add-policies-template.md](./apigee-apim-operator-add-policies-template.md), `httproute.yaml` now points at your own backend.

```bash
kubectl delete -f FILENAME
```

### Uninstall the operator

```bash
helm uninstall apigee-apim-operator -n apim
```

### Uninstall the CRDs

```bash
helm uninstall apigee-apim-crds -n apim
```

## Options / Props

| Step | Command target |
|------|----------------|
| Policies | `kubectl delete -f FILENAME`, per file, in reverse order of creation |
| Operator chart | `apigee-apim-operator` in namespace `apim` |
| CRDs chart | `apigee-apim-crds` in namespace `apim` |

## Notes

- Destructive: these commands delete Kubernetes resources and Helm releases. Try the sequence in a disposable project first. The source adds no `--force` or `--quiet`.
- The order matters: custom resources first, then the operator, then the CRDs.
- No additional IAM roles are needed if the install page's roles were granted; Kubernetes RBAC can also authorize cluster actions.
- Source inconsistency: this page's banner says it applies to Apigee and Apigee hybrid, while the overview page's Requirements say the operator "can't be used with Apigee hybrid at this time" and the install page's banner says it applies to Apigee "but not to Apigee hybrid" (see [apigee-apim-operator-overview.md](./apigee-apim-operator-overview.md)).
- The source does not describe deleting the Apigee environment or the Google service account created during installation.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-uninstall (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [apigee-apim-operator-install.md](./apigee-apim-operator-install.md)
- [apigee-apim-operator-troubleshoot.md](./apigee-apim-operator-troubleshoot.md)

---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-add-policies
---

# Template rule, template and Apigee Gateway policy

Second part of the add-policies page (applies to Apigee and Apigee hybrid; Apigee Edge is documented separately): an `ApimTemplateRule` states which policies are allowed, required or denied, an `ApimTemplate` arranges the policies into flows, and an `ApigeeGatewayPolicy` deploys the template to the Gateway through an `APIMExtensionPolicy`.

## Signature / Usage

### Create a template rule

A template rule is a rule for SharedFlows created by organization administrators so that service developers apply only approved policies to Gateway traffic.

```yaml
# template-rule.yaml
apiVersion: apim.googleapis.com/v1
kind: ApimTemplateRule
metadata:
  name: template-rule
  namespace: apim
spec:
  allowList: [SpikeArrest, Javascript, GenerateJWT, KVM, OASValidation, OAuthv2, ServiceCallout]
  requiredList: [AssignMessage]
  denyList: []
```

```bash
kubectl apply -f template-rule.yaml
```

### Create an Apigee template

```yaml
# new-admin-template.yaml
apiVersion: apim.googleapis.com/v1
kind: ApimTemplate
metadata:
  name: new-admin-template
  namespace: apim
spec:
  apimTemplateRule:
    group: apim.googleapis.com
    kind: ApimTemplateRule
    name: template-rule
    namespace: apim
  templates:
  - mode: REQUEST
    flows:
    - name: preflow
      policies:
      - group: apim.googleapis.com
        kind: OASValidation
        name: oas-validation-1
        namespace: apim
      - group: apim.googleapis.com
        kind: SpikeArrest
        name: spike-arrest
        namespace: apim
    - name: ConditionalGetFlow
      policies:
      - group: apim.googleapis.com
        kind: Javascript
        name: js-add-headers
        namespace: apim
      condition: request.verb="GET"
    - name: postflow
      policies:
      - group: apim.googleapis.com
        kind: AssignMessage
        name: google-token-policy
        namespace: apim
      - group: apim.googleapis.com
        kind: ServiceCallout
        name: service-callout-1
        namespace: apim
  - mode: RESPONSE
    flows:
    - name: postflow
      policies:
      - group: apim.googleapis.com
        kind: KVM
        name: kvm-1
        namespace: apim
```

```bash
kubectl apply -f new-admin-template.yaml
```

### Deploy the Apigee Gateway policy

Replace `PROJECT_ID` with your project ID and `APIMEXTENSION_POLICY_NAME` with the name of the `APIMExtensionPolicy` that enforces the policy. If you used an `ApigeeBackendService`, use its name: the operator creates an `APIMExtensionPolicy` with the same name and namespace as the BackendService.

```yaml
# apigee-gateway-policy-withSA.yaml
apiVersion: apim.googleapis.com/v1
kind: ApigeeGatewayPolicy
metadata:
  name: apim-template-injection
  namespace: apim
spec:
  serviceAccount: apigee-apim-gsa@PROJECT_ID.iam.gserviceaccount.com
  ref:
    group: apim.googleapis.com
    kind: ApimTemplate
    name: new-admin-template
    namespace: apim
  targetRef:
    group: apim.googleapis.com
    kind: APIMExtensionPolicy
    name: APIMEXTENSION_POLICY_NAME
    namespace: apim
```

```bash
kubectl apply -f apigee-gateway-policy-withSA.yaml
```

```bash
kubectl -n apim get ApigeeGatewayPolicy
```

## Options / Props

| Resource | Field | Meaning |
|----------|-------|---------|
| `ApimTemplateRule` | `allowList` | Policies developers can use |
| `ApimTemplateRule` | `requiredList` | Policies that must be used (here `AssignMessage`) |
| `ApimTemplateRule` | `denyList` | Policies that can't be used (empty in the example) |
| `ApimTemplate` | `templates[].mode` | `REQUEST` or `RESPONSE` |
| `ApimTemplate` | `templates[].flows[]` | Flows by `name` (`preflow`, `postflow`, `ConditionalGetFlow`), each with `policies` and an optional `condition` |
| `ApigeeGatewayPolicy` | `serviceAccount` | Google service account used by the policy |
| `ApigeeGatewayPolicy` | `ref` | The `ApimTemplate` to deploy |
| `ApigeeGatewayPolicy` | `targetRef` | The `APIMExtensionPolicy` that enforces it |

## Notes

- After deployment the policy `STATUS` should display `CREATED`. Wait two minutes before sending a request so the policy can propagate to the cluster.
- The file `apigee-gateway-policy-withSA.yaml` is created "in the `apim` namespace" per the source.
- Source inconsistency: the add-policies page's banner says it applies to Apigee and Apigee hybrid, while the overview page's Requirements say the operator "can't be used with Apigee hybrid at this time" and the install page's banner says it applies to Apigee "but not to Apigee hybrid" (see [apigee-apim-operator-overview.md](./apigee-apim-operator-overview.md)).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-add-policies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [apigee-apim-operator-add-policies.md](./apigee-apim-operator-add-policies.md)
- [apigee-apim-operator-add-policies-validate.md](./apigee-apim-operator-add-policies-validate.md)

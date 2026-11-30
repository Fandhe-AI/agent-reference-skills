---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-security-quota
---

# Enable default security and quota enforcement

How to enable the default API key and Quota enforcement of the Apigee Operator for Kubernetes by defining an `APIProduct` and an `APIOperationSet`. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). It is required whether the traffic extension was created with an `APIMExtensionPolicy` or an `ApigeeBackendService`. The steps differ slightly between the two.

Prerequisite: the source requires a traffic service extension for the Gateway before these steps. Create it with the official [Create an APIMExtensionPolicy](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-apimextension) page (it defines the `global-ext-lb1-apim-policy` resource referenced below, in `global-ext-lb1-apim-policy.yaml`) or [Create an ApigeeBackendService](https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-apigeebackendservice) page; neither page is included in this skill.

## Signature / Usage

### Define the API product (with `APIMExtensionPolicy`)

```yaml
# api-product.yaml
apiVersion: apim.googleapis.com/v1
kind: APIProduct
metadata:
  name: api-product
  namespace: apim
spec:
  approvalType: auto
  description: Http bin GET calls
  displayName: api-product
  enforcementRefs:
    - name: global-ext-lb1-apim-policy
      kind: APIMExtensionPolicy
      group: apim.googleapis.com
      namespace: apim
  attributes:
    - name: access
      value: private
```

```bash
kubectl -n apim apply -f api-product.yaml
```

### Define the API product (with `ApigeeBackendService`)

Adapted (not in the official docs): `metadata.namespace` is `default` instead of `apim`, to match `kubectl -n default apply`, the `enforcementRefs` namespace and the `APIOperationSet` below, which references the `APIProduct` in `default`.

```yaml
# api-product.yaml
apiVersion: apim.googleapis.com/v1
kind: APIProduct
metadata:
  name: api-product
  namespace: default
spec:
  approvalType: auto
  description: Http bin GET calls
  displayName: api-product
  enforcementRefs:
    - name: global-ext-lb1-apim-policy
      kind: ApigeeBackendService
      group: apim.googleapis.com
      namespace: default
  attributes:
    - name: access
      value: private
```

```bash
kubectl -n default apply -f api-product.yaml
```

### Define the API operation set (with `APIMExtensionPolicy`)

```yaml
# apim-policies.yaml
apiVersion: apim.googleapis.com/v1
kind: APIOperationSet
metadata:
  name: item-set
  namespace: apim
spec:
  apiProductRefs:
    - name: api-product
      kind: APIProduct
      group: apim.googleapis.com
      namespace: apim
  quota:
    limit: 10
    interval: 1
    timeUnit: minute
  restOperations:
    - name: GetItems
      path: /get
      methods:
        - GET
```

```bash
kubectl -n apim apply -f apim-policies.yaml
```

### Define the API operation set (with `ApigeeBackendService`)

The file goes in the `default` namespace.

```yaml
# apim-policies.yaml
apiVersion: apim.googleapis.com/v1
kind: APIOperationSet
metadata:
  name: item-set
  namespace: default
spec:
  apiProductRefs:
    - name: api-product
      kind: APIProduct
      group: apim.googleapis.com
      namespace: default
  quota:
    limit: 10
    interval: 1
    timeUnit: minute
  restOperations:
    - name: GetItems
      path: /get
      methods:
        - GET
```

```bash
kubectl -n default apply -f apim-policies.yaml
```

### Test

Create a developer and an app (`demo-app`, credential `demo-credential`, type API Key) in the Apigee console, add the API product, and copy the key. Then (only the status code is printed, because a response body that echoes the request headers, as httpbin's `/get` does in the source, contains the API key):

Adapted (not in the official docs): adds `-s -o /dev/null -w '%{http_code}\n'`, so a response body that echoes the request headers (as httpbin's `/get` does in the source) is not printed.

```bash
curl -s -o /dev/null -w '%{http_code}\n' http://GATEWAY_IP_ADDRESS/get -H "Host: HOST_NAME" -H "x-api-key: API_KEY"
```

```bash
kubectl get gateways.gateway.networking.k8s.io GATEWAY_NAME -o=jsonpath="{.status.addresses[0].value}"
```

Quota test (send the request ten times within a minute; the script sends 11):

Adapted (not in the official docs): each response is passed through `jq -c '{fault}'`, which prints only the `fault` object (`null` for a request that passes), so request headers echoed by the backend, including the API key, are not printed.

```bash
#!/bin/sh
for i in $(seq 1 11); do
    curl -s http://GATEWAY_IP_ADDRESS/get -H "Host: HOST_NAME" -H "x-api-key: API_KEY" | jq -c '{fault}'
    sleep 1
done
```

```text
{"fault":{"faultstring":"Rate limit quota violation. Quota limit  exceeded. Identifier : _default","detail":{"errorcode":"policies.ratelimit.QuotaViolation"}}}
```

REST operations test (a path not in the operation set):

```bash
curl http://GATEWAY_IP_ADDRESS/post -H "Host: HOST_NAME" -H "x-api-key: API_KEY"
```

```text
{"fault":{"faultstring":"Invalid ApiKey for given resource","detail":{"errorcode":"oauth.v2.InvalidApiKeyForGivenResource"}}}
```

## Options / Props

| Resource | Field | Value in the example |
|----------|-------|----------------------|
| `APIProduct` | `approvalType` | `auto` |
| `APIProduct` | `enforcementRefs` | the `APIMExtensionPolicy` or `ApigeeBackendService` named `global-ext-lb1-apim-policy` |
| `APIProduct` | `attributes` | `access` = `private` |
| `APIOperationSet` | `apiProductRefs` | `api-product` |
| `APIOperationSet` | `quota` | `limit: 10`, `interval: 1`, `timeUnit: minute` |
| `APIOperationSet` | `restOperations` | `GetItems`, path `/get`, method `GET` |

| Error code | Meaning |
|------------|---------|
| `policies.ratelimit.QuotaViolation` | Quota limit exceeded |
| `oauth.v2.InvalidApiKeyForGivenResource` | Path not in the API operation set |

## Notes

- Adapted from the official docs: in the source the backend is httpbin, whose `/get` echoes the request headers, including `x-api-key`, in its response body. The test requests print only the status code, or only the `fault` object with `jq`, instead of the whole response.
- No additional IAM roles are needed if the install page's roles were granted; you can also use Kubernetes RBAC to authorize actions on cluster resources.
- API Analytics: in the Console, Analytics > API metrics, API Proxy Performance tab, choose the environment created for the operator.
- Source inconsistency: this page's banner says it applies to Apigee and Apigee hybrid, while the overview page's Requirements say the operator "can't be used with Apigee hybrid at this time" and the install page's banner says it applies to Apigee "but not to Apigee hybrid" (see [apigee-apim-operator-overview.md](./apigee-apim-operator-overview.md)).
- Source inconsistency: the testing setup says to add `api-product-1`, while the product defined above is `api-product`. The analytics step says the environment name begins with `apigee-ext-proc-enabled-env`, while the install page says `apim-enabled-dep-env`.
- Corrected from the official docs: the `ApigeeBackendService` variant of `api-product.yaml` had `metadata.namespace: apim` while it is applied with `kubectl -n default apply -f api-product.yaml`, its `enforcementRefs` entry uses `namespace: default`, and the `APIOperationSet` for `ApigeeBackendService` references `api-product` in `namespace: default`. The overview page also says that with the `ApigeeBackendService` you must "deploy all gateway resources in the `default` namespace".
- The `APIProduct` has `access: private`; the quota in the example is 10 per minute. The source also shows the Console steps for creating the developer, app and credential, and an example 200 response.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-security-quota (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: API products, developer apps and Analytics concepts belong to `gcp-apigee`.

## Related

- [apigee-apim-operator-install.md](./apigee-apim-operator-install.md)
- [apigee-apim-operator-add-policies.md](./apigee-apim-operator-add-policies.md)
- [apigee-apim-operator-troubleshoot.md](./apigee-apim-operator-troubleshoot.md)

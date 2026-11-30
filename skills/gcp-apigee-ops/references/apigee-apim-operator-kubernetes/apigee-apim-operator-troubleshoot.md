---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-troubleshoot
---

# Troubleshoot the Apigee Operator for Kubernetes

How to check custom resource status, read GKE Gateway `ext-proc` and APIM Operator logs, resolve 403 errors, and debug valid requests that fail or invalid requests that succeed. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

`PROJECT_ID` is exported in apigee-apim-operator-install.md.

### Check custom resource status

Every custom resource has a status object with `STATE` (values include `running` and `created`) and `ERRORMESSAGE`.

```bash
kubectl -n NAMESPACE get CUSTOM_RESOURCE_KIND CUSTOM_RESOURCE_NAME
```

```bash
kubectl -n apim get APIMExtensionPolicy apim-extension-policy-1
```

```text
NAME                      STATE                  ERRORMESSAGE
apim-extension-policy     Create_Update_Failed   Permission denied
```

### GKE Gateway `ext-proc` callout logs

Get the ID of the backend service created for the Apigee runtime (the ID contains `apigee-service-extension-backend-service`), then enable logging on that backend service and view it in Logs Explorer.

Adapted (not in the official docs): a trailing `\` is added after `GATEWAY_NAME` so the `-o=jsonpath` argument is part of the same command.

```bash
kubectl get gateways.gateway.networking.k8s.io GATEWAY_NAME \
  -o=jsonpath="{.metadata.annotations.networking\.gke\.io/backend-services}"
```

A failed callout log entry shows `"grpcStatus": "ABORTED"` in `serviceExtensionInfo`.

### APIM Operator logs

Query in Logs Explorer:

```text
resource.type="k8s_container"
resource.labels.namespace_name="apim"
labels.k8s-pod/app="apigee-apim-operator" severity>=DEFAULT
```

An example error from the operator:

```text
ApimExtensionPolicy creation status400
response body:{
  "error": {
    "code": 400,
    "message": "The request was invalid: backend service https://www.googleapis.com/compute/v1/projects/... must use HTTP/2 as the protocol",
    "status": "INVALID_ARGUMENT",
    "details": [
      {
        "@type": "type.googleapis.com/google.rpc.BadRequest",
        "fieldViolations": [
          {
            "field": "lb_traffic_extension.extension_chains[0].extensions[0].service"
          }
        ]
      },
      {
        "@type": "type.googleapis.com/google.rpc.RequestInfo",
        "requestId": "d4e6f00ab5d367ec"
      }
    ]
  }
}
```

### 403 access errors

Check the KSA annotation and the service account policy:

```bash
kubectl describe serviceaccount apim-ksa -n NAMESPACE
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam service-accounts get-iam-policy \
"apigee-apim-gsa@${PROJECT_ID}.iam.gserviceaccount.com"
```

```text
bindings:
- members:
  - serviceAccount:$PROJECT_ID.svc.id.goog[/apim-ksa]
  role: roles/iam.workloadIdentityUser
etag: BwYUpeaM7XQ=
version: 1
```

### Invalid requests succeed: inspect the traffic extension

```bash
gcloud beta service-extensions lb-traffic-extensions describe NAME_OF_APIM_EXTENSION_POLICY --location=LOCATION  --project=PROJECT
```

```text
...
extensionChains:
- extensions:
  - authority: ext11.com
    failOpen: false  # make sure this is false
    name: ext11
    service: https://www.googleapis.com/compute/v1/projects/my-project/regions/us-west1/backendServices/gkegw1-2y13-apigee-service-extension-backend-service-443-yhsnrauznpwh # Confirm this is correct
    supportedEvents:
    - REQUEST_HEADERS
    - RESPONSE_HEADERS
    - REQUEST_BODY
    - RESPONSE_BODY
    - REQUEST_TRAILERS
    - RESPONSE_TRAILERS
    timeout: 0.100s
  matchCondition:
    celExpression: 'true' # Confirm this is set
  name: chain1
forwardingRules:
- https://www.googleapis.com/compute/v1/projects/my-project/regions/us-west1/forwardingRules/gkegw1-2y13-default-internal-http-h6c1hhp1ce6q # Confirm this is the correct forwarding rule for your application load balancer
loadBalancingScheme: INTERNAL_MANAGED
name: projects/my-project/locations/us-west1/lbTrafficExtensions/apim-extension-policy-1
```

## Options / Props

| Symptom | Possible causes / checks |
|---------|--------------------------|
| Valid requests fail | Gateway cannot reach the Apigee runtime; invalid API key or JWT credentials; API product not configured for the correct target and environment; runtime not aware of the API product |
| Invalid requests succeed | `FailOpen` is `true` in the `APIMExtensionPolicy`; no traffic extension set for the Gateway's load balancer |
| 403 | Workload Identity Federation not enabled (default only in Autopilot); `apim-ksa` not annotated by the Helm install; `apigee-apim-gsa` lacks `roles/iam.workloadIdentityUser`; IAM conditions on the required roles |
| Missing analytics | Apigee intake can be delayed by a few minutes |

### Checks for valid requests that fail

| Check | Detail |
|-------|--------|
| Load balancer logs | Enable them for the GKE Gateway and review the extension callout failures |
| Backend service | The one referenced from the ext-proc service must be healthy |
| API product | Enabled for the correct environment (`test`, `prod`); resource path matches (`/` or `/**` matches any path; `*` / `**` wildcards) |
| Developer app | The API product must be bound to a Developer App to validate its API keys |
| Request | Consumer Key passed in the `x-api-key` header and approved for the API product |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- `FailOpen: true` makes requests succeed when the extension callout fails, which lets unchecked traffic through; keep `failOpen: false`.
- Source inconsistency: this page's banner says it applies to Apigee and Apigee hybrid, while the overview page's Requirements say the operator "can't be used with Apigee hybrid at this time" and the install page's banner says it applies to Apigee "but not to Apigee hybrid" (see [apigee-apim-operator-overview.md](./apigee-apim-operator-overview.md)).
- In the source, the ServiceAccount describe output (name `apim-ksa`, namespace `apim`, annotation `iam.gke.io/gcp-service-account: apigee-apim-gsa@apigee-product-demo.iam.gserviceaccount.com`) is not in a code block; it is described, not fenced, here.
- Source inconsistency: the example command checks `apim-extension-policy-1` while the example output shows `apim-extension-policy`.
- Corrected from the official docs: the backend-service lookup was `kubectl get gateways.gateway.networking.k8s.io GATEWAY_NAME` followed by `-o=jsonpath=...` on the next line without a `\` continuation.
- Additional resources named by the source: Apigee API Monitoring, API Analytics, distributed tracing, Apigee debug.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-troubleshoot (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: the `gcloud beta service-extensions` group and Cloud Load Balancing logging belong to `gcp-load-balancing`; Logs Explorer to `gcp-observability`; Apigee debug / trace pages in `gcp-apigee-ops`.

## Related

- [apigee-apim-operator-install.md](./apigee-apim-operator-install.md)
- [apigee-apim-operator-security-quota.md](./apigee-apim-operator-security-quota.md)
- [apigee-apim-operator-uninstall.md](./apigee-apim-operator-uninstall.md)

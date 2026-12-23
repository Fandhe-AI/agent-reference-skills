---
source: https://docs.cloud.google.com/load-balancing/docs/auth-policy/auth-policy-overview
---

# Authorization policies (Application Load Balancers)

An authorization policy (`AuthzPolicy` resource) attached to a load balancer's forwarding rule permits, restricts or delegates authorization of requests. Rejected requests get an unauthorized response. For Agent Gateway and Secure Web Proxy the policy is attached to the gateway resource instead.

## Signature / Usage

Regional deny-by-default policy. Snippet taken from https://docs.cloud.google.com/load-balancing/docs/auth-policy/set-up-auth-policy-app-lb:

```bash
cat >authz-policy-deny-by-default.yaml <<EOF
name: my-authz-policy-deny-by-default
target:
  loadBalancingScheme: LB_SCHEME
  resources:
  - "https://www.googleapis.com/compute/v1/projects/PROJECT_ID/regions/LOCATION/forwardingRules/LB_FORWARDING_RULE"
action: DENY_BY_DEFAULT
EOF
```

Snippet taken from https://docs.cloud.google.com/load-balancing/docs/auth-policy/set-up-auth-policy-app-lb:

```bash
gcloud network-security authz-policies import my-authz-policy-deny-by-default \
    --source=authz-policy-deny-by-default.yaml \
    --location=LOCATION
```

`LB_SCHEME` is `EXTERNAL_MANAGED` for regional external and `INTERNAL_MANAGED` for regional internal Application Load Balancers.

## Options / Props

### Supported load balancers

| Application Load Balancer | `DENY_BY_DEFAULT` |
|---|---|
| Global external | Not supported |
| Regional external | Supported |
| Regional internal | Supported |
| Cross-region internal | Supported |

### Actions

| Action | Behavior | Cloud Logging value |
|---|---|---|
| `ALLOW` | Allows matching requests; if `ALLOW` policies exist and none match, the request is denied. At least one HTTP rule is required | `denied_as_no_allow_policies_matched_request` (no match) |
| `DENY` | Denies matching requests; if none match, the request is allowed. At least one HTTP rule is required | `allowed_as_no_deny_policies_matched_request` (no match) |
| `CUSTOM` | Delegates the decision to a custom provider (IAP or Service Extensions). A provider is required; HTTP rules are optional, and with none every request is delegated | — |
| `DENY_BY_DEFAULT` | Blocks all requests not explicitly permitted by an `ALLOW` or `CUSTOM` policy. One per forwarding rule or gateway; `httpRules` can't be configured | `denied_by_default` |

### HTTP rule fields

| Field | Description |
|---|---|
| `from` | Client identity: mTLS client certificate or ambient identity (service account, secure tag). Conditions apply (see Notes) |
| `to` | Allowed operations, such as URL paths or HTTP methods |
| `when` | Additional constraints as CEL expressions |

### Evaluation order

| Policy profiles | Order |
|---|---|
| Not used | `CUSTOM` → `DENY` → `ALLOW` → `DENY_BY_DEFAULT` |
| Used | `CUSTOM` (`REQUEST_AUTHZ`) → `DENY` → `ALLOW` → `CUSTOM` (`CONTENT_AUTHZ`) → `DENY_BY_DEFAULT` |

### Policy profiles (Preview)

| Profile | Basis | Actions |
|---|---|---|
| `REQUEST_AUTHZ` | Request headers | `ALLOW`, `DENY`, `CUSTOM`, `DENY_BY_DEFAULT` |
| `CONTENT_AUTHZ` | Full request and response content (`ext_proc`, `FULL_DUPLEX_STREAMED`) | `CUSTOM` only |

### Delegation targets (authorization extensions)

| Profile | Evaluated directly | Model Armor | IAP | Google Cloud backend service | FQDN-based service |
|---|---|---|---|---|---|
| `REQUEST_AUTHZ` | Yes | No | Yes | Yes | Yes |
| `CONTENT_AUTHZ` | No | Yes | No | Yes | Yes |

### Delegating to IAP

| Load balancer | Method |
|---|---|
| Regional external, regional internal | `customProvider.authzExtension`, referencing an authorization extension that points to IAP (`service: iap.googleapis.com`) |
| Global external, cross-region internal | `customProvider.cloudIap: {}` in the authorization policy (authorization extension not possible) |

## Notes

- Attaching a `DENY_BY_DEFAULT` policy without any permitting `ALLOW` or `CUSTOM` policy blocks every request on that forwarding rule. Create the permitting policies first and try it on a disposable resource.
- `DENY_BY_DEFAULT` is generally available for regional external, regional internal and cross-region internal Application Load Balancers (release note 2026-11-19); it is also supported on Secure Web Proxy. It isn't supported on global external Application Load Balancers. Among services that support policy profiles it is supported on regional external and regional internal Application Load Balancers and Secure Web Proxy, not Agent Gateway.
- Quotas: up to 5 authorization policies per forwarding rule, of which `DENY_BY_DEFAULT` can be 1 (see [quotas.md](../lb-overview/quotas.md)).
- With only `DENY_BY_DEFAULT` attached, denials log `details: "denied_by_default"`; when `ALLOW` policies also exist, unmatched requests log `denied_as_no_allow_policies_matched_request`. Alerts should cover both.
- `gcloud network-security authz-policies` flags are in the `gcp-networking` skill.
- Authorization policies apply to Application Load Balancers with load balancing scheme `EXTERNAL_MANAGED` or `INTERNAL_MANAGED`.
- Rules based on service accounts or secure tags are supported only for regional internal and cross-region internal Application Load Balancers, not for external Application Load Balancers.
- Principal-based rules require frontend mTLS and a valid client certificate. Without frontend mTLS, or when the certificate is missing or invalid (including in the permissive `ALLOW_INVALID_OR_MISSING_CLIENT_CERT` mode), the rules find no certificate information and the attribute is empty, so don't rely on a principal-based `DENY` to block such clients.
- A policy matches when at least one HTTP rule matches or when the policy has no HTTP rules. With no authorization policy, requests are allowed by default.
- A custom provider denial or a `DENY` match rejects immediately. If `ALLOW` policies exist and none match, the request is denied.
- Policy profiles are supported for regional external and regional internal Application Load Balancers, Agent Gateway and Secure Web Proxy. A policy has one profile; the default is `REQUEST_AUTHZ`.
- User-managed services used as delegation targets must support Envoy's `ext_proc` or `ext_authz` protocol.
- Source: https://docs.cloud.google.com/load-balancing/docs/auth-policy/auth-policy-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/load-balancing/docs/auth-policy/set-up-auth-policy-app-lb (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/load-balancing/docs/release-notes (2026-11-19, retrieved 2026-12-24)

## Related

- [url-map-concepts.md](./url-map-concepts.md)
- [quotas.md](../lb-overview/quotas.md)
- [lb-extensions-overview.md](../service-extensions/lb-extensions-overview.md)

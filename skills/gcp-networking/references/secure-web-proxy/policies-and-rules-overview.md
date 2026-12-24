---
source: https://docs.cloud.google.com/secure-web-proxy/docs/policies-and-rules-overview
---

# Policies and rules

Secure Web Proxy controls outbound agentic and non-agentic web traffic with three mechanisms: authorization policies, gateway security policies and rules, and service rate limiting policies. Authorization and gateway security policies are mutually exclusive on a single gateway.

## Signature / Usage

### Gateway security rule (YAML)

Snippet taken from https://docs.cloud.google.com/secure-web-proxy/docs/configure-rules (the page has no code block).

```yaml
name: projects/PROJECT_ID/locations/REGION/gatewaySecurityPolicies/policy1/rules/RULE_NAME
description: Allow wikipedia.org
enabled: true
priority: 1
basicProfile: ALLOW
sessionMatcher: host() == 'www.wikipedia.org'
```

### Deny-by-default authorization policy (YAML)

```yaml
name: swp-deny-by-default
target:
  resources:
  - "projects/PROJECT_ID/locations/LOCATION/gateways/swp1"
policyProfile: REQUEST_AUTHZ
action: DENY_BY_DEFAULT
```

```bash
gcloud network-security authz-policies import swp-deny-by-default \
    --source=swp-deny-by-default.yaml \
    --location=LOCATION
```

## Options / Props

### Choosing the policy type

| Traffic | Policy to use |
|---------|---------------|
| Agentic AI traffic (Secure Web Proxy deployed as an Agent Gateway) | Authorization policies with extension bindings, configured on the `agentGateway` resource. Traffic policies attached directly to the underlying `Gateway` resource are ignored |
| Standard web traffic, granular frontend mTLS, identity checks or custom authorization extensions | Authorization policy on the `Gateway` resource (recommended) |
| Standard web traffic filtered by service accounts, secure tags or URL lists | Gateway security policy on the `Gateway` resource |
| Throttling / cost control | Service rate limiting policy (optional, on top of either primary policy) |

### Authorization policies (`AuthzPolicy`)

| Authorization policies (`AuthzPolicy`) |
|---|
| Allow, deny or delegate request authorization based on source, destination and other request attributes. Failed requests are rejected with `403 Forbidden`. |
| Use the unified `AuthzPolicy` API shared with Application Load Balancer and Cloud Service Mesh; Service Extensions authorization extensions can delegate decisions (for example to IAP). |
| Actions: `ALLOW`, `DENY`, `CUSTOM` and `DENY_BY_DEFAULT` (Preview). |
| If no authorization policy is attached to a gateway, the source says all outbound requests are allowed by default (a gateway security policy, in contrast, is `deny-all` by default; see below). Attach a `DENY_BY_DEFAULT` policy to deny any traffic that no `ALLOW` or `CUSTOM` policy explicitly allows. |
| `DENY_BY_DEFAULT`: only one per gateway, and it can't contain `httpRules` or `networkRules`; combine it with separate `ALLOW`, `DENY` or `CUSTOM` policies. |
| Identity-centric: service accounts, tags or frontend mutual TLS, while still supporting IP-based rules. |
| If a gateway security policy with rules exists, it need not be removed; Secure Web Proxy ignores those rules once an authorization policy is applied. |

### Agent Gateway two-tier governance

| Tier | Role |
|------|------|
| Extension bindings (primary) | Attach IAP with IAM Unified Access Policies (caller identity, and which MCP methods and tools an agent can call), Model Armor (payload inspection for sensitive data, jailbreaks, prompt injection), custom internal services and third-party extensions to the `agentGateway` resource |
| Authorization policies | L4 rules (`networkRules`) to bypass TLS interception for trusted endpoints; L7 rules (`httpRules`) for MCP methods, tool names or HTTP attributes, without inspecting request bodies |

Transport and infrastructure policies (`ServerTlsPolicy`, and `TlsInspectionPolicy` in `GatewaySecurityPolicy`) remain on the `Gateway` resource.

### Gateway security policies and rules

| Item | Behavior |
|------|----------|
| Default | `deny-all`: every HTTP and HTTPS request is blocked until a rule permits it |
| Reuse | One policy can be reused across multiple Secure Web Proxy instances |
| Evaluation | By priority, lowest number first; the first matching rule decides |
| Session Matcher | Source identity (service account or secure tag), destination hostname, destination port |
| Application Matcher | Full URL path, request method (for example block `DELETE`), HTTP headers; typically requires TLS inspection for encrypted traffic |

### Service rate limiting policies (Preview)

| Service rate limiting policies (Preview) |
|---|
| Preview: subject to the "Pre-GA Offerings Terms"; available "as is" with possibly limited support. |
| Enforced at the end of the request path, after gateway security rules, authorization checks and service extensions succeed. |
| Applies only to Layer 7 traffic that matches a rule with an application attribute (`ApplicationMatcher`); traffic matching only a session attribute (`SessionMatcher`) isn't rate limited. |

### Limitations

| Policy | Limitation |
|--------|------------|
| Gateway security policies | Don't support authorization extensions; custom logic or delegation to external services is available only through authorization policies |
| Authorization policies | Don't support URL lists or regular expression matching for URL strings; require TLS inspection to be enabled |
| Service rate limiting | Applies only to Layer 7 traffic matching an `ApplicationMatcher` rule |

## Notes

- A dedicated Secure Web Proxy gateway connected to an Agent Gateway is recommended for AI agent traffic, rather than reusing a proxy configured for non-agentic workloads.
- Multiple authorization policies on one gateway are evaluated in this order: `CUSTOM`, `DENY`, `ALLOW`, then `DENY_BY_DEFAULT` (https://docs.cloud.google.com/load-balancing/docs/auth-policy/auth-policy-overview, retrieved 2026-12-24; policy profiles add a `CONTENT_AUTHZ` stage). If `ALLOW` policies exist and none matches, the request is already denied.
- Token management policies (Preview) set token budgets for outbound LLM traffic on Agent Gateway; service rate limiting counts requests, not tokens.
- The setup page for authorization policies directly on a Secure Web Proxy `Gateway` (setup-authz-policies) is marked Preview as a whole.
- The authorization policy overview says `DENY_BY_DEFAULT` is supported for Secure Web Proxy but "isn't supported for Agent Gateway" (https://docs.cloud.google.com/load-balancing/docs/auth-policy/auth-policy-overview, retrieved 2026-12-24).
- `DENY_BY_DEFAULT` is in Preview (Secure Web Proxy release notes, 2026-11-25, https://docs.cloud.google.com/secure-web-proxy/docs/release-notes, retrieved 2026-12-24).
- To analyze request attributes such as HTTP methods or headers, enable TLS inspection; when active, authorization policies give finer control than standard gateway rules for decrypted traffic.
- Quotas and system limits for policies are in [quotas.md](./quotas.md).
- Snippet taken from https://docs.cloud.google.com/secure-web-proxy/docs/configure-rules.
- Source: https://docs.cloud.google.com/secure-web-proxy/docs/setup-authz-policies (deny-by-default example and limits; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/secure-web-proxy/docs/policies-and-rules-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/secure-web-proxy/docs/configure-rules (retrieved 2026-11-17; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [configure-rules.md](./configure-rules.md)
- [cel-matcher-language-reference.md](./cel-matcher-language-reference.md)
- [tls-inspection-overview.md](./tls-inspection-overview.md)
- [quotas.md](./quotas.md)

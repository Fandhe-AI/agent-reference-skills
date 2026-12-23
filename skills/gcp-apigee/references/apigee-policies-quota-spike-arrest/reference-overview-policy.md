---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/reference-overview-policy
---

# Apigee policy reference overview

Apigee policies control traffic, enhance performance, enforce security, and increase the utility of APIs without writing code or modifying backend services; extension policies add custom logic in JavaScript, Python, Java, and XSLT stylesheets. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

A policy is a configuration element attached to a flow; for example, a Quota policy (Traffic management, extensible):

```xml
<Quota name="MyQuota">
  <Interval>1</Interval>
  <TimeUnit>hour</TimeUnit>
  <Allow count="10000"/>
</Quota>
```

## Options / Props

### Policy types

| Type | Description |
|---|---|
| Standard policies | Suitable for internal development and lightweight API solutions; usable with any environment type. |
| Extensible policies | More functionality (traffic management, mediation, security, custom logic in JavaScript, Python, Java, XSLT). Usable with intermediate and comprehensive environment types only; using one automatically converts the proxy to an Extensible proxy, which could have cost and other implications. |

### Standard policies by category

| Category | Policies | Description |
|---|---|---|
| Extension | AssertCondition, ExternalCallout | Custom policy functionality, such as service callout and message data collection. |
| Mediation | CORS, GraphQL, HTTPModifier, JSONtoXML, OASValidation, PublishMessage, RaiseFault, ReadPropertySet, SOAPMessageValidation, XMLtoJSON | Message transformation, parsing, validation, raising faults and alerts. |
| Security | AccessControl, HMAC, DecodeJWT, VerifyJWT, VerifyIAM | Security-related policies. |
| Traffic management | SpikeArrest | Control quotas and mitigate the effects of API traffic spikes. |

### Extensible policies by category

| Category | Policies | Description |
|---|---|---|
| AI | DecisionCallout, LLMTokenQuota, PromptTokenLimit, SemanticCacheLookup, SemanticCachePopulate, SanitizeUserPrompt, SanitizeModelResponse | Optimize and secure AI workloads and models. |
| Extension | DataCapture, FlowCallout, IntegrationCallout, JavaCallout, JavaScript, MessageLogging, PythonScript, ServiceCallout, SetIntegrationRequest, TraceCapture | Custom functionality: service callout, message data collection, Java / JavaScript / Python scripts. |
| Mediation | AccessEntity, AssignMessage, ExtractVariables, KeyValueMapOperations, MonetizationLimitsCheck, ParseDialogflowRequest, ParsePayload, SetDialogflowResponse, XSLTransform | Message transformation, parsing, validation. |
| Security | BasicAuthentication, JSONThreatProtection, DecodeJWS, GenerateJWS, VerifyJWS, GenerateJWT, DeleteOAuthv2Info, GetOAuthv2Info, OAuthv2, RevokeOAuthv2, SetOAuthv2Info, RegularExpressionProtection, SAMLAssertion, VerifyAPIKey, XMLThreatProtection | OAuth, API key validation, and other threat protection. |
| Traffic management | InvalidateCache, LookupCache, PopulateCache, ResponseCache, Quota, ResetQuota | Caching, quotas, spike mitigation, and other API traffic functions. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/reference-overview-policy (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy
- If a standard and an extensible policy would both perform the function you need, use the standard policy.
- For Pay-as-you-go users, the policy types you can use in a proxy depend on the environment types you deploy that proxy to; see the Pay-as-you-go entitlements and Subscription 2024 entitlement pages linked from the source.
- Policy names above are the names shown in the source's category tables; the per-policy pages are linked from https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/reference-overview-policy.
- Distance: only the Quota, ResetQuota and SpikeArrest pages are in this category; other policies are in other categories of `gcp-apigee`.
- The official Security policies list also names AuthMediation; Auth Manager is documented as coming soon and not available in Apigee organizations yet, so it is not covered.

## Related

- [quota-policy.md](./quota-policy.md)
- [reset-quota-policy.md](./reset-quota-policy.md)
- [spike-arrest-policy.md](./spike-arrest-policy.md)
- [comparing-quota-and-spike-arrest-policies.md](./comparing-quota-and-spike-arrest-policies.md)

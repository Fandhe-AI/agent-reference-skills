---
source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/policy-attachment-and-enforcement
---

# What's a Policy?

Policies are modules that implement a specific management function (security, rate limiting, transformation, mediation) without code. A policy is an XML configuration file whose structure is defined by an XML schema. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Verify Quota enforcement

Set a quota (for example one request per minute), then send more requests than the limit to a URL such as the following (the base path configured in the ProxyEndpoint is `/weather`; `ENV_GROUP_HOSTNAME` is a hostname of the environment group that contains the environment where the proxy is deployed):

Adapted (not in the official docs): `http://ORG_NAME-test.apigee.net` replaced with `https://ENV_GROUP_HOSTNAME`.

```text
https://ENV_GROUP_HOSTNAME/weather/forecastrss?w=12797282
```

After more than one request within a minute, the response indicates the Quota policy is enforced:

```json
{
   "fault":{
      "faultstring":"policies.ratelimit.QuotaViolation",
      "detail":{
         "errorcode":"policies.ratelimit.QuotaViolation"
      }
   }
}
```

## Options / Props

### Policy categories

| Category | Purpose |
|---|---|
| AI | Optimize and secure the performance of AI workloads and models |
| Extension | Implement custom behavior in the programming language of your choice |
| Mediation | Transform message formats (XML to JSON and back, XML to XML), parse and generate messages, change values on outbound messages, retrieve data about apps, developers, security tokens and API products at runtime |
| Security | Authentication, authorization and content-based security |
| Traffic management | Control the flow of request and response messages: quotas, throughput, per-app control, mitigating denial of service attacks |

### Common policy sets

| Set | ProxyEndpoint request flow | Response flow |
|---|---|---|
| Basic API key validation | `SpikeArrest`; `XMLThreatProtection` or `JSONThreatProtection`; API key validation; `Quota`; `ResponseCache` | `ResponseCache` |
| Basic transformation: JSON to XML | `SpikeArrest`; `JSONThreatProtection`; API key validation; `Quota`; JSONToXML | `XMLToJSON`; `ResponseCache` |

## Notes

- You are not limited to Apigee policy types: custom scripts and code (such as JavaScript applications) can extend proxy functionality.
- For a policy to apply it must be attached to a flow; for changes to take effect, deploy the API proxy revision to an environment.
- The fault carries a `faultstring` and an `errorcode`; implement fault handling (see Handling faults) to customize the message for an app that exceeded its `Quota`.
- Policy schemas are available in the API Platform samples on GitHub.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/develop/policy-attachment-and-enforcement (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source's URL is `http://ORG_NAME-test.apigee.net/weather/forecastrss?w=12797282`, an Apigee Edge style host over plain HTTP. In Apigee and Apigee hybrid, requests reach a proxy through the hostnames of an environment group (https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/environmentgroups-working-with, retrieved 2026-11-30), so the URL uses `https://ENV_GROUP_HOSTNAME`.

## Related

- [attaching-policy-proxyendpoint-or-targetendpoint-flow.md](./attaching-policy-proxyendpoint-or-targetendpoint-flow.md)
- [resource-files.md](./resource-files.md)

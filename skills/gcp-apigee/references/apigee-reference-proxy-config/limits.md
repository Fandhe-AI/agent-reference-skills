---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/limits
---

# Apigee limits

Technical configuration limits for Apigee and Apigee hybrid, with whether each limit is currently enforced. Some limits differ between Apigee and Apigee hybrid and by subscription type. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

The request and response payload limits above the 10 MB default are raised with properties on the endpoints (10M minimum, 30M maximum):

```xml
<Properties>
  <Property name="request.payload.parse.limit">30M</Property>
</Properties>
```

## Options / Props

Columns "Apigee" and "Hybrid" show "Currently enforced?" for Apigee and Apigee hybrid.

| Area | Limit | Value | Apigee | Hybrid |
| --- | --- | --- | --- | --- |
| Apigee APIs | User, service account, or Apigee UI initiated | 6,000 per minute | Yes | Yes |
| Apigee APIs | Invoked by synchronizer | 1,000 per minute | N/A | Yes |
| Apigee APIs | Invoked by UDCA | 6,000 per minute | N/A | Yes |
| Message logging | Message logging payload (the Cloud Logging limit is 256 KB) | 11 MB | Planned | Planned |
| API proxies | API proxy or shared flow zip file bundle size | 15 MB | Yes | Yes |
| API proxies | API proxy revisions retained in history | 250 | Yes | Yes |
| API proxies | API proxy shared flow revisions retained in history | 250 | Yes | Yes |
| API proxies | API proxy resource files size (XSL, JavaScript, Python, JAR) | 15 MB (YAML OpenAPI 3.1 specifications: 3 MiB / 3,145,728 code points) | Yes | Yes |
| API proxies | Deployed API proxies and shared flows per organization | Apigee: 6000; Apigee hybrid: 4,250 (Subscription 2021), 6,000 (Subscription 2024); Pay-as-you-go: varies | Yes | Yes |
| API proxies | Deployed proxies per environment | Apigee: 6,000; Apigee hybrid: 50 (Subscription 2021), 6,000 (Subscription 2024); Pay-as-you-go: varies | Yes | Yes |
| API proxies | Deployed shared flows per environment | Apigee: 150; Apigee hybrid: 10 (Subscription 2021), 150 (Subscription 2024); Pay-as-you-go: varies | Yes | Yes |
| API proxies | Deployments per instance | 6,000 | Yes | Yes |
| API proxies | API proxy endpoints per API proxy (best practice: 1:1 ratio of proxy endpoints to proxy configuration) | 10 | Yes | Yes |
| API proxies | Environment-scoped resource files per environment | 100 | Yes | Yes |
| API proxies | Maximum number of flows per API proxy (the proxy editor does not display the graph above this) | 200 | Yes | Yes |
| Quota | Distributed quota synchronization interval | >= 10 seconds | Yes | Planned |
| Quota | Max Quota Interval | 1 year | Planned | Planned |
| Quota | Min Quota Interval | 1 minute | Planned | Planned |
| SpikeArrest | `Rate` | Per second maximum: 4,000; per minute maximum: 240,000 | Planned | Planned |
| Persistence | Caches at the environment scope | 100 | Planned | Planned |
| Persistence | Cache key size | 2 KB | Yes | Planned |
| Persistence | Cache value size | 256 KB | Yes | Planned |
| Persistence | Cache expiration | >=1 second, <= 30 days | Yes | Yes |
| Persistence | Cache resource deletion rate | 1 per minute | Yes | Planned |
| Persistence | Items in cache | 10 million in each cache | Planned | Planned |
| Persistence | Items in KVMs across all KVMs in the organization | 5 million | Planned | Planned |
| Persistence | Key Value Maps (KVMs) at the organization scope | 100 | Planned | Yes |
| Persistence | Key Value Maps (KVMs) at the environment scope | 900 | Planned | Planned |
| Persistence | Key Value Maps (KVMs) at the proxy scope | 4,250 or 6,000 (the maximum number of API proxies that can be deployed in an organization) | Planned | Planned |
| Persistence | Key Value Map (KVM) key size | 2 KB | Planned | Planned |
| Persistence | Key Value Map (KVM) value size | 10 KB | Planned | Planned |
| Persistence | Environment-scoped property sets per environment | 10 | Planned | Planned |
| Persistence | Proxy-scoped property sets per environment | 50 | Planned | Planned |
| Persistence | Size of property set file | 110 KB | Planned | Planned |
| Keys, developers, apps | Consumer key (API key) size | 2 KB | Yes | Planned |
| Keys, developers, apps | Consumer secret size | 2 KB | Yes | Planned |
| Keys, developers, apps | Custom attributes on developers, developer apps, API products, OAuth access tokens and other entities (within an API product: 3 attributes each for proxies, proxy operation groups, gRPC operation groups and GraphQL operation groups) | 18 | Yes | Yes |
| Keys, developers, apps | Custom attribute name size | 1 KB | Yes | Planned |
| Keys, developers, apps | Custom attribute value size | 2 KB | Yes | Planned |
| Keys, developers, apps | Developers per organization | 1 million | Planned | Yes |
| Keys, developers, apps | API Keys per app | 10 | Planned | Planned |
| Keys, developers, apps | Apps per developer | 100 | Planned | Planned |
| Keys, developers, apps | Apps per organization | 1 million | Planned | Yes |
| Keys, developers, apps | Apps per AppGroup | 30,000 | Planned | Planned |
| Keys, developers, apps | AppGroups per organization | 1 million | Planned | Planned |
| Keys, developers, apps | API products per API Key | 50 | Planned | Planned |
| Keys, developers, apps | API products per app | 100 | Planned | Planned |
| Keys, developers, apps | API products per organization | 5,000 | Planned | Yes |
| API products | API Resources > Proxies | 100 | Planned | Planned |
| API products | API Resources > Paths | 25 | Planned | Planned |
| API products | REST and GraphQL Operations | 50 | Yes | Yes |
| API products | Environments | 85 | Planned | Planned |
| OAuth | OAuth access token expiration | >= 180 seconds, <= 30 days | Yes | Yes |
| OAuth | OAuth refresh token expiration | >= 1 day, <= 2 years | Yes | Yes |
| OAuth | OAuth access and refresh token size | 2 KB | Yes | Planned |
| OAuth | External OAuth access token size | 2 KB | Yes | Planned |
| OAuth | Custom attributes on OAuth tokens | 18 | Yes | Planned |
| OAuth | Custom attribute name size | 1 KB | Yes | Planned |
| OAuth | Custom attribute value size | 2 KB | Yes | Planned |
| Environment and organization | Environments per organization | Apigee: up to 85, but depends on contract; Apigee hybrid: 85 | Yes | Yes |
| Environment and organization | Environment groups per organization | Apigee: up to 85; Apigee hybrid: 85 | Yes | Yes |
| Environment and organization | Environment group attachments per org | 100 | Yes | Yes |
| Environment and organization | Instances per organization (max Cassandra pods per organization: 150) | 10 (11 for hybrid) | Yes | Planned |
| Environment and organization | Instances per region | 1 | Yes | N/A |
| Environment and organization | Regions per organization (max Cassandra pods per organization: 150) | 10 (11 for hybrid) | Yes | N/A |
| Environment and organization | API base paths per organization | 6,000 | Yes | Yes |
| Environment and organization | Hostnames per environment group | 100 | Yes | Yes |
| Environment and organization | Aliases per key | 100 | Yes | Yes |
| Environment and organization | Developer portals per organization | 10 | Yes | Yes |
| Environment and organization | Developer accounts per portal (counts against Developers per organization) | 800 K | Planned | Planned |
| Environment and organization | Key stores per environment | 100 | Yes | Yes |
| Environment and organization | Kubernetes clusters per org (max Cassandra pods per organization: 150) | 10 | N/A | Planned |
| Environment and organization | Orgs per Cassandra cluster (for a 10-region multi-region installation: 1 organization per Cassandra cluster) | 5 | N/A | Planned |
| Environment and organization | Target servers per environment | 8,000 | Planned | Planned |
| Environment and organization | Trust stores per environment | 1,000 | Yes | Yes |
| Portals | Maximum pages per portal | 1,000 | Yes | Yes |
| Portals | Maximum published APIs or API products per portal | 1,200 | Yes | Yes |
| Portals | Maximum API documentation size for a published API | 4 MB | Yes | Yes |
| Portals | Maximum API categories per portal | 200 | Yes | Yes |
| Portals | Maximum menu items per portal | 200 | Yes | Yes |
| Portals | Maximum files per portal | 500 | Yes | Yes |
| Portals | Maximum file size | 10 MB | Yes | Yes |
| Portals | Maximum file storage usage | 100 MB | Yes | Yes |
| Portals | Maximum audiences per portal | 16 | Yes | Yes |
| Portals | Maximum developer accounts per audience | 800 K (max users) | Planned | Planned |
| Portals | Maximum developer teams per audience | 200 K | Yes | Yes |
| Portals | Developer teams per portal | 200 K | Planned | Planned |
| Portals | Maximum developer teams a developer can be a member of | 64 | Yes | Yes |
| Portals | Maximum members in a developer team | 100 | Yes | Yes |
| Portals | Maximum characters in a portal's Custom Scripts JavaScript field | 150,000 | Yes | Yes |
| Private Service Connect | PSC Network Endpoint Groups (NEGs) for northbound connections | As of October 10, 2024, Apigee does not limit the number of Cloud projects that can connect to an instance through PSC (Google Cloud PSC quota limits apply; previously 50 projects). Up to 100 PSC NEGs per project (previously 20). For instances created before October 10, 2024, update the consumer accept list to use the new limits. Contact Google Cloud Support for more than 1000 PSC NEG connections in total across all connected projects | Yes | N/A |
| Private Service Connect | Endpoint attachments per organization for southbound connections | 1,000 | Yes | N/A |
| DNS peering | Number of peering zones per Apigee organization (constraint imposed by Cloud DNS; applies only to organizations without VPC peering) | 1000 | N/A | N/A |
| System | Target connection timeout | 300 seconds | Planned | Planned |
| System | API proxy request URL size | 10 KB | Yes | Yes |
| System | Request header size | 60 KB | Yes | Yes |
| System | Response header size | 60 KB | Yes | Yes |
| System | Request/response size for buffered (non-streamed) requests | 30 MB | Yes | Yes |
| System | Request/response size for streamed requests (payloads greater than 10 MB are allowed when streaming is enabled; there could be performance implications) | 10 MB | No | No |
| System | TLS / DTLS maximum handshake message size | 128 KB | Yes | Yes |
| System | Target endpoints per proxy | 1,000 | Yes | Yes |
| Debug sessions | Maximum debug sessions | At most 100 debug sessions per minute per project | Yes | Yes |
| Debug sessions | Maximum debug transactions per session | 15 | Yes | Yes |
| Debug sessions | Debug payload (per transaction) | No limit | Yes | Yes |
| Debug sessions | Maximum configurable sampling rate for distributed tracing | 0.5 | Yes | Yes |
| Debug sessions | Maximum debug data size (payloads, headers and flow variables are truncated) | 10 KB | Yes | Yes |
| Analytics APIs | Maximum time range queried via synchronous report (asynchronous queries enforce a 365 day maximum) | 14 days for hybrid and 92 days for Apigee | Yes | Yes |
| Analytics APIs | Calls to the Analytics Metrics API | 100 calls per minute | Yes | Yes |
| Analytics APIs | Calls to the Asynchronous Query API | 300 calls per day | Yes | Yes |
| Analytics APIs | Calls to the Data Export API | 500 calls per day | Yes | Yes |
| API Monitoring | Data retention period | 6 weeks | Yes | Yes |
| API Monitoring | Maximum latency observed | 60 seconds | Yes | Yes |
| Pay-as-you-go | Max Base environments per org | 5 | Yes | N/A |
| Pay-as-you-go | Max Intermediate environments per org | 5 | Yes | N/A |
| Pay-as-you-go | Max Comprehensive environments per org | 85 | Yes | N/A |
| Pay-as-you-go | Max per Base environment per region | 20 | Yes | N/A |
| Pay-as-you-go | Max per Intermediate environment per region | 50 | Yes | N/A |
| Pay-as-you-go | Max per Comprehensive environment per region | 100 included; ability to purchase up to 6000 | Yes | N/A |
| Pay-as-you-go | Max shared flow deployments, subject to restrictions per environment type | 150 | Yes | N/A |
| Apigee Spaces | Max number of Apigee Spaces per organization | 20 | Yes | Yes |
| Apigee Spaces | Max queries per second (QPS) for `list` operations for API proxy, API product and shared flow endpoints | 10 | Yes | Yes |
| MCP in Apigee | Number of MCP tools per organization | Apigee: bounded by size, not by a fixed count; Apigee hybrid: bounded by size, not by a fixed count (see the source's "Estimate MCP tool capacity") | Yes | Yes |
| DecisionCallout policy (Preview) | Maximum `Question` elements per policy invocation | 100 (20 or fewer recommended) | Yes | N/A |
| DecisionCallout policy (Preview) | Maximum `DecisionInputSource` elements per policy | 8 | Yes | N/A |
| DecisionCallout policy (Preview) | Options per `choice` question or levels per `score` question rubric | 2 to 255 | Yes | N/A |
| DecisionCallout policy (Preview) | Maximum total resolved input characters per invocation | 512,000 UTF-16 code units | Yes | N/A |
| DecisionCallout policy (Preview) | Maximum total resolved instruction characters per invocation | 128,000 UTF-16 code units | Yes | N/A |
| DecisionCallout policy (Preview) | Maximum response cache TTL (`ExpirySettings/TimeoutInSeconds`) | 2,592,000 seconds (30 days) | Yes | N/A |
| DecisionCallout policy (Preview) | Gemini platform Decisions API call timeouts | 3 s connect, 5 s I/O (fixed, no retries) | Yes | N/A |

## Notes

- Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.
- Customers are responsible for tracking and staying within the limits; exceeding them can cause high API latencies, low throughput and failing API calls, and support cases caused by limit exceptions may lead to a request to change the configuration. When Google automates enforcement of a limit that is "Planned" it will use commercially reasonable efforts to notify affected customers first.
- Enforced limits are fixed and cannot be increased for individual organizations or environments. Organization entitlement terms apply to all usage; exceeding entitlement limits can increase costs even within these technical limits (see Apigee pricing).
- Apigee hybrid: the higher limits of Subscription 2024 require a newly provisioned organization using hybrid version 1.14 or later ("Enhanced per-environment proxy limits" in the hybrid v1.14 documentation).
- Pay-as-you-go limits "vary" by environment type (see the Pay-as-you-go rows).
- MCP tool capacity: on Apigee X, deployed MCP proxies keep their previous configuration until a new proxy revision is deployed (release notes of December 7, 2026: https://docs.cloud.google.com/apigee/docs/release-notes, retrieved 2026-12-23).
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/reference/api-proxy-configuration-reference
- The source states: "The information above represents current product limits. Google reserves the right to change product features and functionality or the above limits upon posting or otherwise making them accessible."
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/limits (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [endpoint-properties-reference.md](./endpoint-properties-reference.md)
- [naming-guidelines.md](./naming-guidelines.md)
- [api-proxy-configuration-reference.md](./api-proxy-configuration-reference.md)

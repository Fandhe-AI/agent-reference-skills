---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/apigee-feature-summary
---

# Apigee technical feature overview

Feature-level summary of Apigee and Apigee hybrid: behaviors that differ from other API gateways or from Apigee Edge (the source links a separate Edge comparison), Trace/Debug support, the Apigee API conventions, and the Apigee hybrid components. Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.

## Signature / Usage

### Check the status of a deployment

```bash
gcloud apigee deployments describe --api=my-proxy \
  --environment=prod
```

## Options / Props

### Products compared

| Product | Where hosted | Managed by |
|---|---|---|
| Apigee | Google Cloud | Apigee |
| Apigee hybrid | Both Google Cloud and the customer's private data center | Apigee manages the management plane and the customer manages the runtime plane. |

### Summary of Apigee features (Apigee and hybrid)

| Feature | Support |
|---|---|
| API Proxy Revisions | Immutable when deployed |
| Apigee Adapter for Istio | **Deprecated:** We recommend you use Apigee Adapter for Envoy instead. |
| App organization | Organize apps using AppGroups or developer-app associations |
| Deployments | Asynchronous deployments; retrieving deployment status is based on the last time the runtime plane "checked-in" with the management plane |
| Environments | Support for environment groups; self-service through the Apigee UI and APIs; flexibility in serving topology; an MP pod can only serve one environment |
| gRPC-based proxy support | Process unary gRPC-protocol API requests to a gRPC target server |
| HTTP/1.1 header field name case | Converts HTTP/1.1 header field names to lowercase when forwarded to the backend. This behavior may affect applications that expect case to be preserved. |
| Keystores/Truststores | Northbound managed as Kubernetes secrets |
| KVMs | Encrypted, environment-scoped KVMs can be created in the Apigee UI; KVMs are always encrypted; KVM entries cannot be added, updated, or viewed in the UI; use the `private.` attribute with all variables when accessing a KVM with the `GET` command to hide the KVM information in a debug (Trace) session (without `private.` the KVM is still encrypted, but the information appears decrypted in the debug Trace session and no exception is thrown); manage entries with the `keyvaluemaps.entries` API or the KeyValueMapOperations policy; property sets cover some of the same use cases; the `<MapName>` element lets the KeyValueMapOperations policy choose the KVM dynamically at runtime |
| Monetization | Supported in Apigee and Apigee hybrid |
| Node.js | Node.js API proxies are not supported; Apigee recommends hosting Node.js applications as separate containers in Kubernetes (same or different cluster) |
| OAuth | New RevokeOAuthv2 policy revokes by end user ID, app ID, or both |
| Policies | See the Policy overview |
| Resources | Cannot use organization-level resources |
| Roles and Permissions | Managed through the Google Cloud console's IAM service; some curated out-of-the-box roles; custom roles can include other Google Cloud permissions |
| SOAP services in the Build a proxy wizard | Not supported (the source points to the open source project `wsdl2apigee`) |
| Trace/Debug Sessions | See the next table |
| Virtual Hosts | Hybrid: the ingress is implemented through Anthos Service Mesh and keys and certs are deployed directly to Kubernetes. Apigee: each instance exposes an HTTPS endpoint via self-signed certificate; the CA for the certificate can be downloaded by querying the org. |

### Trace/Debug support

| Feature | Apigee and hybrid support |
|---|---|
| Timeliness | Slight delay; asynchronous |
| Session name/ID | Doesn't accept session name from the user |
| Filters | Complex filtering logic with AND and OR; access to any flow variable in the flow variables reference; syntax is the same as conditionals |
| Session timeout | Defines only the length of the debug session, starting when the Message Processor receives the request to run in debug mode. Default is 5 minutes if the session was initiated with the API and 10 minutes if it was initiated in the UI. Data is persisted for 24 hours before hybrid automatically deletes it. |
| Session validity | Time in which the session creation request is valid; if the debug session does not start in time, the Synchronizers can disregard the request. Keep Synchronizers' clocks in sync. |
| Trace request count | Default is 10 per Message Processor; maximum is 15 |
| APIs | Debug Session API and Debug Session Data API |

### Apigee API overview

| Behavior | Apigee APIs |
|---|---|
| Base domain | `apigee.googleapis.com` |
| Media types | `application/json` |
| Authentication | OAuth2 |
| Timestamps in keys | `String` format, for example `"createdAt": "1234"`, `"lastModifiedAt": "5678"` |
| Structure of `expand=false` query parameter | `{ "proxies": [ { "name": "helloworld" }, { "name": "weather" } ] }` |
| Query parameters prefixed by underscore | Not supported (`optimal=true`) |
| Properties in payloads `created_by`, `modified_by`, `self` | Not supported |
| Default values in payloads | Not included |
| Error handling structure | `{ "error": { "code": 409, "message": "...", "status": "ABORTED", "details": [...] } }` |
| Cache deletion response | Returns `204 No Content` |
| Cache API operations | List and delete only; a short-lived L1 cache is automatically created when you deploy an API proxy |

### Apigee metrics APIs

| Feature | Apigee APIs |
|---|---|
| API endpoint | `apigee.googleapis.com` |
| Daily analytics emails | No APIs supported |
| Async Query List API | The `userId` property is omitted from the response |
| Custom report APIs | The `createdBy` and `lastModifiedBy` properties have been removed from the response |

### Apigee hybrid features

| Service | hybrid Area |
|---|---|
| Analytics | A data collection pod in the runtime plane uses fluentd and UDCA (Universal Data Collection Agent) to gather analytics and feed the UAP (Unified Analytics Platform) in the management plane |
| API Proxy Gateway | The Message Processor (MP) processes incoming requests; MPs are containerized apps in the runtime plane |
| Persistence | Cassandra provides persistence for the KMS, KVM, quota, and cache features |
| Deployment | The Synchronizer keeps API proxy configurations, environment information, and other data up to date between the management plane and runtime plane |
| Administrative User Interface | The Apigee UI is a containerized app hosted on the management plane |
| Load Balancing | An Istio Ingress controller hands requests to the Router/Message Processor (RMP) containerized app in the runtime plane |
| APIs | Apigee APIs are accessed through the Management Server and MART; MART interacts with the local Cassandra datastore and serves as an API provider for runtime data entities |
| Metrics | Managed by a single Prometheus server per cluster for all services |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/apigee-feature-summary (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/deployments/describe (gcloud 593.0.0 help); the source page has no code block (its JSON shapes sit inside table cells and stay inline).
- Deprecated: the source table states for Apigee Adapter for Istio "Deprecated: We recommend you use Apigee Adapter for Envoy instead." (Apigee Adapter for Envoy belongs to `gcp-apigee-ops`.)
- The KVM row says KVM data is encrypted but appears decrypted in a Trace session unless variables use the `private.` prefix; treat KVM values read in debug sessions as sensitive.
- Machine-generated gcloud, REST, and IAM pages for Apigee are separate; the API conventions above apply to `https://apigee.googleapis.com/v1/...`.
- Deprecated: the Apigee hybrid release notes (https://docs.cloud.google.com/apigee/docs/hybrid/release-notes, retrieved 2026-11-30) list for v1.9.0 "Support for customer-installed Anthos Service Mesh deprecated", and the Apigee hybrid supported-platforms page (https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms, retrieved 2026-11-30) says "Cloud Service Mesh is automatically installed with Apigee hybrid 1.9 and newer". Anthos Service Mesh is now named Cloud Service Mesh (covered by `gcp-gke`). The Anthos Service Mesh and Istio Ingress rows above are kept as in the source.

## Related

- [what-apigee.md](./what-apigee.md)
- [environments-overview.md](./environments-overview.md)
- [organization-structure.md](./organization-structure.md)

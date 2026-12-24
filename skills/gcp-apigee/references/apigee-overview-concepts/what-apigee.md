---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/what-apigee
---

# What is Apigee

Apigee is Google Cloud's native API management platform to build, manage, and secure APIs for any use case, environment, or scale. It places an API proxy layer between your backend services and internal or external clients, and adds policies (security, traffic management, data mediation, extensions) in that layer so the backend can stay unchanged. This page also covers the Apigee AI gateway capabilities, which govern and optimize AI traffic and turn existing services into discoverable agent tools. Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.

## Signature / Usage

### List the API proxies in the active project

```bash
gcloud apigee apis list
```

### Supported API styles

Apigee supports REST, gRPC, SOAP, and GraphQL (the source links gRPC to the ExternalCallout policy, SOAP to the MessageValidation policy, and GraphQL to the GraphQL policy).

### Who uses Apigee

- API producers: build and manage the APIs that expose backend services. Challenges: security, discoverability, measurability.
- API consumers: use the API data in client applications. Challenges: flexibility, ease of use, reliability.

### Key benefits

- API discoverability: a developer portal where app developers find APIs and documentation and register (see the Publishing overview).
- API insights: Advanced API security, API monitoring, and analytics to secure access, monitor uptime and traffic with alerting, and see how APIs are used.
- API reliability: policies run at the proxy level, which isolates API consumers from the backend so backend changes do not interrupt client apps.

## Options / Props

### AI gateway capabilities

| Group | Capability | Description |
|---|---|---|
| Govern and secure | AI gateway example | Complete AI gateway combining Model Armor, cross-provider model routing, semantic caching, and automatic fallback |
| Govern and secure | Model Armor | Shield the system from prompt injection and filter inappropriate content before it reaches users or the model |
| Govern and secure | MCP security policies | Add an OAuth V2 security policy so all requests to an MCP proxy are authenticated and authorized |
| Govern and secure | JSON-RPC policies | JSON-RPC support for MCP for more granular policy enforcement |
| Optimize and reduce costs | Dynamic model routing | Route requests to different models with policy-driven routing rules |
| Optimize and reduce costs | Semantic caching policy | Serve cached responses for semantically similar queries to cut cost and latency |
| Optimize and reduce costs | LLM Token Limit Policy | Quota and rate limits so applications do not exceed token quotas |
| Optimize and reduce costs | AI and MCP tool performance insights | Track LLM token usage by model and app; monitor model latency, error rates, and MCP tool performance on the Insights page in API hub |
| Translate APIs into Tools | Specification Boost | Generate descriptions, schemas, and documentation for APIs |
| Translate APIs into Tools | Expose APIs as MCP tools | Let AI assistants and agents discover and invoke APIs as tools |
| Translate APIs into Tools | Manage MCP Servers and tools in API hub | Import, register, and manage MCP APIs and tools in API hub |
| Translate APIs into Tools | Distribute agentic skills with API hub | Organize and manage agentic skills in API hub |
| Enable integrations | Register MCPs in Agent Registry | Sync tools and server metadata with Agent Registry |
| Enable integrations | Semantic search in API hub with MCP | Natural-language search of API hub, also usable by agents |
| Enable integrations | Extension processor policies | Apply Apigee policies to traffic not fronted by an Apigee proxy, including an AI agent's model and MCP tool calls |
| Enable integrations | Dialogflow integration | Manage interactions between Dialogflow and backend services for Contact Center AI |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/what-apigee (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/ai-capabilities (retrieved 2026-11-30, the AI and MCP tool performance insights row 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- The "Insights page in API hub" wording in the AI and MCP tool performance insights row follows the ai-capabilities page as retrieved 2026-12-23. The what-apigee page still read "API insights" under Key benefits on the same date.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/apis (gcloud 593.0.0 help); neither source page contains code.
- The twins have no code; the source also shows next-step links for eval orgs, Pay-as-you-go provisioning in the Cloud Console, and building a first proxy (create, deploy, call).
- Apigee AI gateway tutorials and the AI Gateway Labs repository on GitHub are referenced by the source; Apigee API hub, Agent Registry (`gcp-agent-platform`), and Model Armor (`gcp-security-compliance`) are covered by other skills, `gcp-api-management` for API hub.

## Related

- [apigee-feature-summary.md](./apigee-feature-summary.md)
- [basic-concepts.md](./basic-concepts.md)
- [api-proxies-concepts.md](./api-proxies-concepts.md)

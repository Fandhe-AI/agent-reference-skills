---
source: https://docs.cloud.google.com/apigee/docs/apihub/apis-intro
---

# API hub resource concepts

Overview of the API hub entities: API resources, versions, specifications, operations and MCP tools, and deployments. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### Describe an API resource

```bash
gcloud apihub apis describe my-api --project=my-project \
    --location=us-central1
```

### Describe a version of an API

```bash
gcloud apihub apis versions describe my-version --api=my-api \
    --project=my-project --location=us-central1
```

### Describe a deployment

```bash
gcloud apihub deployments describe my-deployment \
    --project=my-project --location=us-central1
```

## Options / Props

### API resources

| Aspect | Detail |
|---|---|
| Definition | Every registered API is an API resource: a central record of metadata, specifications and usage information. |
| Auto-registration | Attaching a runtime project registers all APIs in it as API resources; API hub creates a plugin instance in the background for that gateway service. |
| Manual registration | Provide API metadata and specification files; useful for APIs not in a runtime project. |
| Plugins | Also called on-ramp plugins; the framework for ingesting metadata from API management platforms. Ingestion is managed through plugin instances. |

### API resource components

| Component | Detail |
|---|---|
| API version | The state of an API at a point in time; an API can have multiple versions. |
| Specifications | Machine-readable interface descriptions: OpenAPI (REST), gRPC proto files (gRPC), MCP schema (Model Context Protocol). |
| Operations and MCP tools | HTTP operations (REST, SOAP) and MCP tools (for AI agents). |
| Deployments | Where a specific version of an API is running. |
| Attributes | System attributes (predefined, such as API style, Target users, Maturity level) and additional (custom) attributes. |

### Versions

| Topic | Detail |
|---|---|
| Grouping | A version is a logical grouping: for REST, usually a set of operations; for an MCP API, a set of tools. |
| Good practice | A version includes operations or tools that are deployed together. |
| Creating | Add a spec to a version and API hub parses it (OpenAPI to operations, MCP schema to tools); without a supported spec, create the version and populate it manually; auto-registration of Apigee proxies also parses details. |
| New version? | Adding a function deployed to all current deployments may not need a new version; a backwardly incompatible change associated with a new deployment may. |

### Specifications

| Topic | Detail |
|---|---|
| Supported formats | OpenAPI (REST), Protocol Buffers (RPC), WSDL (SOAP), MCP schema files (MCP). |
| Parsing | Only OpenAPI specifications (v2.0, v3.0 and v3.1) in JSON and YAML (REST API style) and MCP schema (MCP API style). |
| Attaching | Upload a spec when creating a version or attach one to an existing version; a version can hold multiple specs of the same or different type. |

### Operations and MCP tools

| Topic | Detail |
|---|---|
| Created by | Specification parsing, the Google Cloud console (operations only; creating MCP tools in the console is not supported), or the Operations API / Specifications API. |
| Apigee proxies | Only the OpenAPI spec from the latest deployed revision is used to generate the operations list. |
| Uses | Semantic Search indexing, API exploration, function-level dependency analysis in the supply chain (not supported for MCP tools). |

### Deployments

| Topic | Detail |
|---|---|
| Definition | Describes where an API is hosted: an Apigee API proxy, an API deployed to API Gateway, or other Google Cloud or non-Google Cloud services. |
| Associations | A version can have multiple deployments (dev, staging, UAT, production); a deployment can be associated with multiple versions. |
| Required attributes | Deployment type (for example Apigee, Apigee hybrid, Apigee Edge Private Cloud), Resource URI, Endpoints (IP addresses or hostnames). |
| Apigee Resource URI | Recommended format `organizations/([^/]+)/environments/([^/]+)/apis/([^/]+)$`, for example `organizations/myorg/environments/prod/apis/iloveapis`. |

## Notes

- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis/describe (gcloud 593.0.0 help)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apihub/apis/versions/describe (gcloud 593.0.0 help)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apihub/deployments/describe (gcloud 593.0.0 help)
- Five source pages are merged here because none of them has code of its own.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/apis-intro (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/versions-intro (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/specs-intro (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/operations-intro (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/deployments-intro (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [register-api.md](./register-api.md)
- [plugins.md](./plugins.md)
- [api-supply-chain.md](./api-supply-chain.md)
- [what-is-api-hub.md](./what-is-api-hub.md)

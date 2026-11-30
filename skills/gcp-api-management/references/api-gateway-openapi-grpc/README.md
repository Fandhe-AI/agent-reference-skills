# api-gateway-openapi-grpc

| Name | Description | Path |
|------|-------------|------|
| OpenAPI overview | Supported OpenAPI versions (2.0, 3.0.x, 3.1.x) and basic document structure | [openapi-overview.md](./openapi-overview.md) |
| OpenAPI 2.0 extensions | `x-google-*` extensions for OpenAPI 2.0 (backend, JWT, quota, CORS) | [oasv2-extensions.md](./oasv2-extensions.md) |
| OpenAPI 3.x extensions | `x-google-api-management`, `x-google-backend`, `x-google-auth`, model router, MCP tool | [oasv3-extensions.md](./oasv3-extensions.md) |
| OpenAPI 2.0 limitations | Unsupported or unenforced OpenAPI 2.0 features | [openapi-limitations.md](./openapi-limitations.md) |
| OpenAPI 3.x limitations | Servers, size limits, MCP Public Preview limits, carried-over limits | [openapi-v3-limitations.md](./openapi-v3-limitations.md) |
| Migrate to OpenAPI 3.x | Move a gateway from an OpenAPI 2.0 to an OpenAPI 3.x API config | [migrate-oasv3.md](./migrate-oasv3.md) |
| Path templating | Exact, single and double wildcard matching, syntax rules, limits | [path-templating.md](./path-templating.md) |
| Passing data to the backend | Request and response data, backend address, path translation | [passing-data.md](./passing-data.md) |
| gRPC overview | gRPC with API Gateway, transcoding and limitations | [grpc-overview.md](./grpc-overview.md) |
| gRPC service configuration | Service config YAML, selectors, quotas, annotations | [grpc-service-config.md](./grpc-service-config.md) |
| Get started with gRPC on Cloud Run | Tutorial: descriptor, API config, gateway and client | [get-started-cloud-run-grpc.md](./get-started-cloud-run-grpc.md) |
| Cloud Endpoints APIs on API Gateway | Deploy Endpoints OpenAPI specs on API Gateway and the `host` difference | [endpoints-apis.md](./endpoints-apis.md) |

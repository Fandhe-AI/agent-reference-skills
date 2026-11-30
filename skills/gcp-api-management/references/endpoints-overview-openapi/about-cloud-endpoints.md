---
source: https://docs.cloud.google.com/endpoints/docs/openapi/about-cloud-endpoints
---

# About Cloud Endpoints and choosing an Endpoints option

Endpoints is a distributed API management system. It provides an API console, hosting, logging, monitoring, and other features to help you create, share, maintain, and secure your APIs. It runs with the Extensible Service Proxy (ESP) or the Extensible Service Proxy V2 (ESPv2). This page also covers the choice between Endpoints for OpenAPI, Endpoints for gRPC and Endpoints Frameworks (App Engine standard environment).

## Signature / Usage

### Deploy the Endpoints configuration

With Endpoints for OpenAPI you configure the API surface and Endpoints features in an OpenAPI configuration file, deploy it to Service Management with the Google Cloud CLI, then deploy ESP or ESPv2 and the API backend.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/endpoints/services/deploy (gcloud 593.0.0 help)

```bash
gcloud endpoints services deploy ~/my_app/openapi.json
```

## Options / Props

### Proxy support by platform (Endpoints for OpenAPI)

| Platform | Proxy |
|---|---|
| App Engine flexible | ESP only |
| Google Kubernetes Engine | ESP or ESPv2 |
| Compute Engine | ESP or ESPv2 |
| Kubernetes | ESP or ESPv2 |
| App Engine standard | ESPv2 only |
| Cloud Run functions | ESPv2 only |
| Cloud Run | ESPv2 only |
| Knative serving | ESPv2 only |

### Computing options by Endpoints option

|   | **ESP for OpenAPI** | **ESP for gRPC** | **ESPv2 for OpenAPI** | **ESPv2 for gRPC** | **Endpoints Frameworks** |
|---|---|---|---|---|---|
| **App Engine standard environment generation 1** | No | No | Yes | No | Java 8 and Python 2.7 runtimes |
| **App Engine standard environment generation 2** | No | No | Yes | No | No |
| **App Engine flexible environment** | Yes | No | No | No | No |
| **Cloud Run functions** | No | No | Yes | No | No |
| **Cloud Run** | No | No | Yes | Yes | No |
| **Knative serving** | No | No | Yes | Yes | No |
| **Compute Engine** | Yes | Yes | Yes | Yes | No |
| **GKE** | Yes | Yes | Yes | Yes | No |
| **Kubernetes** | Yes | Yes | Yes | Yes | No |
| **Other non-Google Cloud** | Yes | Yes | Yes | Yes | No |

### How each option describes the API

| Option | API description | Languages |
|---|---|---|
| Endpoints for OpenAPI | OpenAPI 2.0 and OpenAPI 3.x document (JSON or YAML) | Any (language-agnostic); any REST framework such as Django or Jersey |
| Endpoints for gRPC | `.proto` files; RPC method parameters and return types are protocol buffer messages | Languages supported by `protoc`: C++, C#, Objective-C (for iOS), Dart, Go, Java (including Android), Node.js, Python, Ruby |
| Endpoints Frameworks | Annotations (Java) or decorators (Python) in source code | Java 8 and Python 2.7 only (App Engine standard) |

## Notes

- ESP is maintained for preexisting users. New users are encouraged to follow the tutorials for ESPv2. Both products are generally available and production-ready.
- ESP is an NGINX-based proxy that runs in its own Docker container (the source says it "is distributed in the Container Registry"; see the inconsistency below). ESPv2 is Envoy-based and supports version 2 of the OpenAPI Specification and gRPC specifications. Endpoints is optimized for the Docker container environment: you can host your API anywhere Docker is supported as long as it has internet access to Google Cloud.
- Source inconsistency: the source says ESP "is distributed in the Container Registry"; the Endpoints gRPC overview (https://docs.cloud.google.com/endpoints/docs/grpc/about-grpc) says ESP and ESPv2 are available as "A container in Artifact Registry." (see [grpc-service-config.md](../endpoints-grpc/grpc-service-config.md)).
- Container Registry: "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." "`gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown" (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr; see `gcp-devops`).
- For non-serverless platforms, ESP or ESPv2 is deployed as a container in front of the application or as a sidecar. For serverless platforms (Cloud Run, Cloud Run functions, App Engine), ESPv2 is deployed as a Cloud Run service acting as a remote proxy.
- Endpoints Frameworks does not use ESP; it has a built-in API gateway. The source adds that it works with the Java 7 runtime, which "was deprecated and is scheduled to be shut down"; the summary of the App Engine standard support schedule in the published `gcp-run` skill (https://docs.cloud.google.com/appengine/docs/standard/lifecycle/support-schedule, retrieved 2026-11-15) lists Java runtimes from Java 8 (`java8`) up and no Java 7 runtime, so do not plan on Java 7.
- Runtime status: the published `gcp-run` page for the App Engine standard support schedule (https://docs.cloud.google.com/appengine/docs/standard/lifecycle/support-schedule) lists Java 8 (`java8`) and Python 2.7 (`python27`) as first-generation runtimes with End of support 2024-01-31, Deprecated 2026-01-31 and Decommissioned 2027-01-31, and says of runtimes past end of support: "you can no longer create or update apps on these runtimes".
- gRPC APIs aren't supported on App Engine or Cloud Run functions, which don't support HTTP/2.
- Logs and metrics: Endpoints uses Service Infrastructure; view metrics and links to Google Cloud Observability logs and traces on the **Endpoints Services** page in the Google Cloud console.
- Access control: Endpoints can require an API key for any call and validates it; API keys identify the calling app, while authentication determines which user is using the app. Your API server still decides what the authenticated user can do.
- The source also shows Console steps and links to per-platform tutorials.
- Distance line: Service Infrastructure, IAM and API keys at project level are in `gcp-foundation`; API Gateway and Apigee are other products (`gcp-api-management` for API Gateway, `gcp-apigee` for Apigee).
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/about-cloud-endpoints (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/endpoints/docs/choose-endpoints-option (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/endpoints/services/deploy (gcloud 593.0.0 help; the source pages have no code of their own).

## Related

- [architecture-overview.md](./architecture-overview.md)
- [openapi-overview.md](./openapi-overview.md)
- [deploy-endpoints-config.md](./deploy-endpoints-config.md)

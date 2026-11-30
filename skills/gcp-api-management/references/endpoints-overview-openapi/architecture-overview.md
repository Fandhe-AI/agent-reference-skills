---
source: https://docs.cloud.google.com/endpoints/docs/openapi/architecture-overview
---

# Endpoints architecture overview

Endpoints is a distributed API management system comprising services, runtimes, and tools, providing management, monitoring, and authentication. The components are ESP or ESPv2, Service Control, Service Management, the Google Cloud CLI and the Google Cloud console.

## Signature / Usage

### Inspect a deployed service configuration

ESP or ESPv2 obtains its service configuration from Service Management on startup; the configuration is generated from the OpenAPI specification (or from the gRPC service configuration YAML file).

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/endpoints/configs/describe (gcloud 593.0.0 help)

Adapted (not in the official docs): the configuration ID is written `2017-01-01r0` (lower-case `r`), the format that `gcloud endpoints configs list` returns.

```bash
gcloud endpoints configs describe --service=my-service 2017-01-01r0
```

## Options / Props

### Components

| Component | Role |
|---|---|
| ESP | NGINX-based proxy in front of the backend; injects authentication, monitoring and logging; retrieves the service configuration from Service Management; validates JWTs and Google ID tokens; designed for containerized environments |
| ESPv2 | Envoy-based high-performance proxy in front of an OpenAPI or gRPC backend; supports version 2 of the OpenAPI Specification and gRPC specifications; integrates with Service Infrastructure for authentication, telemetry reports, metrics and security |
| Service Control | Applies API management rules at runtime. Methods: Check (verifies authentication and API keys, indicates whether a call should be permitted) and Report (notifies the systems of record for logging and monitoring) |
| Service Management | Configures the API management rules from the Endpoints configuration (OpenAPI specification) you deploy; also sharing the API, enabling or disabling it in different projects and generating API keys |
| Google Cloud CLI | Deploys the Endpoints configuration to Service Management |
| Google Cloud console | Exposes monitoring and logging data sent from ESP or ESPv2 and recorded by Service Control; shares APIs and lets developers generate API keys |

### Platforms

| Proxy | Platforms |
|---|---|
| ESP | App Engine flexible environment, Compute Engine, Google Kubernetes Engine, Kubernetes |
| ESPv2 | App Engine standard environment, Cloud Run functions, Cloud Run, Knative serving, Compute Engine, Google Kubernetes Engine, Kubernetes |

### Deployment scenarios

| Mode | Proxy | Description |
|---|---|---|
| Remote proxy | ESPv2 | ESPv2 is deployed as a Cloud Run application and configured as a remote backend with the `x-google-backend` field in the OpenAPI service config; one ESPv2 can support multiple remote backends. Used for Cloud Run, Cloud Run functions and App Engine standard |
| Sidecar | ESP and ESPv2 | Container alongside each instance of the backend (server-local topology; avoids the network hop of centralized proxies). Load balancing is applied before traffic reaches the proxy: automatic on App Engine, Cloud Load Balancing on Compute Engine, an ingress proxy on Kubernetes, either on GKE |

## Notes

- Request routing: ESP or ESPv2 creates a trace token for Cloud Trace, matches the path against the API surface, performs authentication for the method, validates a JWT with the signer's public key and its audience field, and calls the Service Control API to validate an API key. Service Control checks the key and that the project associated with the key has enabled the API; an invalid key or a project that has not enabled the API is rejected and logged. On success the request, with all original headers plus a JWT validation header where appropriate, is forwarded to the backend; the response is returned to the caller and final timing information is sent to Trace.
- The sidecar architecture on Kubernetes (ESP as a side-car container in front of the API container, `my-api` at `my-api.com` backed by a Kubernetes service) is the same for ESPv2. The source shows diagrams for the architecture and for Kubernetes.
- Distance line: Service Control and Service Management REST and IAM pages are in `gcp-foundation`; load balancing is in `gcp-load-balancing`; Cloud Trace is in `gcp-observability`.
- Adapted from the official docs: the help example writes the configuration ID as `2017-01-01R0`; the configuration ID format on the service name and configuration ID page (https://docs.cloud.google.com/endpoints/docs/openapi/get-service-name-config-id, retrieved 2026-11-30) is a date stamp followed by a lower-case `r` and the revision number (for example `2017-02-13r0`), see [get-service-name-config-id.md](./get-service-name-config-id.md). Not verified whether the upper-case form is rejected.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/architecture-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/endpoints/configs/describe (gcloud 593.0.0 help; the source page has no code of its own).

## Related

- [about-cloud-endpoints.md](./about-cloud-endpoints.md)
- [get-service-name-config-id.md](./get-service-name-config-id.md)
- [deploy-endpoints-config.md](./deploy-endpoints-config.md)

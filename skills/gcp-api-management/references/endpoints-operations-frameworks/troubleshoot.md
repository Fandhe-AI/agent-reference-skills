---
source: https://docs.cloud.google.com/endpoints/docs/openapi/troubleshoot
---

# Troubleshooting Cloud Endpoints

General troubleshooting for Cloud Endpoints (OpenAPI and gRPC with ESP): where to look for configuration deployment errors, backend deployment errors and response errors, how to check that the required services and permissions are in place, and how to get debug output from gcloud.

## Signature / Usage

### Check required services

Endpoints and ESP require the Service Management API and Service Control API. Confirm they are enabled:

```bash
gcloud services list
```

If they are missing, enable them:

```bash
gcloud services enable servicemanagement.googleapis.com
gcloud services enable servicecontrol.googleapis.com
```

Also enable your Endpoints service:

```bash
gcloud services enable ENDPOINTS_SERVICE_NAME
```

### Debug output and service configuration

```bash
gcloud --verbosity=debug COMMAND
```

```bash
gcloud endpoints services describe SERVICE_NAME
```

## Options / Props

| Name | Title |
|---|---|
| `servicemanagement.googleapis.com` | Service Management API |
| `servicecontrol.googleapis.com` | Service Control API |

| Problem | Where to go |
|---|---|
| Error from `gcloud endpoints services deploy` | [troubleshoot-config-deployment.md](../endpoints-overview-openapi/troubleshoot-config-deployment.md) |
| Proxy deployment on App Engine flexible environment | https://docs.cloud.google.com/endpoints/docs/openapi/troubleshoot-aeflex-deployment |
| Proxy deployment on Compute Engine | https://docs.cloud.google.com/endpoints/docs/openapi/troubleshoot-gce-deployment |
| Proxy deployment on GKE | https://docs.cloud.google.com/endpoints/docs/openapi/troubleshoot-gke-deployment (the gRPC version is [troubleshoot-gke-deployment.md](../endpoints-grpc/troubleshoot-gke-deployment.md)) |
| Error response to a request | [troubleshoot-response-errors.md](./troubleshoot-response-errors.md) |

## Notes

- In most cases `gcloud endpoints services deploy` enables the required services. It completes successfully without enabling them if you used a third-party application such as Terraform and didn't include these services, or if you deployed to an existing project in which these services were explicitly disabled.
- To determine `ENDPOINTS_SERVICE_NAME`: after deploying, the **Endpoints** page in the Cloud console lists names under **Service name**. For OpenAPI it is the `host` field of your OpenAPI spec; for gRPC it is the `name` field of your gRPC Endpoints configuration.
- The instance running ESP needs permissions to call Service Management and Service Control. See the Cloud Run ESPv2 tutorial ([set-up-cloud-run-espv2.md](../endpoints-openapi-espv2-deploy/set-up-cloud-run-espv2.md)), the Compute Engine tutorial (https://docs.cloud.google.com/endpoints/docs/openapi/get-started-compute-engine-docker#checking_required_permissions) and the GKE tutorial (https://docs.cloud.google.com/endpoints/docs/openapi/get-started-kubernetes-engine#checking_required_permissions).
- "Proxy OAuth fails yet requests pass": make sure there is a `security` section that has your OAuth definition in your OpenAPI document (see the Getting started sample on GitHub).
- Debug output can include request and response information from the server; do not paste it into public places without review.
- Distance line: Service Usage (`gcloud services`) is covered by the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/troubleshoot (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [troubleshoot-response-errors.md](./troubleshoot-response-errors.md)
- [monitoring-your-api.md](./monitoring-your-api.md)
- [tracing.md](./tracing.md)

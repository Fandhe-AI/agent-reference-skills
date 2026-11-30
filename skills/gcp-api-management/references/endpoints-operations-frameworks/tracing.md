---
source: https://docs.cloud.google.com/endpoints/docs/openapi/tracing
---

# Tracing your API with Cloud Trace

After you deploy the Extensible Service Proxy (ESP) or ESPv2 and your API backend, the proxy intercepts all requests, performs the necessary checks, forwards the request, and reports telemetry, including traces sent to Cloud Trace. This page covers viewing traces, the spans each proxy creates, the sampling rate, estimating Trace cost, disabling ESP trace sampling, and trace context propagation.

## Signature / Usage

### Disable ESP trace sampling on App Engine flexible

Add `trace_sampling: false` in the `endpoints_api_service` section of `app.yaml` (in every `app.yaml` for microservices):

```yaml
endpoints_api_service:
  name: example-project-12345.appspot.com
  rollout_strategy: managed
  trace_sampling: false
```

```bash
gcloud components update
```

```bash
gcloud app deploy
```

To re-enable, remove the `trace_sampling` option and run `gcloud app deploy` again.

### Disable ESP trace sampling on Compute Engine with Docker

```bash
gcloud compute ssh [INSTANCE_NAME]
```

Stop and remove the running `esp` container, then add `--disable_cloud_trace_auto_sampling` to the ESP flags and run `docker run` again:

Adapted (not in the official docs): the source only says to issue `docker run` again; the container named `esp` already exists, so stop and remove that container first (this deletes only the `esp` container, not the backend container or the image). Run it as a user that can use Docker (prefix `sudo` only if your environment requires it).

```bash
docker stop esp
docker rm esp
```

Adapted (not in the official docs): the source prefixes the command with `sudo`; it is removed, so run it as a user that can use Docker (prefix `sudo` only if your environment requires it).

```bash
docker run \
    --name=esp \
    --detach \
    --publish=80:8080 \
    --net=esp_net \
    gcr.io/endpoints-release/endpoints-runtime:1 \
    --service=[SERVICE_NAME] \
    --rollout_strategy=managed \
    --backend=[YOUR_API_CONTAINER_NAME]:8080 \
    --disable_cloud_trace_auto_sampling
```

To re-enable sampling, stop and remove the `esp` container again and run the same `docker run` command without `--disable_cloud_trace_auto_sampling`.

### Disable ESP trace sampling on GKE

Add the following to the `containers` section of `deployment.yaml`:

```yaml
containers:
- name: esp
  image: gcr.io/endpoints-release/endpoints-runtime:1
  args: [
    "--http_port=8081",
    "--backend=127.0.0.1:8080",
    "--service=[SERVICE_NAME]",
    "--rollout_strategy=managed",
    "--disable_cloud_trace_auto_sampling"
  ]
```

Adapted (not in the official docs): `kubectl apply -f` instead of `kubectl create -f`, because the flag is added to an existing Deployment (`apply` also creates it if it does not exist yet).

```bash
kubectl apply -f deployment.yaml
```

To re-enable sampling, remove `--disable_cloud_trace_auto_sampling` and update the Deployment again with `kubectl apply -f deployment.yaml`.

## Options / Props

### Spans created by ESPv2 (at least 2 per trace)

| Span | Meaning |
|---|---|
| `ingress OPERATION_NAME` | The entire request and response. |
| `router BACKEND egress` | Time ESPv2 waits for the backend, including the network hop. |
| `JWT Remote PubKey Fetch` | Created when authentication is required and the public key (cached 5 minutes) isn't in the cache. |
| `Service Control remote call: Check` | Created when an API key is required and the validation information isn't in the cache. |

### Spans created by ESP (at least 4 per trace)

| Span | Meaning |
|---|---|
| (entire request) | A span for the entire request and response. |
| `CheckServiceControl` | The call to Service Control's `services.check` method. |
| `QuotaControl` | Checks whether a quota is configured on your API. |
| `Backend` | Time spent in your API's backend code. |
| `CheckAuth` | In every trace if the API requires authentication; public key cached 5 minutes. |
| `HttpFetch` | When the public key isn't in the cache. |
| `CheckServiceControlCache` | In every trace if the API requires an API key. |
| `QuotaServiceControlCache` | In every trace if a quota is set. |
| `Call ServiceControl server` | When cached information isn't available and ESP calls Service Control. |

### Trace sampling by ESP

| Requests in a second | Traces sent |
|---|---|
| 0 | 0 |
| less than or equal to 999 | 1 |
| 1000 to 1999 | 2 |
| 2000 to 2999 | 3 |

Estimate with `ceiling(requests per second/1000)`.

### Trace context headers supported by ESPv2

| Header | Description |
|---|---|
| `traceparent` | Standard W3C trace context header; extracted and propagated by default. |
| `x-cloud-trace-context` | Google Cloud's header; vendor-specific. |
| `grpc-trace-bin` | Used by gRPC backends with the OpenCensus library. |

## Notes

- ESP warning in the source: "ESP does not provided detailed information for spans. It also creates extra spans that are not meaningful. Please migrate to ESPv2 to view detailed traces that follow tracing best practices."
- Trace cost estimate: spans per month = seconds per month with traffic x spans per trace. Source example: 5 requests per second, sampling ceiling(5/1000) = 1, 4 spans per trace, about 3600 x 8 x 20 = 576,000 seconds, about 2,304,000 spans. Pricing is on the Trace pricing page (not copied).
- A client can force a trace with the `X-Cloud-Trace-Context` header; ESP then sends trace data even if sampling is disabled. Traces are independent of the graphs on the Endpoints Services page.
- ESP on a Compute Engine VM without a Docker container has no equivalent metadata key for `--disable_cloud_trace_auto_sampling`; run ESP in a container to disable sampling.
- Unlike ESPv2, trace context propagation in ESP must be enabled manually via startup options, and ESP does not support the `traceparent` header. Distributed tracing needs client and backend support (the source recommends OpenTelemetry).
- ESPv2 only creates spans for network calls that block the incoming request; local processing creates time events instead.
- Try deployment changes in a disposable project first.
- Distance line: Cloud Trace itself is covered by the `gcp-observability` skill.
- The source also shows the Console steps for viewing traces.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/tracing (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the `docker` commands are written without the source's `sudo` prefix; run them as a user that can use Docker.
- Corrected from the official docs: the source starts the service with `kubectl create -f deployment.yaml` after adding or removing `--disable_cloud_trace_auto_sampling`; `kubectl create` does not update a Deployment that already exists, so the page uses `kubectl apply -f deployment.yaml`. kubectl v1.33.9 `kubectl apply --help` says "Apply a configuration to a resource by file name or stdin. The resource name must be specified. This resource will be created if it doesn't exist yet. To use 'apply', always create the resource initially with either 'apply' or 'create --save-config'." If the Deployment was first created with plain `kubectl create`, the last sentence of that help applies.
- Adapted from the official docs: the source says to "Issue the `docker run` command to restart ESP" after adding or removing `--disable_cloud_trace_auto_sampling`; Docker 29.9.3 `docker run --help` describes the command as "Create and run a new container from an image", so running `docker run --name=esp` again creates a second container with the same name, which fails while the container named `esp` exists, so the page stops and removes the `esp` container (`docker stop esp`, `docker rm esp`) first.
- GKE access: `kubectl` authenticates to GKE through `gke-gcloud-auth-plugin`, which the GKE page "Install kubectl and configure cluster access" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, retrieved 2026-11-16, as summarized in the `gcp-gke` skill) says `kubectl` and other clients require (mandatory for Kubernetes 1.26 and later clients). Before the `kubectl` commands, check and install the plugin and fetch the cluster credentials with `gcloud container clusters get-credentials`, as shown in `endpoints-openapi-espv2-deploy/get-started-kubernetes-engine-espv2.md`.

## Related

- [monitoring-your-api.md](./monitoring-your-api.md)
- [troubleshoot.md](./troubleshoot.md)

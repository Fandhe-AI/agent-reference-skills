---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-dedicated-endpoints
---

# Dedicated public endpoints

A dedicated public endpoint is a public endpoint for online inference with dedicated networking, optimized latency, larger payloads and longer timeouts. It is recommended as a best practice for serving online inferences.

## Signature / Usage

Create the endpoint (inference timeout and request-response logging can be set at creation), then deploy the model with the API; for gRPC requests include the `x-vertex-ai-endpoint-id` header.

With the Agent Platform SDK for Python, send an inference to a dedicated endpoint with `use_dedicated_endpoint`:

```text
endpoint.predict(instances=instances, use_dedicated_endpoint=True)
```

## Notes

- Benefits:
  - Dedicated networking: Requests are isolated from other users' traffic
  - Optimized network latency
  - Larger payload support: Up to 10 MB
  - Longer request timeouts: Configurable up to 1 hour
  - Generative AI-ready: Streaming and gRPC are supported; inference timeout configurable up to 1 hour
- Supported APIs:
  - Predict
  - RawPredict
  - StreamRawPredict
  - Chat Completion: Gemini Enterprise Agent Platform Model Garden only
- Source inconsistency: this list omits `Invoke`, which [get-online-predictions.md](./get-online-predictions.md) lists for dedicated endpoints: "This feature is in public preview and only supports HTTP calls on dedicated endpoints."
- Limitations: deployment of tuned Gemini models isn't supported; VPC Service Controls isn't supported (use a Private Service Connect endpoint instead).
- Dedicated endpoints support both HTTP and gRPC; for gRPC the `x-vertex-ai-endpoint-id` header must be included for proper endpoint identification.
- Source inconsistency: the dedicated endpoint URL path comes from `dedicatedEndpointDns` (REST) or `Endpoint.dedicated_endpoint_dns` (Python SDK), stated on https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions; the REST schema calls that field "DNS of the dedicated endpoint".
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/get-online-predictions (same scope; this page has no code). It is a fragment in the source (it defines neither `endpoint` nor `instances`), so it is shown as text; `Endpoint.predict` takes `use_dedicated_endpoint` in google-cloud-aiplatform 2.10.0.
- The source also links a Model Garden Gemma deployment notebook (not copied) and the console deployment page.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-dedicated-endpoints (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [choose-endpoint-type.md](./choose-endpoint-type.md)
- [deploy-model-api.md](./deploy-model-api.md)
- [get-online-predictions.md](./get-online-predictions.md)

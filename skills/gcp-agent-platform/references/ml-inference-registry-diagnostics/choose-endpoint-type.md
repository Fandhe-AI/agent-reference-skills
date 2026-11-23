---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/choose-endpoint-type
---

# Choose an endpoint type

Deploying a model for online inference needs an endpoint. Types: dedicated public endpoint (recommended), shared public endpoint, dedicated private endpoint using Private Service Connect (recommended), and private endpoint (private services access over VPC Network Peering).

## Signature / Usage

Tuned Gemini models can only be deployed to shared public endpoints, and private services access endpoints have no encryption in transit (see the table below). Creating a private endpoint (private services access) by adding `--network`:

Adapted (not in the official docs): added `--project=PROJECT_ID`, and the display name is read from `endpoint-name.txt` (save it there first) (Notes).

```bash
endpoint_name=$(cat endpoint-name.txt) && [ -n "$endpoint_name" ] ||
{ echo "endpoint-name.txt is missing or empty" >&2; false; } &&
gcloud beta ai endpoints create \
  --display-name="$endpoint_name" \
  --network=FULLY_QUALIFIED_NETWORK_NAME \
  --region=REGION \
  --project=PROJECT_ID
```

The `AutoML models and explainability` row of the table below is copied from the source and does not separate deployment from explainability. For Private endpoint, the private endpoints page says AutoML tabular models are supported, so don't rule them out on that cell alone; explainability there is unconfirmed (Notes).

The `Private endpoint` Cost (VPC links, a Private Service Connect item) and AutoML cells in the comparison table below conflict with other official statements; read Notes before estimating cost or choosing an endpoint.

## Options / Props

### Endpoint type comparison

|   | [Dedicated public endpoint (recommended)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/create-public-endpoint#create_a_dedicated_public_endpoint_recommended) | [Shared public endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/create-public-endpoint#create_a_shared_public_endpoint) | [Dedicated private endpoint using Private Service Connect (recommended)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect) | [Private endpoint](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints) |
|---|---|---|---|---|
| Purpose | Default networking experience. Enables submitting requests from public internet. | Default networking experience. Enables submitting requests from public internet. | Recommended for production enterprise applications. Improves network latency and security by making sure requests and responses are routed privately. | Recommended for production enterprise applications. Improves network latency and security by making sure requests and responses are routed privately. |
| Networking access | Public internet using dedicated networking plane | Public internet using shared networking plane | Private networking using Private Service Connect endpoint | Private networking using Private services access (VPC Network Peering) |
| VPC Service Controls | Not supported. Use a dedicated private endpoint instead. | Supported | Supported | Supported |
| Cost | [Vertex AI Inference](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices) | [Vertex AI Inference](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices) | [Vertex AI Inference](https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#prediction-prices) + [Private Service Connect endpoint](https://docs.cloud.google.com/vpc/network-pricing#vpc-pricing) | [Vertex AI Inference](https://docs.cloud.google.com/vpc/pricing#psa-pricing) + [Private services access](https://docs.cloud.google.com/vpc/network-pricing#vpc-pricing) (see: "Using a Private Service Connect endpoint (forwarding rule) to access a published service") |
| Network latency | Optimized | Unoptimized | Optimized | Optimized |
| Encryption in transit | TLS with CA-signed certificate | TLS with CA-signed certificate | Optional TLS with self-signed certificate | None |
| Inference timeout | Configurable up to 1 hour | 60 seconds | Configurable up to 1 hour | 60 seconds |
| Payload size limit | 10 MB | 1.5 MB | 10 MB | 10 MB |
| QPM quota | Unlimited | 30,000 | Unlimited | Unlimited |
| Protocol support | HTTP or gRPC | HTTP | HTTP or gRPC | HTTP |
| Streaming support | Yes (SSE) | No | Yes (SSE) | No |
| Traffic split | Yes | Yes | Yes | No |
| Request and response logging | Yes | Yes | Yes | No |
| Access logging | Yes | Yes | Yes | No |
| Tuned Gemini model deployment | No | Yes | No | No |
| AutoML models and explainability | No | Yes | No | No |
| Client libraries supported | [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk) | [Gemini Enterprise Agent Platform client libraries](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/client-libraries), [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk) | [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk) | [Agent Platform SDK for Python](https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk) |

## Notes

- Public endpoints are reachable over the public internet and need no private network infrastructure. A dedicated public endpoint is faster than a shared one, provides production isolation, larger payloads and longer timeouts; its traffic is isolated from other users'. Dedicated public endpoints are recommended as a best practice.
- Dedicated private endpoints using Private Service Connect provide a secure connection for private communication between on-premises and Google Cloud, and can control Google API traffic through Private Service Connect APIs; recommended as a best practice.
- Private endpoints use private services access over a VPC Network Peering connection.
- Dedicated online inference also supports the Chat Completions API.
- Source inconsistency: the comparison table has `AutoML models and explainability` as `No` for Private endpoint, while the private endpoints page says "Private endpoint supports AutoML tabular and custom trained models." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints). The row does not say whether its `No` refers to deploying AutoML models, to explainability, or to both, and the private endpoints page does not mention explainability. Both are kept as written. When choosing an endpoint: that page lists AutoML tabular support under "Deploying a model to a private endpoint." Whether explanations work on such a deployment, and whether other AutoML model types can be deployed there, are unconfirmed: neither page settles them.
- Source inconsistency: this page says "Tuned Gemini models can only be deployed to shared public endpoints." and the Private Service Connect page says "Tuned Gemini models can only be deployed to shared public endpoints, not Private Service Connect endpoints." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/private-service-connect, retrieved 2026-11-23), while the private endpoints page says "The Private Service Access endpoint does not support tuned foundation models. For a tuned foundation model, deploy it using a Private Service Connect endpoint." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints). The docs do not state whether "tuned foundation models" includes tuned Gemini models or how these statements relate. Both are kept as written.
- The comparison table is copied from the source, including its links. Source inconsistency: the Cost row's "Vertex AI Inference" links to Agent Platform pricing in the first three columns, but under `Private endpoint` to `vpc/pricing#psa-pricing` (the "Private services access" section); there, "Private services access" links to `vpc/network-pricing#vpc-pricing` and cites "Using a Private Service Connect endpoint (forwarding rule) to access a published service". Private Service Connect is a different access method from this column's "Private services access (VPC Network Peering)" (`Networking access` row). The source does not say which network charge applies.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/using-private-endpoints (same scope; this page has no code).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/choose-endpoint-type (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the `using-private-endpoints` page's `gcloud beta ai endpoints create` under "Create a private endpoint" has no `--project`, so it acts on the active gcloud configuration's project; the example names `--project=PROJECT_ID`. Display names are free text, so `--display-name` comes from `endpoint-name.txt` through a quoted variable, so spaces, apostrophes and `$(...)` in the name stay literal. Project, region, network and numeric IDs stay placeholders because their formats are restricted.

## Related

- [using-dedicated-endpoints.md](./using-dedicated-endpoints.md)
- [using-private-endpoints.md](./using-private-endpoints.md)
- [deploy-model-api.md](./deploy-model-api.md)

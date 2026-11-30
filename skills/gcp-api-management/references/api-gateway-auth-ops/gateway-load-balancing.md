---
source: https://docs.cloud.google.com/api-gateway/docs/gateway-load-balancing
---

# Load balancing for API Gateway

Preview. Integration of a Global external Application Load Balancer or Classic Application Load Balancer with API Gateway, through a serverless Network Endpoint Group (serverless NEG), lets your serverless backends use the features of Cloud Load Balancing.

## Signature / Usage

### Create a serverless NEG for a gateway

```bash
gcloud beta compute network-endpoint-groups create SERVERLESS_NEG_NAME \
  --region=REGION_ID \
  --network-endpoint-type=serverless \
  --serverless-deployment-platform=apigateway.googleapis.com \
  --serverless-deployment-resource=GATEWAY_ID
```

## Options / Props

### What you can do with the integration

| Capability |
|---|
| Host gateways with custom branded domains |
| Configure TLS for gateways using certificates issued by a preferred certificate authority |
| Create a common entry point for a gateway routing to multiple backends |
| Deploy gateways in multiple geographic regions for high availability without managing URLs for each region |
| Protect gateways with Cloud Armor |
| Improve gateway response time by leveraging Cloud CDN |

### Serverless NEG limitations with API Gateway

| Limitation |
|---|
| Serverless NEGs cannot have any Network Endpoints, such as IP addresses or ports, attached. |
| Serverless NEGs can only point to API Gateway instances residing in the same region where the NEG is created. |
| Serverless NEGs can only point to API Gateway instances created in the same project as the load balancer using the Serverless NEG backend. |
| API Gateway doesn't support Ingress control settings, so there is no way to disable access to your API Gateway using a service-generated gateway URL and ensure that all traffic is handled by the load balancer. |

### Backend service limitations

| Limitation |
|---|
| Serverless NEGs cannot be used with other types of NEGs in the same backend service (for example, a GKE cluster and an API Gateway instance cannot share a backend service). |
| All serverless NEGs in a backend service must use the same type of backend (API Gateway NEGs only with API Gateway NEGs). |
| A backend service may only contain one serverless NEG per region. |
| `balancingMode` cannot be specified. |
| The `healthCheck` field must be empty and cannot be specified. |
| Ports cannot be specified. |
| Only HTTP and HTTPS protocols are supported. |
| Values specified in `utilization` or `connection`-related fields are not supported. |

The `IAP`, `cdnPolicy`, and `securityPolicy` fields of the backend service are valid for serverless NEGs and can be used to set up Identity-Aware Proxy, Cloud CDN, and Cloud Armor with your API Gateway service.

## Notes

- Preview: the source marks this feature as subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- A serverless NEG backend for API Gateway can represent an API Gateway instance, or a group of gateways configured with the same API config. Each serverless NEG can contain a single API Gateway instance or use a URL mask to point to multiple gateways. NEGs in one backend service should represent functionally equivalent gateway deployments (for example the same API config deployed to each gateway in different regions). With several NEGs in a backend service, the load balancer balances traffic between them while minimizing request latency.
- Permissive: the source states there is no way to disable access through the service-generated gateway URL, so that URL stays reachable alongside the load balancer.
- This source page has no code of its own. Snippet taken from https://docs.cloud.google.com/api-gateway/docs/gateway-serverless-neg
- Distance line: Cloud Load Balancing, serverless NEGs, URL maps and certificates in general are covered by `gcp-load-balancing`; Cloud Armor by `gcp-security`; the `gcloud compute` commands by `gcp-compute`.
- Source: https://docs.cloud.google.com/api-gateway/docs/gateway-load-balancing (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [gateway-serverless-neg.md](./gateway-serverless-neg.md)
- [multi-region-deployment.md](./multi-region-deployment.md)

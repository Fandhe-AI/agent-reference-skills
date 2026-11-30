---
source: https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-overview
---

# Apigee Extension Processor overview

The Apigee Extension Processor lets you apply Apigee API management policies to Google Cloud products and services, or external services, exposed through a Cloud Load Balancing application load balancer. It is a traffic extension (a type of service extension) that makes callouts from the load balancer's data processing path to Apigee proxies. Applies to Apigee and Apigee hybrid pages; Apigee Edge is documented separately.

## Signature / Usage

### Dedicated environment for the Extension Processor

The Extension Processor needs an Apigee instance with a dedicated environment that has the property `apigee-service-extension-enabled` set to `true`. The environment-creation request from the quickstart:

```bash
curl -i -X POST -H  "Authorization: Bearer $TOKEN" \
    "https://apigee.googleapis.com/v1/organizations/$ORG_NAME/environments" -H "Content-Type:application/json" -d \
    '{
        "name": "ENV_NAME",
        "displayName": "ENV_NAME",
        "state": "ACTIVE",
        "deploymentType": "PROXY",
        "apiProxyType": "PROGRAMMABLE",
        "type": "COMPREHENSIVE",
        "properties":
        {"property": [
            {
            "name": "apigee-service-extension-enabled",
            "value": "true"
            }
          ]
        }
    }'
```

### Request flow

1. The client sends a request to the Application Load Balancer.
2. The load balancer reviews the traffic and calls out to the Service Extension.
3. The Service Extension implementation in the Apigee message processor applies the relevant policies and returns the request, with any modifications, to the load balancer.
4. The load balancer completes processing and forwards the request to the backend service; similar processing happens on the response path.

## Options / Props

### Required components

| Component | Detail |
|---|---|
| Application Load Balancer | Backend service configured with a Network Endpoint Group (NEG) covering all application backends. |
| Apigee instance | Dedicated environment for the Extension Processor with `apigee-service-extension-enabled` set to `true`. |
| Traffic extension | Configured to use a Private Service Connect endpoint to connect to the Apigee runtime plane. |
| Apigee API proxy | Runs in the special environment; **no-target** and **Server-sent event (SSE)-enabled** proxies are supported. |

### Limits

| Limit | Value |
|---|---|
| Traffic extensions per load balancer | 1 |
| Traffic extensions per project | 100 |
| Extension chains per project | 5 |
| Extensions per resource | 3 |
| Environments attached to the environment group used for the Extension Processor | 1 |
| API proxies deployed in the Extension Processor environment | 50 |

### Policies not supported with the Extension Processor

| Policy |
|---|
| Publish message |
| ExternalCallout |
| IntegrationCallout |
| ServiceCallout |
| SetIntegrationRequest |
| MessageLogging |
| GenerateJWT |

## Notes

- Applies to Apigee and Apigee hybrid pages; Apigee Edge is documented separately.
- Use cases: secure access with policies such as VerifyApiKey, OAuthV2, and VerifyJWS; Quota enforcement (for example 1 request per minute or 10,000 requests per month); Google access token or ID token injection with AssignMessage; native protocols such as gRPC bi-directional streaming, server-sent events (SSE), and HTTP/3. Benefits listed: Advanced API Security, monetization, distributed tracing, and API Analytics.
- The Extension Processor is applied at the load balancer level: all traffic through the load balancer is processed by the same proxy, with no base path or URL distinction. Traffic is subject to the same quotas as Cloud Load Balancing.
- Proxies deployed in the dedicated environment must all be of the same proxy type: all **standard** or all **extensible** API proxies; the two cannot be mixed.
- With SSE-enabled proxies, `PublishMessage` and `MessageLogging` are not supported within `EventFlows`.
- Pricing: besides Apigee Subscription or Pay-as-you-go costs, Service Extensions pricing, backend service pricing, and Private Service Connect charges may apply (see the pricing pages linked in the source; prices are not copied).
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-quickstart
- Distance line: the application load balancer, NEG, and Service Extensions are covered by `gcp-load-balancing`; Private Service Connect by `gcp-networking`; the APIM Operator for Kubernetes by `gcp-apigee-ops`.
- Suspected error left as written: the environment-creation body sets "\"state\": \"ACTIVE\"" — the Apigee API Discovery document (`GoogleCloudApigeeV1Environment.state`) says "Output only. State of the environment. Values other than ACTIVE means the resource is not ready to use."
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/service-extensions/extension-processor-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [extension-processor-quickstart.md](./extension-processor-quickstart.md)

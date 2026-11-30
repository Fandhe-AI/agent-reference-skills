---
source: https://docs.cloud.google.com/api-gateway/docs/gateway-serverless-neg
---

# Getting started with load balancing for API Gateway

Preview. This tutorial creates a Global external Application Load Balancer that routes requests to API Gateway through a serverless NEG, following the same steps used for other serverless products such as Cloud Run, Cloud Run functions and App Engine. A load balancer is not required for API Gateway to function; it lets the gateway use custom domains, Cloud Armor, load balancing across gateways in multiple locations and advanced traffic management.

## Signature / Usage

### Create the serverless NEG

```bash
gcloud beta compute network-endpoint-groups create SERVERLESS_NEG_NAME \
  --region=REGION_ID \
  --network-endpoint-type=serverless \
  --serverless-deployment-platform=apigateway.googleapis.com \
  --serverless-deployment-resource=GATEWAY_ID
```

### Create the backend service and add the NEG

```bash
gcloud compute backend-services create BACKEND_SERVICE_NAME --global
```

```bash
gcloud compute backend-services add-backend BACKEND_SERVICE_NAME \
  --global \
  --network-endpoint-group=SERVERLESS_NEG_NAME \
  --network-endpoint-group-region=REGION_ID
```

### Create the URL map

```bash
gcloud compute url-maps create URL_MAP_NAME \
  --default-service BACKEND_SERVICE_NAME
```

### Create the SSL certificate resource

Google-managed (requires a domain):

```bash
gcloud compute ssl-certificates create SSL_CERTIFICATE_NAME \
  --domains DOMAIN
```

Self-managed:

```bash
gcloud compute ssl-certificates create SSL_CERTIFICATE_NAME \
  --certificate CRT_FILE_PATH \
  --private-key KEY_FILE_PATH
```

### Create the target proxy and forwarding rule

```bash
gcloud compute target-https-proxies create TARGET_HTTPS_PROXY_NAME \
  --ssl-certificates=SSL_CERT_NAME \
  --url-map=URL_MAP_NAME
```

HTTP load balancer without an SSL certificate resource:

```bash
gcloud compute target-http-proxies create TARGET_HTTP_PROXY_NAME \
      --url-map=URL_MAP_NAME
```

```bash
gcloud compute forwarding-rules create HTTPS_FORWARDING_RULE_NAME \
  --target-https-proxy=TARGET_HTTPS_PROXY_NAME \
  --global \
  --ports=443
```

Example:

```bash
gcloud compute forwarding-rules create my-fw \
  --target-https-proxy=api-gateway-https-proxy \
  --global \
  --ports=443
```

### Find the IP address and test

```bash
gcloud compute forwarding-rules list
```

```bash
curl https://HOST_URL/hello/
```

```bash
curl https://HOST_URL
```

### Clean up (delete the serverless NEG last)

```bash
gcloud compute forwarding-rules delete HTTPS_FORWARDING_RULE_NAME --global
```

```bash
gcloud compute network-endpoint-groups delete SERVERLESS_NEG_NAME --region=REGION
```

## Options / Props

### Permissions

The tutorial requires a project owner or editor role, or the following Compute Engine IAM roles:

| Task | Required Role |
|---|---|
| Create load balancer and networking components | Network Admin |
| Create and modify NEGs | Compute Instance Admin |
| Create and modify SSL certificates | Security Admin |

### Placeholders

| Name | Description |
|---|---|
| `SERVERLESS_NEG_NAME` | Name of the serverless NEG to create. |
| `GATEWAY_ID` | Name of the gateway. |
| `REGION_ID` | Deployment region for the serverless NEG; should match the gateway region. |
| `BACKEND_SERVICE_NAME` | Name of your backend service. |
| `URL_MAP_NAME` | Name of the URL map to create. |
| `TARGET_HTTPS_PROXY_NAME` | Name of the target HTTP(S) proxy to create. |
| `SSL_CERT_NAME` | Optional: name of the SSL cert created. |
| `HTTPS_FORWARDING_RULE_NAME` | Name of the forwarding rule to create. |

## Notes

- Preview: the source marks this feature as subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support.
- Gateways with an `effectiveStreamingMode` of `EFFECTIVE_STREAMING_MODE_ENABLED` are not compatible with HTTP(S) Load Balancing for API Gateway or Serverless NEGs during the Public Preview. If you require load balancing or custom domains using Serverless NEGs, create a standard gateway instead.
- Prerequisites: update components with `gcloud components update`; follow the API Gateway quickstart to deploy a Cloud Run service and create a gateway pointing to it (any backend API Gateway supports works); configure permissions; add an SSL certificate resource.
- Google-managed certificates are recommended; they need a domain and a DNS A record pointing to the load balancer's IP address. A self-signed certificate can be used for testing only. Warning in the source: don't use a self-signed certificate for production purposes.
- Permissive: the source allows a project owner or editor role as an alternative to the three Compute Engine roles above.
- DNS: update your domain's DNS A or AAAA record to the load balancer IP address; propagation may take as little as several seconds or as long as several hours. Allocating and using a static IP address is recommended with DNS.
- HTTP variant: subsequent commands for HTTP proxies use the `--target-http-proxy` flag and your `TARGET_HTTP_PROXY_NAME` in place of the HTTP(S) counterparts.
- Source inconsistency: the cleanup step `gcloud compute target-https-proxies delete` uses the placeholder `TARGET_HTTP_PROXY_NAME`, while the proxy was created as `TARGET_HTTPS_PROXY_NAME`.
- Destructive: the clean-up deletes the load balancer resources. The source's cleanup order is: forwarding rules, global external IP addresses (`gcloud compute addresses delete IP_ADDRESSES --global`), the target proxy (`gcloud compute target-https-proxies delete TARGET_HTTP_PROXY_NAME`), the URL map (`gcloud compute url-maps delete URL_MAP_NAME`), the backend services (`gcloud compute backend-services delete BACKEND_SERVICE_NAME --global`), optionally the SSL certificate (`gcloud compute ssl-certificates delete SSL_CERTIFICATE_NAME`), then the serverless NEG; only the first and last commands are shown above. The source also shows `gcloud projects delete PROJECT_ID` and warns that everything in the project is deleted and custom project IDs are lost (to preserve URLs that use the project ID, delete selected resources instead). Try the whole tutorial in a disposable project first. The project deletion command is omitted from the code above.
- The source also shows worked examples of every command (for example `api-gateway-serverless-neg`, `api-gateway-backend-service`, `api-gateway-url-map`, `api-gateway-https-proxy`, `api-gateway-http-proxy`), the host rule and path matcher examples (`gcloud compute url-maps add-path-matcher`, `add-host-rule`), `gcloud components update`, and the Console steps; they are omitted.
- The `gcloud beta compute network-endpoint-groups create` command is in the `beta` track in the source. Flags checked against the gcloud 593.0.0 help for `gcloud beta compute network-endpoint-groups create`, `gcloud compute backend-services create`, `gcloud compute backend-services add-backend`, `gcloud compute url-maps create`, `gcloud compute ssl-certificates create`, `gcloud compute target-https-proxies create`, `gcloud compute target-http-proxies create`, `gcloud compute forwarding-rules create`, `gcloud compute forwarding-rules list`, `gcloud compute forwarding-rules delete` and `gcloud compute network-endpoint-groups delete`.
- Distance line: Cloud Load Balancing, certificates and DNS are covered by `gcp-load-balancing`, `gcp-security` (Certificate Manager) and `gcp-networking`; `gcloud compute` commands by `gcp-compute`.
- Source: https://docs.cloud.google.com/api-gateway/docs/gateway-serverless-neg (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [gateway-load-balancing.md](./gateway-load-balancing.md)
- [multi-region-deployment.md](./multi-region-deployment.md)

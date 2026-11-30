---
source: https://docs.cloud.google.com/api-gateway/docs/multi-region-deployment
---

# Creating multi-region deployments for API Gateway

Preview. This tutorial configures an HTTP(S) load balancer with serverless NEGs so that one non-regional URL serves requests from the closest API Gateway deployment, with cross-region routing for availability and lower latency. Deploy a gateway in two regions, for example `my-gateway-eu` in a region in Europe and `my-gateway-us` in a region in the US.

## Signature / Usage

### Create a serverless NEG for each gateway

```bash
gcloud beta compute network-endpoint-groups create SERVERLESS_NEG_NAME \
  --region=REGION_ID \
  --network-endpoint-type=serverless \
  --serverless-deployment-platform=apigateway.googleapis.com \
  --serverless-deployment-resource=GATEWAY_ID
```

```bash
gcloud beta compute network-endpoint-groups create api-gateway-serverless-neg-eu \
  --region=europe-west1 \
  --network-endpoint-type=serverless \
  --serverless-deployment-platform=apigateway.googleapis.com \
  --serverless-deployment-resource=my-gateway-eu
```

Repeat for the second gateway, for example `api-gateway-serverless-neg-us` for `my-gateway-us` in the `us-central1` region.

### Create the backend service and add the NEGs

Adapted (not in the official docs): removed the trailing `\ ` (backslash followed by a space, nothing after it) after `--global`; the stray space breaks the line continuation.

```bash
gcloud compute backend-services create BACKEND_SERVICE_NAME \
  --global
```

Adapted (not in the official docs): the source writes `--global \ ` (backslash followed by a space) on the second line; changed to `--global \` so the continuation works.

```bash
gcloud compute backend-services add-backend BACKEND_SERVICE_NAME \
  --global \
  --network-endpoint-group=SERVERLESS_NEG_NAME \
  --network-endpoint-group-region=REGION_ID
```

```bash
gcloud compute backend-services add-backend api-gateway-backend-service \
  --global \
  --network-endpoint-group=api-gateway-serverless-neg-eu \
  --network-endpoint-group-region=europe-west1
```

### Create the URL map

```bash
gcloud compute url-maps create URL_MAP_NAME \
  --default-service BACKEND_SERVICE_NAME
```

### Create the SSL certificate

Adapted (not in the official docs): added the missing `\` after the certificate name so `--domains` continues the command.

```bash
gcloud compute ssl-certificates create SSL_CERTIFICATE_NAME \
  --domains DOMAIN
```

```bash
gcloud compute ssl-certificates create SSL_CERTIFICATE_NAME \
  --certificate CRT_FILE_PATH \
  --private-key KEY_FILE_PATH
```

### Create the target proxy and forwarding rule

Adapted (not in the official docs): the source command is `gcloud compute target-http-proxies create` with `--ssl-certificates` and no `\` before `--url-map`, while the forwarding rule below uses `--target-https-proxy` and the example proxy is named `api-gateway-https-proxy`; changed to `target-https-proxies`, added the `\`, and used `TARGET_HTTPS_PROXY_NAME`.

```bash
gcloud compute target-https-proxies create TARGET_HTTPS_PROXY_NAME \
  --ssl-certificates=SSL_CERT_NAME \
  --url-map=URL_MAP_NAME
```

```bash
gcloud compute forwarding-rules create HTTPS_FORWARDING_RULE_NAME \
  --target-https-proxy=TARGET_HTTPS_PROXY_NAME \
  --global \
  --ports=443
```

```bash
gcloud compute forwarding-rules create my-fw \
  --target-https-proxy=api-gateway-https-proxy \
  --global \
  --ports=443
```

### Find the load balancer IP address

```bash
gcloud compute forwarding-rules list
```

## Options / Props

### Permissions

A project owner or editor role, or the following Compute Engine IAM roles:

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
| `SSL_CERT_NAME` | Optional: name of the SSL cert created. |
| `HTTPS_FORWARDING_RULE_NAME` | Name of the rule to create. |

## Notes

- Preview: the source marks this feature as subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support.
- You can't configure multi-region deployments for gateways with an `effectiveStreamingMode` of `EFFECTIVE_STREAMING_MODE_ENABLED` using this method, because they are incompatible with HTTP(S) Load Balancing for API Gateway and Serverless NEGs during Public Preview.
- Prerequisite: complete the API Gateway quickstart (Cloud Run service and a gateway pointing to it), deployed to two regions.
- Considerations in the source: API Gateway does not support health checks, so if a gateway or its backend returns errors in one region while the API Gateway infrastructure there is available and has capacity, the load balancer won't direct traffic to other regions. Combining different regions in a single forwarding rule requires Premium Tier pricing (see Network Service Tiers pricing).
- Best practice in the source: with multi-region serving, use a globally replicated managed data storage solution such as Cloud Spanner so data is managed globally.
- Google-managed certificates are recommended (they need a domain and a DNS A record pointing to the load balancer IP address). A self-signed certificate is for testing only; the source warns not to use it for production. Without an SSL certificate resource you can set up an HTTP load balancer instead.
- Permissive: the source allows a project owner or editor role as an alternative to the three Compute Engine roles above.
- DNS: update the domain's A or AAAA record to the load balancer IP address; propagation may take as little as several seconds or as long as several hours; a static IP address is recommended with DNS.
- Costly resources: the load balancer, forwarding rules and two gateway deployments are billable; try this in a disposable project first.
- Corrected from the official docs: the source command `gcloud compute backend-services create BACKEND_SERVICE_NAME \ ` (backslash then space, nothing after) and `--global \ ` in `add-backend`; `gcloud compute ssl-certificates create SSL_CERTIFICATE_NAME` followed by `--domains DOMAIN` without a continuation; and `gcloud compute target-http-proxies create TARGET_HTTP_PROXY_NAME \ --ssl-certificates=SSL_CERT_NAME` followed by `--url-map=URL_MAP_NAME` without a continuation. The sibling tutorial (gateway-serverless-neg) uses `target-https-proxies` with the same flags.
- The `gcloud beta compute ...` command is in the `beta` track in the source. Flags checked against the gcloud 593.0.0 help for `gcloud beta compute network-endpoint-groups create`, `gcloud compute backend-services create`, `gcloud compute backend-services add-backend`, `gcloud compute url-maps create`, `gcloud compute ssl-certificates create`, `gcloud compute target-https-proxies create`, `gcloud compute forwarding-rules create` and `gcloud compute forwarding-rules list`.
- The source also shows the host rule and path matcher examples (`gcloud compute url-maps add-path-matcher`, `add-host-rule`), the example name for the URL map, SSL certificate resource steps in prose, and figures; they are omitted. The DNS test line in the source is a malformed inline snippet and is not reproduced.
- Distance line: Cloud Load Balancing, certificates and Network Service Tiers are covered by `gcp-load-balancing` and `gcp-networking`; Cloud Spanner by `gcp-databases-relational`; `gcloud compute` commands by `gcp-compute`.
- Source: https://docs.cloud.google.com/api-gateway/docs/multi-region-deployment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [gateway-load-balancing.md](./gateway-load-balancing.md)
- [gateway-serverless-neg.md](./gateway-serverless-neg.md)

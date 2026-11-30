---
source: https://docs.cloud.google.com/api-gateway/docs/using-custom-domains
---

# Use a custom domain with API Gateway

Preview. A custom domain for a gateway is implemented by configuring HTTP(S) Load Balancing for API Gateway (Preview), then pointing the domain's DNS records at the load balancer.

## Signature / Usage

Find the IP address of the global forwarding rule:

```bash
gcloud compute forwarding-rules list
```

Then update the domain's DNS A or AAAA record to point to that IP address so traffic to the existing custom domain URL goes through the load balancer.

## Options / Props

| Item | Detail |
|---|---|
| Launch stage | Preview: subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support |
| Prerequisite | HTTP(S) Load Balancing for API Gateway (Preview) configured for the gateway |
| DNS record | A or AAAA record of the custom domain (for example `my-app-domain`) pointing to the load balancer's IP address(es) |
| DNS propagation | "as little as several seconds or as long as several hours" |
| Incompatibility | Gateways with `effectiveStreamingMode` of `EFFECTIVE_STREAMING_MODE_ENABLED` are incompatible with HTTP(S) Load Balancing for API Gateway and Serverless NEGs during Public Preview, so custom domains cannot be used with them this way |

## Notes

- Source: https://docs.cloud.google.com/api-gateway/docs/using-custom-domains (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The same DNS steps are required when using an HTTP(S) load balancer with a Google-managed certificate (which requires a domain). The source recommends allocating and using a static IP address with DNS. The exact instructions depend on your DNS provider.
- Cloud Load Balancing and serverless NEG setup is covered by `gcp-load-balancing`; Cloud DNS by `gcp-networking`; `gcloud compute` commands by `gcp-compute`.
- The default `gateway.dev` endpoint and Google-managed certificate are described on the deployment model page.
- gcloud 593.0.0: `gcloud compute forwarding-rules list` belongs to the `compute` group, not `api-gateway`.

## Related

- [deployment-model.md](./deployment-model.md)
- [deploying-api.md](./deploying-api.md)

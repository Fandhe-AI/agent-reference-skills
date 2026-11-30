---
source: https://docs.cloud.google.com/api-gateway/docs/deployment-model
---

# API Gateway deployment model

An API on API Gateway consists of API configs (immutable, created from an API definition) and gateways (Envoy-based proxies that host one deployed API config and expose the `gateway.dev` URL).

## Signature / Usage

### Gateway URL form

```text
https://GATEWAY_ID-HASH.REGION_CODE.gateway.dev
```

`GATEWAY_ID` is the gateway name, `HASH` the unique hash generated at deployment, `REGION_CODE` the code for the Cloud location. Example from the source:

```text
my-gateway-a12bcd345e67f89g0h.uc.gateway.dev
```

### Multi-region endpoints

Each API config deployed to a gateway for the same API has its own URL:

```text
https://my-gateway1-a12bcd345e67f89g0h.uc.gateway.dev
https://my-gateway2-b12cde345f67g89h0i.en.gateway.dev
https://my-gateway3-c12bde345g67h89i0j.uw.gateway.dev
```

A load balancer using HTTP(S) Load Balancing for API Gateway (Preview) forwards requests to the appropriate region.

## Options / Props

### Supported regions

| Region |
|---|
| `asia-northeast1` |
| `australia-southeast1` |
| `europe-west1` |
| `europe-west2` |
| `us-east1` |
| `us-east4` |
| `us-central1` |
| `us-west2` |
| `us-west3` |
| `us-west4` |

### Gateway rules

| Rule | Detail |
|---|---|
| Region | A gateway is deployed to one Google Cloud region |
| API config required | A gateway must host an API config; no empty gateways. You can update a gateway to replace one API config with another |
| One API config | A gateway hosts only a single API config |
| Per-gateway management | Start / stop / delete the gateway; view logs, metrics and trace information |
| API config immutability | Each upload of an API definition creates a new API config; an API config cannot later be modified |

### Service account permissions for API configs

| Requirement | Detail |
|---|---|
| `iam.serviceAccounts.actAs` | Included in the Service Account User role |
| Backend access | Cloud Function backend: **Cloud Functions Invoker**; Cloud Run backend: **Cloud Run Invoker** |

## Notes

- Source: https://docs.cloud.google.com/api-gateway/docs/deployment-model (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Model routing: "Gateways that use model routing can instead get a hostname in a second `gateway.dev` format, for example `https://my-gateway-123456789012.us-central1.gateway.dev`. Gateways created earlier keep their existing hostname, which for model routing is a `run.app` hostname." (details are in the source's "Configure model routing" page, not in this category).
- An API config deployed on a gateway executes with the permissions of the service account used to create it. The source recommends a separate service account with only the roles necessary to access the backend.
- Scale to zero: when there is no traffic all gateway instances are deleted; new instances are created on demand. Controlled automatically; no configuration required.
- Each gateway has an integrated load balancer; no separate load balancer is required per gateway. A load balancer is required to deploy the same API on gateways in different regions.
- SSL: Google creates and manages the certificate on the integrated load balancer for `gateway.dev`; no certificate upload is needed.
- Custom domains are available only together with HTTP(S) Load Balancing for API Gateway, which the source marks Preview. See the custom domain page.
- Multi-region: deploy the backend service to each region first; each API config is region-specific because it must reference the backend in that region.
- Zero-downtime update model: during deployment some requests might still be handled by the previous API config. For multiple regions and gateways, redeploy the updated API config in each region separately.
- Environments example in the source: separate `dev`, `stage` and `prod` API configs deployed to separate gateways within one API, each with its own URL.
- Load balancing and Cloud Armor are covered by `gcp-load-balancing` and `gcp-security`; this page does not copy them.

## Related

- [using-custom-domains.md](./using-custom-domains.md)
- [deploying-api.md](./deploying-api.md)
- [creating-api-config.md](./creating-api-config.md)
- [configure-dev-env.md](./configure-dev-env.md)

---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/environments-overview
---

# Environments and environment groups overview

An environment is the software context, within an organization, where you create and deploy API proxies; an environment group (envgroup in the Apigee API) defines hostnames and routes requests to its environments. An environment must be in at least one group before its proxies can be called. Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.

## Signature / Usage

### Routing and base paths

A request to a deployed proxy is made of a hostname, a base path, and an API resource. Hostnames are defined on the environment group; base paths and resources are defined on the API proxy.

```text
https://www.example.com/shopping/cart/addItem
        |_____________| |___________| |_____|
               |             |           |
            hostname      basepath     resource
```

### Routing example

- `prod-group` contains `catalog-prod`, `cart-prod`, and `pymnt-prod`, and has the hostnames `catalog.example.com` and `payment.example.com`.
- The `catalog` proxy (base path `/catalog`) is on `catalog-prod`, `cart` (`/catalog/cart`) on `cart-prod`, and `payment` (`/payment`) on `pymnt-prod`.
- Resulting endpoints: `catalog.example.com/catalog` routes to `catalog` in `catalog-prod`; `catalog.example.com/catalog/cart` to `cart` in `cart-prod`; `payment.example.com/payment` to `payment` in `pymnt-prod`.

### Shared environments

An environment can belong to several groups, so a proxy gets one address per group. Example: `shared-env` is in `partner-1` (host alias `api.partner-1.com`) and `partner-2` (`api.partner-2.com`); proxy `foo` with base path `/foo` is reachable at `api.partner-1.com/foo` and `api.partner-2.com/foo`. For Apigee hybrid this can use mTLS with a different certificate per partner.

### Common structures

- One environment group with one environment: the simplest structure (evaluation, or no production proxies yet).
- Multiple environments in one group, for example `prod-group` with `cart-prod`, `catalog-prod`, `payment-prod` and the hostname `example.com`; hostnames route to any environment in the group.
- Restricting routing to one environment: create another group containing only that environment, for example `catalog-prod-group` with `catalog.example.com` routing only to `catalog-prod`.

### Forward proxying

Apigee can forward traffic to a specified URI, configured at the environment level. Incoming requests are processed by included policies and then forwarded using HTTP to the new URI. Changes apply immediately to new requests only; in-flight requests complete with the previous setting.

## Options / Props

### Deployment types in an environment

| Type | Description |
|---|---|
| Proxy | Develop and test API proxies in development environments, then deploy to integration test and production environments. |
| Archive | Develop and test programmable API proxies using Apigee in VS Code. |

### Actions prevented when Archive deployment is enabled

| Action | Detail |
|---|---|
| Apigee UI | You cannot view, confirm the status of, or manage Archive deployments, or use the Debug UI. Workaround: gcloud or the API to list Archive deployments, and the Debug API. |
| Resource files and target servers | You cannot create, update, or delete them using the Apigee UI, API, or gcloud. |
| Service accounts | Google Authentication using Service Accounts is not supported. |
| Failure | A prevented action fails with `FAILED_PRECONDITION`. KVMs and TLS keystores remain manageable. |

### Proxy deployment units (PDUs)

| Item | Rule |
|---|---|
| Definition | One API proxy or shared flow revision deployment, per environment, per instance (region). |
| Total PDUs | `Total PDUs = Σ (Deployed Revisions in Envn × Instances for Envn)`, summed over all environments; for equal instance counts, `PDUs = (Deployed Revisions) × (Environments) × (Instances)`. |
| Apigee hybrid | Each Kubernetes cluster where you configure an environment counts as an instance (region). |
| Types | Standard proxy, Extensible proxy, and Shared flow deployment units. |

| Scenario | Proxies | Environments | Instances (Regions) | Total PDUs |
|---|---|---|---|---|
| Single region, small-scale deployment | 1 | 1 | 1 | 1 |
| Multi-region high availability, same proxy in two regions | 1 | 1 (attached to 2 instances) | 2 | 2 |
| Multi-environment, same proxy in Dev and Test | 1 | 2 (Dev, Test) | 1 | 2 |
| Enterprise scale (Prod and Staging attached to all 3 instances: US, EU, Asia) | 5 | 2 (Prod, Staging) | 3 | 30 |

### Forward proxying feature support

| Feature or policy | Supported |
|---|---|
| Target Endpoints | Yes |
| HTTP Health Check | Yes |
| Service Callouts | Yes |
| HTTP calls via JavaScript | Yes |
| Integration targets | Yes |
| Proxy chaining, via local loopbacks | No |
| Publishing messages | No |
| Cloud Logging | No |
| Communication with Synchronizer | No |
| Message logging via Syslog | No |

### Key points

| Element | Rules |
|---|---|
| Organizations | Can contain multiple environment groups; must have at least one |
| Environments | Must be in at least one group; can be in more than one; share hostnames with all other environments in the group; can forward traffic to a specified URI |
| Environment types | Determine the available functionality and the pricing |
| Environment groups | Can have multiple hostnames; contain one or more environments; hostnames must be unique to that group |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/environments-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Environment types: for Pay-as-you-go you select Base, Intermediate, or Comprehensive when you create an environment (features and cost depend on the type); for Subscription plans the type is always Apigee Comprehensive.
- Apigee does not currently support Basic Authentication with forward proxying, except in Apigee Hybrid. GoogleToken via an external audience is not supported with forward proxying.
- Hostnames on an environment group must be unique across all environment groups in an organization, do not support wildcards, and base paths must be unique within an environment group. The environment and group names do not affect the API endpoint URL.
- Apigee recommends no more than 3,000 API proxy basepaths per Apigee environment or environment group; exceeding it can increase latency for all new and existing deployments. Each deployment can change routing for every group the environment is attached to (new base paths may capture traffic, removed ones may reroute it to another proxy, possibly in another environment of the same group).
- Apigee Hybrid: every environment group created with an attached environment must be included in all override files where the environment is used.
- Source inconsistency: the source says "Base paths must be unique within an environment group (no two proxies can have the same base path within an environment group)"; the environment groups page (https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/environmentgroups-working-with, retrieved 2026-11-30) says "Base paths must be unique within a host (no two proxies can have the same base path within a host)". See [environment-groups.md](./environment-groups.md).
- Source inconsistency: for environments with Archive deployment the source says "At this time, Google Authentication using Service Accounts is not supported."; the VS Code deploy page (https://docs.cloud.google.com/apigee/docs/api-platform/local-development/vscode/deploy-environment, retrieved 2026-11-30) says "When editing the `deployments.json` file, you can associate the API proxy or shared flow with a Google Cloud service account." See [deploy-environment.md](../apigee-local-dev-vscode/deploy-environment.md).
- Organization scope: KVM data can be available at organization level; analytics data is partitioned by organization, environment, and eventually environment group.
- Environment limits (proxies, shared flows, other resources) vary by organization type (Subscription, Pay-as-you-go, Apigee hybrid); see the Limits documentation. Deployments quota limits how many deployment units you can use at a time; see your Pay-as-you-go or Subscription 2024 entitlements.

## Related

- [environment-groups.md](./environment-groups.md)
- [organization-structure.md](./organization-structure.md)
- [api-development-lifecycle.md](./api-development-lifecycle.md)

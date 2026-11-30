---
source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/what-api-product
---

# What is an API product?

An API product bundles one or more operations (an API proxy plus resource paths, optionally limited by HTTP methods and quota) and is the central mechanism for access control: API keys are provisioned for API products, not for APIs themselves. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Set a quota on an API product

Quota limits on a product are a default limit that Quota policies can reference; they are not enforced by themselves.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/products/create (gcloud 593.0.0 help)

```bash
gcloud apigee products create kitchen-sink --environments=prod \
  --all-proxies --public-access --quota=50 --quota-interval=30 \
  --quota-unit=minute --format=json
```

## Options / Props

### Operation attributes

| Attribute | Required? | Description |
|---|---|---|
| API proxy | Required | Each operation group must specify an API proxy. Only one proxy is allowed per operation group. |
| Remote Service | Depends | Required only if you install and plan to use Apigee Adapter for Envoy. |
| Resource path | Required | One or more resource paths; restricts access to specific resources on an API proxy (the part of the request URL after the proxy basepath). |
| HTTP method | Optional | If you specify `GET` and `POST`, only those requests can access the proxy for the resource path. If no method is specified, all methods are allowed. |
| Quota | Optional | Takes precedence over an API product-level quota, if specified. |
| Custom attributes | Optional | For metrics, monitoring or extra information; exist in addition to product-level custom attributes and are available at runtime as flow variables with the prefix `apiproduct.operation.attributes`. |

### Access levels

| Access Level | Description |
|---|---|
| `Public` | API products available to all developers. You can add them to integrated or Drupal-based developer portals. |
| `Private` or `Internal only` | API products designed for private or internal use. There is no functional difference between the two levels; choose the label that best describes the audience. For the integrated portal you can add them and make them available to app developers as required. For Drupal 10 portals you can configure access to them on the portal. For Drupal 7 portals you cannot add them to the portal; add them manually to a registered app from the Apigee UI or API. If the app developer disables access to such a product, it is removed from the app and must be re-added manually by the portal administrator. |

### Common pricing-level patterns from the source

| Criterion | Examples |
|---|---|
| Number of requests | Premium: unlimited per day; Basic: up to 1000 per day; Free: up to 100 per day |
| Level of access | Premium: read, write, update and delete; Basic: read and update; Free: read-only |
| Combination | Extra Premium: read and write unlimited; Premium: read and write up to 1000 per day; Basic: read and write up to 100 per day; Free: read up to 1000 per day, or read-only up to 100 per day |

## Notes

- Apigee recommends a one-to-one relationship between your OpenAPI Specifications, API proxies, and API products.
- Pay-as-you-go only: API products must include either extensible proxies built with flow hooks, or extensible policies such as the VerifyAPIKey policy or OAuthv2 policy.
- Apps with multiple credentials are not supported by the integrated portal.
- API key enforcement does not happen automatically. The proxy must include a VerifyAPIKey policy or a `VerifyAccessToken` operation (OAuthv2 policy) in the appropriate flow; if you do not include a credential enforcement policy, any caller can invoke your APIs.
- Credential verification steps: get the credentials (for OAuth, verify the token is not expired and look up the consumer key); retrieve the API products associated with the consumer key; confirm the proxy is in the product, the resource path is enabled and the HTTP verb is allowed; verify the quota has not been exceeded; verify the consumer key is not expired or revoked, the app is not revoked and the developer is active. Apigee generates consumer keys; publishers must enforce key checking in proxies.
- Key approval: by default all requests for a key to access an API product are automatically approved; alternatively configure the product for manual key approval.
- Quotas: you can specify a quota for all proxies in the product or operation-level quotas; an operation quota takes precedence. A Quota policy applies a uniform setting across all proxies in a product, and changes to the product quota at runtime are picked up by Quota policies automatically.
- OAuth scopes are defined as a comma-separated list that must be present in access tokens associated with the product.
- The `gcloud` example is a quota of 50 calls per half-hour; try it in a disposable project first (it makes the product public).
- Scope of `--all-proxies`: the gcloud 593.0.0 help for `gcloud apigee products create` says "Expose all available API proxies and their resources.", so the product is not limited to particular API proxies. To limit the product, the help offers `--apis` ("Only those API proxies will be accessible through the new API product.") and `--resources` in place of `--all-proxies`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/what-api-product (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/products/create (gcloud 593.0.0 help; the source page has no code of its own).

## Related

- [create-api-products.md](./create-api-products.md)
- [creating-apps-surface-your-api.md](./creating-apps-surface-your-api.md)
- [publishing-overview.md](./publishing-overview.md)

---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/organization-structure
---

# Apigee organization structure

An Apigee organization is the top-level container: it holds all your API proxies and related resources, maps to exactly one Google Cloud project, and cannot be renamed once created. This page describes organization types, the organizational model (environments, API products, developers, apps, users), and the billed entitlements. Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.

## Signature / Usage

### Organization name in the Cloud console URL

```text
https://console.cloud.google.com/apigee/overview?project=ORG_ID
```

### Organization ID in the REST path

The organization identifier is a required part of the path of every Apigee API call. This request lists all API proxies in an organization:

```bash
curl https://apigee.googleapis.com/v1/organizations/ORG_ID/apis
```

### Practical points

- An Apigee organization is distinct from and subsidiary to a Google Cloud organization; the Apigee organization and its Google Cloud project share a name. Not every Google Cloud project has an Apigee organization.
- You can be authorized in other organizations as a user or administrator and switch between them in the Cloud console.
- Evaluation organization lifespan: Day 0 create; Day 30 Google emails a warning of the upcoming expiration; Day 60 Google deletes the evaluation organization.
- App credentials: with API key verification the client passes an API key with every request; with OAuth token verification the client first obtains a token. Apps can access one or several API products with the same key or credential. You can revoke a key, or revoke a developer (all credentials of that developer's apps become inoperable); revocation is reversible. You can set an expiry when the credential is created.

## Options / Props

### Organization types

| Type | Description |
|---|---|
| Paid | A permanent organization with full scalability, also known as a production organization; includes organizations created under a Subscription or a Pay-as-you-go pricing model. |
| Evaluation | A temporary, self-service organization for testing (eval org); time-limited and without the scalability and flexibility of production organizations. |

### Components of the organizational model

| Component | Description |
|---|---|
| Organization | Belongs to exactly one Google Cloud project, and a project can contain at most one organization. Contains environments, API proxies, API products, API packages, apps, and users. Account holders are not limited to one organization. |
| Environments and environment groups | An environment is an isolated software environment where you deploy API proxies; an environment group is a group of environments with one or more hostnames used to call deployed proxies. |
| API proxy | An interface between incoming requests and backend services; holds the instructions and policies Apigee executes for requests and responses. |
| API product | An entity for publishing APIs to the developer portal for external developers. Presents an interface for accessing one or more published APIs (may be described with an OpenAPI specification) and can carry arbitrary metadata such as a service plan (access limits, security requirements, monitoring and analytics). Apigee collects analytics data on API products. |
| API provider | The person or entity that creates and manages API proxies and products. |
| App Developer | Builds apps that consume the APIs published as API products. Developers cannot create APIs or perform other actions in the organization, and must be registered before they can register an app and receive credentials. You can add them in the UI, through a developer portal, or with the Apigee API. |
| Apigee App (or App) | A client app registration that gives the developer the API key, key/secret pair, or other credentials used when calling your APIs; lets Apigee monitor the app and its use of APIs. |

### Subscription entitlements

| Metered item | Entitlement |
|---|---|
| Organizations | Apigee can be enabled on any Google Cloud project, creating an organization; you can create as many as you like and no entitlement is required. |
| Environments | Expressed in units; an environment counts when it is attached to an organization. Each region an environment is mapped to consumes one unit (two regions consume two). Total entitlement is the Subscription tier plus Environment Packs. Google enforces it: exceeding it returns an error when you create an environment. See Limits for the maximum environments in a single organization. |
| API calls | Every API call processed is counted. Total entitlement is the Subscription tier plus Call Packs. Not enforced: Apigee continues to serve calls and bills usage over the entitlement. |
| Proxy Deployments | Every deployed API proxy is counted. Total entitlement is the Subscription tier plus Proxy Deployment Packs. Not enforced: Apigee continues to allow new deployments and bills usage over the entitlement. |

### Pay-as-you-go entitlements

| Metered item | Entitlement |
|---|---|
| Organizations | No charge to create an Apigee organization; you can create as many as you like. |
| Environments | Billed for environments attached to an organization; up to 85 environments in a single organization. Multi-region environments are billed for each region. |
| API calls | Billed per call processed; there is no limit and Apigee auto-scales. |
| Proxy Deployments | Billed for the number of deployed API proxies in your environments. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/organization-structure (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source says the metered items for billing (Subscription and Pay-as-you-go) are environments, API calls, and proxy deployments, and that Subscription plans pre-pay entitlements for discounts at higher volumes. Prices are not copied; see the Subscription and Pay-as-you-go entitlement pages and Apigee pricing.
- Evaluation organizations are deleted at Day 60; see the eval organization page in this category.
- The source video was recorded with a previous version of the Apigee UI; the concepts remain valid. The source also shows Console navigation and the Google Cloud hierarchy diagram.
- `gcp-foundation` covers Google Cloud organizations, projects, and IAM in general; `gcp-apigee-ops` covers user and role administration.

## Related

- [eval-organizations.md](./eval-organizations.md)
- [environments-overview.md](./environments-overview.md)
- [basic-concepts.md](./basic-concepts.md)

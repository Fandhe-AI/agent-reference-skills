---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/api-development-lifecycle
---

# API development lifecycle

Summary of the Apigee API development lifecycle: developing proxies in the cloud or locally with Apigee in VS Code, deploying to environments, adding policies, and promoting a revision to production. Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately.

## Signature / Usage

### Deploy a revision to another environment (promotion)

```bash
gcloud apigee apis deploy 1 --api=PROXY_NAME --environment=release
```

### Developing API proxies

- Cloud development: use the proxy editing and debugging tools; Apigee saves iterations of your configuration as revisions. When you deploy you choose a revision, typically the most recent, and can revert to a previous one.
- Local development using Apigee in VS Code: develop and verify with unit and manual testing, then deploy the configuration as an archive to Apigee environments.

### Promoting to production

- You choose where to deploy an API. You can iterate on multiple revisions in a local or test environment while a revision stays live in production, then deploy the new revision to production, overwriting the existing revision there.
- The Apigee API lets you script deployment and promotion between environments as part of your software development lifecycle.
- Environments segregate data and resources: caches in `test` and `production` are accessible only to proxies executing in that environment, and API keys issued in a test environment are not valid in production (and vice versa).
- For control during promotion, iterate on proxies in a test environment and make as few changes as necessary to proxies deployed in production.

### Keeping proxy configuration environment-independent

- Key value maps (KVMs): when scoped to the environment, use naming conventions so proxies store data without configuration changes during promotion.
- Target URLs: use TargetServer configurations to create environment-independent TargetEndpoint configurations.
- ServiceCallout targets: may use different targets per environment (for example a demo service in test).
- Conditional statements built with the `environment.name` variable evaluate the current environment before enforcing a policy or routing to a backend URL.

## Options / Props

### Deployment types in an environment

| Type | Description |
|---|---|
| Proxy | Develop and test API proxies in Apigee development environments, then deploy them to integration test and production environments. |
| Archive | Develop and test programmable API proxies using Apigee in VS Code. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/api-development-lifecycle (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/apis (gcloud 593.0.0 help); the source page has no code.
- Preview: the source states "This is a limited preview release of local development using Apigee in Visual Studio Code (VS Code). To enable and use the features described in this section, contact Apigee Sales."
- Source inconsistency: this page's source calls local development in VS Code "a limited **preview release**"; the local development overview (https://docs.cloud.google.com/apigee/docs/api-platform/local-development/overview, retrieved 2026-11-30) marks only "Archive deployment" as Preview. See [overview.md](../apigee-local-dev-vscode/overview.md).
- Deploying a revision to a production environment overwrites the revision currently deployed there; try it in a disposable project first.
- Policies are described as modules that add security, rate limiting, transformation, and mediation without writing code; custom scripts (for example JavaScript) can extend a proxy.

## Related

- [api-proxies-concepts.md](./api-proxies-concepts.md)
- [environments-overview.md](./environments-overview.md)

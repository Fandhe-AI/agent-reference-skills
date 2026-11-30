---
source: https://docs.cloud.google.com/endpoints/docs/openapi/configure-endpoints
---

# Configuring Endpoints and verifying domain ownership

Endpoints makes special use of four required fields of an OpenAPI 2.0 document: `host`, `info.title`, `info.version` and `operationId`. This page also covers the service name (domain) requirements and how to verify ownership of a custom domain before deployment.

## Signature / Usage

### Service name on a domain managed by Google

For APIs hosted on the App Engine flexible environment, use the `appspot.com` domain:

```text
YOUR_PROJECT_ID.appspot.com
```

For APIs hosted on Compute Engine, Google Kubernetes Engine, or Kubernetes, use the `cloud.goog` domain:

```text
YOUR_API_NAME.endpoints.YOUR_PROJECT_ID.cloud.goog
```

### Version an API before the first deployment

Snippet taken from https://docs.cloud.google.com/endpoints/docs/openapi/versioning-an-api (the configuration source page has no `info.version` example). The snippet shows a second major version; for the first deployment set `version` to `1.0` and `basePath` to `/v1`.

```yaml
info:
  description: "A simple Google Cloud Endpoints API example."
  title: "Endpoints Example"
  version: "2.0"
host: "echo-api.endpoints.example-project-12345.cloud.goog"
basePath: "/v2"
```

## Options / Props

### Fields Endpoints uses

| Field | Use |
|---|---|
| `host` | Name of the Endpoints service; must be unique on Google Cloud; DNS-compatible; use your API's domain or subdomain name |
| `info.title` | User-friendly name displayed on the **Endpoints** > **Services** page |
| `info.version` | API version displayed on the **Endpoints** > **Services** page; set to the applicable version, for example `1.0`, and set `basePath` to the major version, for example `/v1`, before the first deployment |
| `operationId` | Optional in the OpenAPI Specification but required by Endpoints for internal identification; must be unique within your API |

### Service name requirements

| Rule | Value |
|---|---|
| Maximum length of the domain name | 253 characters |
| Domain name start | Lowercase letter |
| Each dot-delimited section: start | Lowercase letter |
| Each dot-delimited section: end | Must not end with a dash |
| Each dot-delimited section: other characters | Lowercase letters, numbers, or dashes |
| Each dot-delimited section: maximum length | 63 characters |

## Notes

- The `host` can be a custom domain you register (such as `example.com`) or a domain managed by Google. Google owns and manages `cloud.goog` and `appspot.com`; with these, the Google Cloud project ID must be part of the service name, which ensures a unique name. For App Engine, a DNS entry `YOUR_PROJECT_ID.appspot.com` is created automatically on deployment; for `cloud.goog`, see the source's page on configuring DNS on the `cloud.goog` domain.
- Custom domain: before you deploy the API configuration, verify ownership. Only the user account that has verified ownership of the domain name can deploy the Endpoints configuration initially; afterwards you can grant the more restrictive **Service Config Editor** role to a user, group, or service account.
- Verify via Search Console: choose **Domain**, enter the domain name without a protocol identifier such as `http://` or `https://` (for example `example.com` or `api.example.com`), choose a DNS record verification (use the **Recommended methods** option if possible), sign in to your domain name provider and complete the verification. The source also shows the Search Console screenshot.
- Domain verification is automatically re-confirmed about every 30 days. If you remove the verification string from your DNS settings, you lose the ability to change the configuration within the Google Cloud console; the serving setup for the domain doesn't change and the app continues to serve over that domain.
- After you are verified as a domain owner in Search Console, you can optionally delegate access to subdomains to developers so they can create Endpoints APIs without verifying ownership themselves. Some types of authentication require SSL.
- Snippet taken from https://docs.cloud.google.com/endpoints/docs/openapi/versioning-an-api (the `info.version` / `basePath` block; the two service-name blocks are from the configure page itself).
- Distance line: Search Console and DNS are outside this skill; Cloud DNS is in `gcp-networking`.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/configure-endpoints (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/verify-domain-name (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-endpoints-config.md](./deploy-endpoints-config.md)
- [versioning-an-api.md](./versioning-an-api.md)
- [openapi-overview.md](./openapi-overview.md)

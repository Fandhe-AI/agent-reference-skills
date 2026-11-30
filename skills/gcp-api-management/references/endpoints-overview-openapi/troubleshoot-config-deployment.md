---
source: https://docs.cloud.google.com/endpoints/docs/openapi/troubleshoot-config-deployment
---

# Troubleshooting Endpoints configuration deployment

Errors you might see when you deploy a Cloud Endpoints configuration, with fixes. After each step, run `gcloud endpoints services deploy` again to see if the error is resolved.

## Signature / Usage

### Cannot convert to service config (trailing slash)

Error: `ERROR: unknown location: http: In path template '[PATH]': unexpected end of input '/'.'`. A path with a trailing slash causes it:

```yaml
paths:
  "/echo/":
    post:
      description: "Echo back a given message."
```

Remove the trailing slash:

```yaml
paths:
  "/echo":
    post:
      description: "Echo back a given message."
```

### Not allowed to get project settings

```bash
gcloud auth login
```

```bash
gcloud projects list
```

```bash
gcloud config set project YOUR_PROJECT_ID
```

### Ownership for domain name cannot be verified

For the `cloud.goog` domain, `host` must be:

```text
API_NAME.endpoints.YOUR_PROJECT_ID.cloud.goog
```

For `appspot.com` (App Engine only):

```text
YOUR_PROJECT_ID.appspot.com
```

### Other errors

```bash
gcloud --verbosity=debug endpoints services deploy openapi.yaml
```

## Options / Props

### Errors

| Error | Cause and fix |
|---|---|
| `PERMISSION_DENIED: Not allowed to get project settings for project YOUR_PROJECT_ID` | Authenticate again with an account that can access the project; confirm the project ID matches the intended project; confirm it is the current gcloud project |
| `PERMISSION_DENIED: Caller does not have permission 'servicemanagement.services.create' on project YOUR_PROJECT_ID` | First deployment creates a managed service, which needs at minimum the **Editor** role at project level. To redeploy, the minimum is the **Service Config Editor** role (`roles/servicemanagement.configEditor`) on the service |
| `PERMISSION_DENIED: Ownership for domain name YOUR_DOMAIN_NAME on project YOUR_PROJECT_ID cannot be verified` | A custom domain in `host` must be verified before deployment; for `cloud.goog` or `appspot.com` check the `host` format and project ID |

## Notes

- Error messages contain information specific to your project, for example your project ID; the page uses placeholders such as `YOUR_PROJECT_ID`.
- The IAM role page for Service Management (https://docs.cloud.google.com/iam/docs/roles-permissions/servicemanagement, retrieved 2026-11-14) lists `servicemanagement.services.create` in Service Management Editor (`roles/servicemanagement.editor`) and Service Management Administrator (`roles/servicemanagement.admin`), so the basic Editor role is not the only role with this permission. Not verified: whether these roles alone are enough for the first deployment.
- Distance line: IAM roles in general are in `gcp-foundation`.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/troubleshoot-config-deployment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-endpoints-config.md](./deploy-endpoints-config.md)
- [configure-endpoints.md](./configure-endpoints.md)
- [openapi-limitations.md](./openapi-limitations.md)

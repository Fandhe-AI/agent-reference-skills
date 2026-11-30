---
source: https://docs.cloud.google.com/endpoints/docs/openapi/versioning-an-api
---

# Versioning an API

Procedures for changing the version number of an Endpoints API, depending on whether the change is backwards compatible.

## Signature / Usage

### Backwards-compatible changes: increment the minor version

In `openapi.yaml`, increment the minor version in `info.version` (for example from `1.1` to `1.2`):

```yaml
info:
  description: "A simple Cloud Endpoints API example."
  title: "Endpoints Example"
  version: "1.2"
host: "echo-api.endpoints.example-project-12345.cloud.goog"
```

Deploy the API configuration:

```bash
gcloud endpoints services deploy openapi.yaml
```

Then deploy the API backend with the configuration ID returned by the previous step.

### Backwards-incompatible changes: run two major versions

`openapi-v1.yaml` keeps the existing version and `basePath`:

```yaml
info:
  description: "A simple Cloud Endpoints API example."
  title: "Endpoints Example"
  version: "1.1"
host: "echo-api.endpoints.example-project-12345.cloud.goog"
basePath: "/v1"
```

`openapi-v2.yaml` has the new version and `basePath`:

```yaml
info:
  description: "A simple Google Cloud Endpoints API example."
  title: "Endpoints Example"
  version: "2.0"
host: "echo-api.endpoints.example-project-12345.cloud.goog"
basePath: "/v2"
```

Deploy both files:

```bash
gcloud endpoints services deploy openapi-v1.yaml openapi-v2.yaml
```

## Notes

- Create a separate OpenAPI file per version (the source uses `openapi-v1.yaml` and `openapi-v2.yaml`): copy the contents of `openapi-v1.yaml` to `openapi-v2.yaml`, then make the backwards-incompatible changes and set `info.version` and `basePath` in the v2 file.
- Remove the `x-google-endpoints` section from `openapi-v2.yaml`: it is needed to specify the DNS IP address or the `allowCors` flag, and when deploying two versions with two YAML files only one of them can have `x-google-endpoints`, but its configuration applies to both versions.
- Cloud Endpoints internally converts multiple OpenAPI configuration files into a single configuration identified by one configuration ID. Deploy a single backend that serves both versions using that configuration ID.
- Cloud Endpoints runs only one minor version of an API at a time, but the graphs and logs in **Endpoints** > **Services** show the version number, so incrementing the minor version before deploying gives a labeled history of deployments.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/versioning-an-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [lifecycle-management.md](./lifecycle-management.md)
- [deploy-endpoints-config.md](./deploy-endpoints-config.md)
- [configure-endpoints.md](./configure-endpoints.md)

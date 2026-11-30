---
source: https://docs.cloud.google.com/endpoints/docs/openapi/migrate-oasv3
---

# Modify an Endpoints configuration to use OpenAPI 3.x

Move an existing Endpoints configuration written for OpenAPI 2.0 to OpenAPI 3.x: view the deployment history and current service configuration, convert the document, apply the required changes, and redeploy.

## Signature / Usage

Prerequisites: an existing Endpoints instance configured with an OpenAPI 2.0 specification and the `gcloud` CLI installed.

### Redeploy the service configuration

Check the default project so the service isn't created in the wrong project:

```bash
gcloud config list project
```

Adapted (not in the official docs): replaced the source's `<var>YOUR_PROJECT_ID</var>` markup with a plain `YOUR_PROJECT_ID` placeholder.

```bash
gcloud config set project YOUR_PROJECT_ID
```

Adapted (not in the official docs): replaced the source's `<var>YOUR_OPENAPI_DOCUMENT</var>` markup with a plain `YOUR_OPENAPI_DOCUMENT` placeholder.

```bash
gcloud endpoints services deploy YOUR_OPENAPI_DOCUMENT
```

On success the output is like:

```text
Service Configuration [2017-02-13r0] uploaded for service [echo-api.endpoints.example-project-12345.cloud.goog]
```

## Options / Props

### Required changes when converting OpenAPI 2.0 to OpenAPI 3.x

Use a conversion tool (for example the Swagger Editor conversion utility), then apply these changes manually.

| Feature | OpenAPI 2.0 | OpenAPI 3.x | Description of change |
|---|---|---|---|
| API key | `securityDefinitions` | `securitySchemes` | API keys use out-of-the-box OpenAPI API key support. Conversion tools typically handle this automatically. No manual changes are required. |
| JWT Authentication | `x-google-audiences`, etc. | `x-google-auth` | Conversion tools convert the security scheme instance to `#/components/securitySchemes` and leave the extensions. Manually modify these extensions to be children of `x-google-auth` and remove the `x-google-` prefix. The values remain the same. Field renames (`jwksUri`, `jwtLocations`, `valuePrefix`) and the list type of `audiences` are in the JWT fields table below. |
| Quota | `x-google-management`, `x-google-quota` | `x-google-api-management`, `x-google-quota` | Manually move metrics and quota configuration from `x-google-management` to `x-google-api-management`. Change the configuration to use YAML keys, and remove `valueType`, `metricKind`, and `unit`. Remove `metricCosts` from instances of `x-google-quota`. |
| Backends | `x-google-backend` | `x-google-api-management`, `x-google-backend` | Define the backend in `x-google-api-management` and then apply it with `x-google-backend`. Manually move the configuration to `x-google-api-management` and modify instances of `x-google-backend` to reference that configuration. |
| Endpoints | `x-google-endpoints` | `x-google-endpoint`, `servers` | `x-google-endpoint` is an extension on `servers` rather than at the root. Manually move this to `servers` and remove the `name` field. |
| API Names | `x-google-api-name` | `x-google-api-management` | Use an `apiName` field in `x-google-api-management`. Manually move this configuration. |
| Allow all traffic | `x-google-allow` | NOT SUPPORTED | Remove this from the OpenAPI document. Endpoints does not support this in OpenAPI 3.x. |

### JWT fields: OpenAPI 2.0 extensions and `x-google-auth`

Field names and types from the Endpoints OpenAPI 3.x extensions page; removing the `x-google-` prefix alone is not enough for `jwksUri`, `audiences` and `jwtLocations`.

| OpenAPI 2.0 (in the `securityDefinitions` entry) | OpenAPI 3.x (under `x-google-auth` in the security scheme) | Change |
|---|---|---|
| `x-google-issuer` | `issuer` (`string`) | Prefix removed; value unchanged. |
| `x-google-jwks_uri` | `jwksUri` (`string`) | Renamed to `jwksUri` (not `jwks_uri`); value unchanged. |
| `x-google-audiences` (a string, for example `"YOUR_CLIENT_ID"`) | `audiences` (`[string]`) | Written as a list of strings. |
| `x-google-jwt-locations` | `jwtLocations` (`[JwtLocations]`: `header` \| `query`, `valuePrefix`) | Renamed. |

The custom authentication page writes the same scheme in both versions:

```yaml
securityDefinitions:
  your_custom_auth_id:
    authorizationUrl: ""
    flow: "implicit"
    type: "oauth2"
    # The value below should be unique
    x-google-issuer: "issuer of the token"
    x-google-jwks_uri: "url to the public key"
    # Optional. Replace YOUR_CLIENT_ID with your client ID
    x-google-audiences: "YOUR_CLIENT_ID"
```

```yaml
components:
  securitySchemes:
    your_custom_auth_id:
      type: oauth2
      flows:
        implicit:
          authorizationUrl: ""
          scopes: {}
      x-google-auth:
        issuer: "issuer of the token"
        jwksUri: "url to the public key"
        audiences:
          - "YOUR_CLIENT_ID"
```

## Notes

- Adapted from the official docs: the source wrote the placeholders as `<var translate="no">YOUR_PROJECT_ID</var>` and `<var>YOUR_OPENAPI_DOCUMENT</var>` HTML markup inside the command blocks; plain upper-case placeholders are used.
- To view the deployment history and the current service configuration, use the Google Cloud console **Endpoints** > **Services** page, **Deployment history** tab (configuration ID, deployment date, who deployed); select the most recent deployment to see the deployed service configuration file. The source also shows these Console steps.
- After the initial conversion, manually apply the changes in the table to align with OpenAPI 3.x and Endpoints extensions. The source's two `x-google-endpoints` / `servers` YAML examples sit in a table cell in the source and are not reproduced; the `servers` form with `x-google-endpoint` is shown in the extensions page of this category.
- Redeploy after every change to the OpenAPI document. You don't need to redeploy or restart ESP if you deployed ESP with the `rollout` option set to `managed`: up to 5 minutes after you deploy a new service configuration, ESP detects the change and begins using it. The source recommends this option instead of a specific configuration ID.
- The first deployment creates a new Endpoints service named after the `host` field. If deployment fails, see the troubleshooting page.
- Try this in a disposable project first: a redeploy changes the configuration that your ESP serves.
- Source inconsistency: the conversion table says to make the JWT extensions children of `x-google-auth` and "remove the `x-google-` prefix. The values remain the same." The Endpoints OpenAPI 3.x extensions page (https://docs.cloud.google.com/endpoints/docs/openapi/oasv3-extensions, retrieved 2026-11-30) names the `x-google-auth` fields `issuer`, `jwksUri`, `audiences` (type `[string]`) and `jwtLocations` (with `valuePrefix`), and the custom authentication page (https://docs.cloud.google.com/endpoints/docs/openapi/authenticating-users-custom, retrieved 2026-11-30) writes `x-google-audiences: "YOUR_CLIENT_ID"` for OpenAPI 2.0 and `audiences:` with a list item `- "YOUR_CLIENT_ID"` for OpenAPI 3.x (its prose says both fields take "comma-separated values"). The JWT field table follows the extension page and these examples.
- Snippet taken from https://docs.cloud.google.com/endpoints/docs/openapi/authenticating-users-custom (the two `your_custom_auth_id` blocks, retrieved 2026-11-30).
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/migrate-oasv3 (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [oasv3-extensions.md](./oasv3-extensions.md)
- [openapi-v3-limitations.md](./openapi-v3-limitations.md)
- [deploy-endpoints-config.md](./deploy-endpoints-config.md)
- [troubleshoot-config-deployment.md](./troubleshoot-config-deployment.md)

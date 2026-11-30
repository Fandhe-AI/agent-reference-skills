---
source: https://docs.cloud.google.com/api-gateway/docs/migrate-oasv3
---

# Modify a gateway to use OpenAPI 3.x

How to move an existing API Gateway gateway configured with an OpenAPI 2.0 specification to an OpenAPI 3.x API config: find the current API config, get and decode its OpenAPI document, convert it, create a new API config and update the gateway.

## Signature / Usage

Prerequisites: an existing API Gateway instance configured with an OpenAPI 2.0 specification, and the `gcloud` CLI installed.

### Find the current API configuration

```bash
gcloud api-gateway gateways describe GATEWAY_ID --project=PROJECT_ID --location=GATEWAY_LOCATION
```

The output shows the `apiConfig` path:

```text
apiConfig: projects/my-project/locations/global/apis/my-api/configs/my-gateway-config
createTime: '2025-03-25T02:49:58.641650649Z'
defaultHostname: my-gateway-a1b2c3d4.uc.gateway.dev
displayName: My gateway
name: projects/my-project/locations/us-west1/gateways/my-new-gateway
state: ACTIVE
updateTime: '2025-03-25T02:51:52.674308428Z'
```

### Get the OpenAPI document

```bash
gcloud api-gateway api-configs describe CONFIG_ID --api=API_ID --project=PROJECT_ID --view=FULL
```

The `openapiDocuments` section holds the base64url-encoded document:

```text
createTime: '2024-02-16T21:11:36.293169474Z'
displayName: my-api-config
gatewayServiceAccount: projects/-/serviceAccounts/api-gateway-sa@my-sandbox.iam.gserviceaccount.com
name: projects/my-project-id/locations/global/apis/my-api/configs/my-gateway-config
openapiDocuments:
-   document:
    contents: IyBvc...
    path: apigateway-config.yaml
serviceConfigId: my-api-config-0a1fjkfeb7t8z
state: ACTIVE
updateTime: '2024-02-16T21:13:45.626771120Z'
```

### Decode the OpenAPI document

Replace `IyBvc...` with the actual `contents` value from the previous step. The source block contains `...`, so it is shown in a `text` fence:

Adapted (not in the official docs): added `tr '_-' '/+'` before `base64 -d`, because the `contents` value is base64url-encoded and `base64 -d` cannot read the `_` and `-` characters (the troubleshooting page decodes it the same way).

```text
echo 'IyBvc...' | tr '_-' '/+' | base64 -d
```

The output is your OpenAPI 2.0 document:

```text
swagger: '2.0'
info:
  title: API_ID
  description: Sample API on API Gateway with a Google Cloud Functions backend
  version: 1.0.0
```

### Create a new API configuration

```bash
gcloud api-gateway api-configs create NEW_CONFIG_ID --api=API_ID --project=PROJECT_ID --openapi-spec=NEW_API_DEFINITION
```

### Update the gateway

`API_CONFIG` is the full resource path of the new API config, for example `projects/PROJECT_ID/locations/global/apis/API_ID/configs/NEW_CONFIG_ID`.

```bash
gcloud api-gateway gateways update GATEWAY_ID --api-config=API_CONFIG --project=PROJECT_ID --location=GATEWAY_LOCATION
```

## Options / Props

### Required changes when converting OpenAPI 2.0 to OpenAPI 3.x

Use a conversion tool (for example the Swagger Editor conversion utility), then apply these changes manually.

| Feature | OpenAPI 2.0 | OpenAPI 3.x | Description of change |
|---|---|---|---|
| API key | `securityDefinitions` | `securitySchemes` | API keys use out-of-the-box OpenAPI API key support. Conversion tools typically handle this automatically; no manual changes are required. |
| JWT Authentication | `x-google-audiences`, etc. | `x-google-auth` | Conversion tools move the security scheme to `#/components/securitySchemes` and leave the extensions. Manually make the extensions children of `x-google-auth` and remove the `x-google-` prefix. The values remain the same. Field renames (`jwksUri`, `jwtLocations`, `valuePrefix`) and the list type of `audiences` are in the JWT fields table below. |
| Quota | `x-google-management`, `x-google-quota` | `x-google-api-management`, `x-google-quota` | Manually move metrics and quota configuration from `x-google-management` to `x-google-api-management`. Change the configuration to use YAML keys, and remove `valueType`, `metricKind` and `unit`. Remove `metricCosts` from instances of `x-google-quota`. |
| Backends | `x-google-backend` | `x-google-api-management`, `x-google-backend` | Define the backend in `x-google-api-management`, then apply it with `x-google-backend`. Manually move the configuration to `x-google-api-management` and modify instances of `x-google-backend` to reference it. |
| Endpoints | `x-google-endpoints` | `x-google-endpoint`, `servers` | `x-google-endpoint` is an extension on `servers` rather than at the root. Manually move it to `servers` and remove the `name` field. OpenAPI 2.0 form: `x-google-endpoints: - name: "my-api.apigateway.my-project.cloud.goog" allowCors: True`. OpenAPI 3.0.x form: `servers: - url: https://my-api.apigateway.my-project.cloud.goog/ x-google-endpoint: allowCors: True`. |
| API Names | `x-google-api-name` | `x-google-api-management` | Use an `apiName` field in `x-google-api-management`. |
| Allow all traffic | `x-google-allow` | NOT SUPPORTED | Remove it from the OpenAPI document; not supported in OpenAPI 3.x. |

### JWT fields: OpenAPI 2.0 extensions and `x-google-auth`

Field names and types from the OpenAPI 2.0 and OpenAPI 3.x extension pages; removing the `x-google-` prefix alone is not enough for `jwksUri`, `audiences` and `jwtLocations`.

| OpenAPI 2.0 (in the `securityDefinitions` entry) | OpenAPI 3.x (under `x-google-auth` in the security scheme) | Change |
|---|---|---|
| `x-google-issuer` (URI or email address) | `issuer` (`string`) | Prefix removed; value unchanged. |
| `x-google-jwks_uri` (URI) | `jwksUri` (`string`) | Renamed to `jwksUri` (not `jwks_uri`); value unchanged. |
| `x-google-audiences` (a single string with values separated by a comma, no spaces) | `audiences` (`[string]`) | Split the comma-separated string into a list of strings. |
| `x-google-jwt-locations` (list of `header` or `query`, with optional `value_prefix`) | `jwtLocations` (`[JwtLocations]`: `header` \| `query`, `valuePrefix`) | Renamed; `value_prefix` becomes `valuePrefix`. |

## Notes

- The source shows the output blocks as indented examples; the `apiConfig` output is the path you pass (full resource path) to `gateways update --api-config`.
- The API config document `contents` is base64url-encoded and may contain your backend addresses and security scheme settings; handle decoded output accordingly.
- Corrected from the official docs: `echo 'IyBvc...' | base64 -d`. The source says "To decode the base64-encoded OpenAPI document content", but the API Gateway troubleshooting page (https://docs.cloud.google.com/api-gateway/docs/troubleshoot, retrieved 2026-11-30) says the `contents` "field is base64url encoded, which `base64 --decode` can't read" and pipes it through `tr '_-' '/+'` before `base64 --decode` (see [troubleshoot.md](../api-gateway-auth-ops/troubleshoot.md)).
- Try this migration in a disposable project or against a test gateway first: updating the gateway switches its traffic to the new API config.
- Update the Google Cloud CLI before creating an OpenAPI 3.x API config (see the OpenAPI overview page).
- The conversion table's two endpoint examples are written as one-line inline code in the source table and are kept inline here, not turned into fences.
- Source inconsistency: the conversion table says to make the JWT extensions children of `x-google-auth`, "remove the `x-google-` prefix. The values remain the same." The OpenAPI 3.x extensions page (https://docs.cloud.google.com/api-gateway/docs/oasv3-extensions, retrieved 2026-11-30) names the `x-google-auth` fields `issuer`, `jwksUri`, `audiences` (type `[string]`) and `jwtLocations` (with `valuePrefix`), and the OpenAPI 2.0 extensions page (https://docs.cloud.google.com/api-gateway/docs/oasv2-extensions, retrieved 2026-11-30) says `x-google-audiences` "accepts a single string with values separated by a comma" and writes `value_prefix`; the JWT field table follows the two extension pages.
- Source: https://docs.cloud.google.com/api-gateway/docs/migrate-oasv3 (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [oasv2-extensions.md](./oasv2-extensions.md)
- [oasv3-extensions.md](./oasv3-extensions.md)
- [openapi-v3-limitations.md](./openapi-v3-limitations.md)
- [openapi-overview.md](./openapi-overview.md)

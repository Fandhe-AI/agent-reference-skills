---
source: https://docs.cloud.google.com/endpoints/docs/openapi/support-cors
---

# Support CORS in Cloud Endpoints

CORS (cross-origin resource sharing) allows XMLHttpRequest calls from a web page to interact with resources from different origins. Web clients issue a CORS preflight `OPTIONS` request; a server that supports CORS answers it with CORS response headers. With ESP or ESPv2 you either pass CORS requests through to your backend or let the proxy handle them.

## Signature / Usage

### Handle CORS in your backend application

If your backend supports CORS, enable pass-through in the OpenAPI spec (applies to ESP and ESPv2). OpenAPI 2.0:

```yaml
swagger: "2.0"
host: "my-cool-api.endpoints.my-project-id.cloud.goog"
x-google-endpoints:
- name: "my-cool-api.endpoints.my-project-id.cloud.goog"
  allowCors: True
```

OpenAPI 3.x:

```yaml
openapi: 3.0.4
servers:
- url: https://my-cool-api.endpoints.my-project-id.cloud.goog
  x-google-endpoint:
    allowCors: True
```

### Handle CORS with ESP or ESPv2

If your backend does not support CORS, configure ESP or ESPv2 to handle CORS requests with startup flags. The ESPv2 flags are `--cors_preset=basic` or `--cors_preset=cors_with_regex` plus the `--cors_allow_*` options (see the startup options page for the full list), for example when deploying on Cloud Run with a custom delimiter:

Adapted (not in the official docs): the image tag is `ESPv2_VERSION-CLOUD_RUN_HOSTNAME-CONFIG_ID`, the name that `gcloud_build_image` uploads, and `--cors_allow_origin` is `https://example.com` (an origin with a scheme) instead of `your_host.com`.

```bash
gcloud run deploy CLOUD_RUN_SERVICE_NAME \
  --image="gcr.io/ESP_PROJECT_ID/endpoints-runtime-serverless:ESPv2_VERSION-CLOUD_RUN_HOSTNAME-CONFIG_ID" \
  --set-env-vars=ESPv2_ARGS=^++^--cors_preset=basic++--cors_allow_origin=https://example.com
```

## Notes

- Warning: the `name` field under `x-google-endpoints` must match the `host` field value. Both fields should use the endpoint service name.
- When the proxy handles CORS, CORS preflight requests are not passed through to your backend, and ESP or ESPv2 appends the configured CORS headers to backend responses when appropriate.
- Warning: if CORS is handled by ESPv2, the `OPTIONS` CORS preflight request must have valid `Origin` and `Access-Control-Request-Method` headers, otherwise it will not be handled properly.
- ESP CORS startup flags are documented on the ESP startup options page (adding CORS support to ESP); ESPv2 CORS startup flags are on the ESPv2 startup options page.
- With `--cors_preset` the default `Access-Control-Allow-Origin` is `*` (any origin) unless `--cors_allow_origin` or `--cors_allow_origin_regex` is set; `--cors_allow_credentials` adds `Access-Control-Allow-Credentials: true`.
- Snippet taken from https://docs.cloud.google.com/endpoints/docs/openapi/specify-esp-v2-startup-options (the Cloud Run `ESPv2_ARGS` example with `--cors_preset=basic`).
- Container Registry: "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." The `gcr.io/ESP_PROJECT_ID/...` image path works only through a `gcr.io` repository in Artifact Registry; "`gcr.io` URLs hosted on Artifact Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown" (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr; see `gcp-devops`).
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/support-cors (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/specify-esp-v2-startup-options (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the borrowed Cloud Run example uses the image `gcr.io/ESP_PROJECT_ID/endpoints-runtime-serverless:CLOUD_RUN_HOSTNAME-CONFIG_ID`, but `gcloud_build_image` uploads `gcr.io/ESPv2_PROJECT_ID/endpoints-runtime-serverless:ESPv2_VERSION-ESPv2_CLOUD_RUN_HOSTNAME-CONFIG_ID` (Set up Cloud Run with ESPv2, https://docs.cloud.google.com/endpoints/docs/openapi/set-up-cloud-run-espv2, retrieved 2026-11-30), so the example uses the tag `ESPv2_VERSION-CLOUD_RUN_HOSTNAME-CONFIG_ID`. Use the image name that the script printed when it uploaded the image.
- Corrected from the official docs: the borrowed example sets `--cors_allow_origin=your_host.com`. `Access-Control-Allow-Origin` holds an origin with a scheme (the startup options flag table's own example is `--cors_allow_origin=http://example.com`), and a browser sends `Origin: https://your_host.com`, which does not match `your_host.com`; the example uses `https://example.com`.

## Related

- [specify-esp-v2-startup-options.md](./specify-esp-v2-startup-options.md)

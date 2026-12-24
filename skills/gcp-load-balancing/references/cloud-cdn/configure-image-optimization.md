---
source: https://docs.cloud.google.com/cdn/docs/configure-image-optimization
---

# Configure Cloud CDN image optimization

Dynamically transforms images at the network edge through the `imop` URL query parameter; variants are cached. Generally available (2026-12-02), for global external Application Load Balancers only.

## Signature / Usage

```bash
gcloud compute url-maps export YOUR_URL_MAP_NAME \
   --global \
   --destination=my-url-map.yaml
```

Add `imageOptimizationPolicy` to a `routeAction` or `defaultRouteAction`:

```yaml
name: image-matcher
routeRules:
  - description: ImageOptimizationService
    matchRules:
      - prefixMatch: /images/
    priority: 1
    routeAction:
      imageOptimizationPolicy:
        queryParameterInterpretation: ENABLED
```

```bash
gcloud compute url-maps import YOUR_URL_MAP_NAME \
   --global \
   --source=my-url-map.yaml
```

Request syntax `?imop=[OPERATION_1];[OPERATION_2];...[OPERATION_N]` (`;` between operations, `,` between parameters):

```text
https://www.example.com/image.jpg?imop=Resize,width=800;Quality,level=85;Convert,format=webp
```

## Options / Props

### Prerequisites

| Item | Requirement |
|---|---|
| Cache policy | Cloud CDN cache policy on the URL map route or on its backend service / bucket; otherwise configuration validation fails |
| Load balancer | Global external Application Load Balancer only; classic isn't supported |
| `queryParameterInterpretation` | Required. `ENABLED` turns the feature on; `DISABLED` ignores transformation parameters |
| Origin response | HTTP `200` with a supported image `Content-Type` |
| Request | `imop` with one or more valid operations; a missing `Accept` header is treated as `*/*` |

### HTTP methods

| Method | With `imop` |
|---|---|
| `GET` | Transform and cache |
| `HEAD` | Cached headers on a hit; on a miss validates headers and sets the target `Content-Type` without transforming or billing |
| `OPTIONS` | `204` with `Allow: OPTIONS, GET, HEAD` |
| `POST`, `PUT`, `DELETE`, `PATCH` | `405` |

### Formats

| Format | `Content-Type` | Use |
|---|---|---|
| GIF, PNG, WebP, JPEG, AVIF | `image/gif`, `image/png`, `image/webp`, `image/jpeg`, `image/avif` | Input and output |
| Brunsli, TIFF | `image/x-j`, `image/tiff` | Input; output only if the origin image already has that format and `Convert` isn't specified |
| BMP, ICO, JP2, HEIF | `image/bmp`, `image/x-icon` etc., `image/jp2`, `image/heif` | Input only; `Convert` to a supported output format |

### Limits

| Limit | Value |
|---|---|
| Size (input and output) | 20 MiB (20,971,520 bytes) |
| Input dimension / resolution | 42,000 px per side / 225 megapixels; exceeding returns `500` |
| Output dimension / resolution (`Resize`, `Canvas`) | 8,192 px per side / 67,108,864 pixels; exceeding returns `400` |
| Operations per request | 10, one of each type |
| URL path including `imop` | 1,024 characters |

### Errors

| Status | Cause |
|---|---|
| `400` | Any invalid parameter rejects the whole request |
| `406` | `Convert` output conflicts with the client's `Accept` header |
| `415` | Unsupported content type with `imop` (`GET` is still billed), or the origin sends any `Content-Encoding` header |
| `429` | Processing capacity exhausted in the region and adjacent regions |

### IAM

| Role or permission | Purpose |
|---|---|
| `roles/compute.loadBalancerAdmin`, `roles/compute.networkAdmin` | Predefined roles that can attach the policy to URL maps |
| `compute.urlMaps.update` | Attach or modify the policy |
| `compute.urlMaps.get`, `compute.urlMaps.list` | View URL map configuration |
| `compute.backendServices.update` | Backend-level caching |

## Notes

- Signed URLs alone don't protect images. Unsigned URLs let anyone change or remove `imop`: metadata or C2PA settings can be altered, redaction by crop or blur bypassed. Protect routes with Cloud CDN signed URLs using full-URL signing, with `imop` before the signature parameters so `Signature` stays last. URLPrefix signed URLs and signed cookies don't protect `imop` unless paired with Service Extensions enforcement.
- Required: reject unsigned requests. Cloud CDN rejects invalid signatures but doesn't block requests without a `Signature` query parameter or `Cloud-CDN-Cookie` cookie. The origin must validate signed requests (the original signed URL is in the `x-client-request-url` header) and accept or reject unsigned ones; for protected images, reject them.
- Required: restrict direct access to the origin, which clients might reach without Cloud CDN. For Cloud Storage, remove `allUsers` (and `allAuthenticatedUsers`) read access so requests without a valid signature can be rejected.
- Not in the official docs: don't rely on `imop` crop or blur for redaction. Remove sensitive regions irreversibly from the source image before it is delivered, because requests without `imop` return the image unmodified.
- Service Extensions can restrict `imop` to an allowlist of values (for example widths `200`, `400`, `800`) and reject others with `403`.
- Transformation charges apply only on transformation cache misses; standard Cloud CDN charges still apply. For high volume, coordinate capacity with your account team.
- Terraform (`google_compute_url_map`) and GKE Gateway (`GCPHTTPFilter`) configuration are on the source page. Monitoring and troubleshooting (not copied): https://docs.cloud.google.com/cdn/docs/image-opt-monitor-troubleshoot.
- On a cache miss Cloud CDN sends `Accept-Encoding: identity` to the origin and removes client `Range` headers. Requests without `imop` pass through unmodified.
- A transformation that takes too long times out and returns an error code.
- Source: https://docs.cloud.google.com/cdn/docs/configure-image-optimization (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/cdn/docs/imageoptimization (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/cdn/docs/image-opt-limitations (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/cdn/docs/image-opt-security (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/cdn/docs/using-signed-urls (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/cdn/docs/authenticate-content (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/cdn/docs/release-notes (2026-12-02, retrieved 2026-12-24)

## Related

- [image-opt-supportedops.md](./image-opt-supportedops.md)
- [overview.md](./overview.md)
- [using-cache-keys.md](./using-cache-keys.md)

---
source: https://docs.cloud.google.com/docs/buildpacks/static
---

# Static runtime (Preview)

Deploy static websites and prebuilt frontend apps (HTML, CSS, JavaScript, media files) to Cloud Run from source with a preconfigured Nginx web server, without a Dockerfile. It suits build outputs of single-page application (SPA) frameworks and static site generators.

## Signature / Usage

### Deploy without a build (recommended for prebuilt files)

```bash
gcloud beta run deploy SERVICE \
  --source SOURCE \
  --no-build \
  --base-image=static24 \
  --project PROJECT_ID
```

This uploads the files directly onto the `static24` base image and bypasses Cloud Build.

### Deploy with a build

```bash
gcloud beta run deploy SERVICE \
  --source SOURCE \
  --base-image=static24 \
  --project PROJECT_ID
```

Cloud Build and Google Cloud's buildpacks package the files into a container image in Artifact Registry.

### Add pre-compressed files

```bash
find SOURCE -type f \
  \( -name "*.html" -o -name "*.css" -o -name "*.js" \
     -o -name "*.json" -o -name "*.svg" \) \
  -exec gzip -9 --keep {} +
```

Nginx serves `app.js.gz` for a request to `/app.js` that includes `Accept-Encoding: gzip`. Keep each original file next to its `.gz` file.

## Options / Props

| Item | Value |
| --- | --- |
| Runtime ID | `static24` (google-24 stack) |
| `SOURCE` | The directory that contains `index.html`, such as `./dist`. Subdirectories aren't scanned |
| Port | 8080, the Cloud Run default |
| Clean URLs | `/about` maps to `/about.html` |
| SPA fallback | A path that matches no file, directory or `.html` file is served from `/index.html` without a redirect |
| Compression | Dynamic gzip, and pre-compressed `.gz` files |
| Caching headers | `ETag` and `Last-Modified`; no default `Cache-Control: max-age` |
| Security | `X-Content-Type-Options: nosniff`, requests to hidden files and directories (such as `.git`, `.env`) are blocked, runs as a non-root user |

## Notes

- Only static files are served: no server-side code, no custom `nginx.conf`, and no reverse proxy to backend services from the container. To route `/api/*` to a backend service under the same domain, use an external Application Load Balancer or Firebase Hosting rewrites.
- If `index.html` is in a subdirectory such as `dist/` and you deploy with `--source .`, a deployment without a build returns `403 Forbidden`, and a deployment with a build fails in the buildpacks detection step.
- `gcloud run deploy` respects `.gitignore` and `.gcloudignore`. Frontend repositories often ignore `dist/` and `build/`; make sure that the output files aren't excluded.
- The support schedule lists no deprecation or decommission date for `static24`; see [runtime-support.md](./runtime-support.md).
- Source: https://docs.cloud.google.com/docs/buildpacks/static (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/run/docs/release-notes (November 23, 2026 entry; retrieved 2026-12-24)

## Related

- [runtime-support.md](./runtime-support.md)
- [function-runtimes.md](./function-runtimes.md)

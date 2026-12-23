---
source: https://developers.cloudflare.com/pages/platform/known-issues/
---

# Known issues

Documented bugs and limitations for Pages builds, Git configuration, custom domains and Functions.

## Signature / Usage

Send a descriptive `User-Agent` header from an automated client (Python example):

```python
import urllib.request

req = urllib.request.Request(
    "https://example.com/data.json",
    headers={"User-Agent": "my-app/1.0 (+https://example.com)"},
)
urllib.request.urlopen(req)
```

## Notes

- Cloudflare's Pages landing page says "For new static sites and full-stack applications, start with Cloudflare Workers" (Workers supports static assets, framework guides and Git-connected builds); see the cloudflare-workers skill (static-assets/migrate-from-pages).
- Builds and deployment: only GitHub and GitLab support automatic CI/CD builds (use Direct Upload for other platforms); incremental builds are not supported; uploading a `/functions` directory through dashboard Direct Upload does not work; commits and pull requests from forked repositories do not create a preview deployment.
- Git configuration: a Git-integrated project cannot switch to Direct Upload; disable or pause automatic deployments, or delete the project and create one pointing at another repository.
- SHA-256 repositories: Pages Git integration supports SHA-1 Git repositories only. Repositories using the SHA-256 object format (64-character commit hashes) fail during cloning with `fatal: couldn't find remote ref <64-character commit ID>`. As a workaround, deploy with [Direct Upload](./get-started-direct-upload.md) (`wrangler pages deploy`) or an [external CI/CD pipeline](./use-direct-upload-with-continuous-integration.md).
- Build configuration: `*.pages.dev` subdomains cannot be changed (delete and recreate). The page no longer lists fixed default versions: default language and tool versions depend on the project's build image version, and you pin Node.js, Hugo or another tool with an environment variable or version file (see the build image page, "Override default versions"). Netlify Forms are not supported; Pages Functions are the equivalent of Netlify Serverless Functions.
- Custom domains: not possible to add a wildcard domain (`*.domain.com`), a domain that already has a Worker routed on it, or a domain with a Cloudflare Access policy already enabled. Cloudflare Load Balancer does not work with `*.pages.dev` projects (`Error 1000: DNS points to prohibited IP`); to use a Pages project as an origin, select **Add host header** when creating the pool and set both the host header value and the endpoint address to your `pages.dev` domain. Validation needs `http://{domain_name}/.well-known/acme-challenge/*` reachable. Advanced Certificates cannot be used with Pages.
- Browser Integrity Check (BIC): all requests to a Pages project, on `*.pages.dev` or a custom domain, are evaluated by BIC on the Cloudflare-managed `pages.dev` zone, and you cannot turn it off for a Pages project. Turning off BIC in your own zone, or adding a custom rule or configuration rule that skips it, only affects your zone. Clients sending some default library `User-Agent` headers (for example the default Python `urllib` user agent) receive HTTP `403` with error 1010. Recommended fix: send a descriptive `User-Agent` identifying your application (it need not be a browser user agent; see the Python snippet above). If you need full control over BIC and your domain's nameservers are managed by Cloudflare, serve the site with Workers static assets on a Custom Domain or route in your zone (see the cloudflare-workers skill, static-assets/migrate-from-pages).
- Source: https://developers.cloudflare.com/pages/platform/known-issues/ (fetched 2026-12-23, cloudflare-docs 41582ade5)
- Pages Functions: adding or removing polyfills is not supported (bundlers such as webpack may fail); `passThroughOnException()` is unavailable for advanced mode (`_worker.js`) and is less resilient than in Workers (Pages wraps the code in try...catch and falls back to `env.ASSETS.fetch()`, so CPU time or memory failures can still throw).
- Access on `*.pages.dev`: after **Settings** > **Enable access policy**, use **Manage** on the preview policy, open **Access** > **Applications**, **Configure**, and delete the wildcard `*` in **Subdomain** under **Public hostname** (rename the application if needed). Then re-enable the access policy; two policies result (`*.pages.dev` and `*.<YOUR_SITE>.pages.dev`). If the project has a custom domain, also create a self-hosted Access application for it (**Zero Trust** > **Access controls** > **Applications**), otherwise custom domain visitors see an Access login that does not work.

## Related

- [Limits](./limits.md)
- [Preview deployments](../configuration/preview-deployments.md)
- [Custom domains](../configuration/custom-domains.md)
- [Build image](../configuration/build-image.md)

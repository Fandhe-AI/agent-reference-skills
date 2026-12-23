---
source: https://developers.cloudflare.com/pages/platform/limits/
---

# Limits

Build, domain, deployment retention, file, header, redirect and project limits for Cloudflare Pages.

## Signature / Usage

Raise the file limit on paid plans (Pro, Business, Enterprise) by setting this environment variable in the Pages project settings:

```txt
PAGES_WRANGLER_MAJOR_VERSION=4
```

## Options / Props

Builds:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Concurrent builds | limit | Free 1, Pro 5, Business 20 | Counted per account. |
| Builds per month | limit | Free 500, Pro 5,000, Business 20,000 | — |
| Build timeout | limit | 20 minutes | Builds time out after this. Contact your account team for Enterprise build limits. |

Other limits:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Custom domains per project | limit | Free 100, Pro 250, Business 500, Enterprise 500 | Per project; contact your account team for more on Enterprise. |
| Files per site | limit | Free 20,000; paid 100,000 | The higher paid limit needs `PAGES_WRANGLER_MAJOR_VERSION=4`. |
| File size | limit | 25 MiB | Per asset; serve larger files from an R2 public bucket (optionally on a custom domain). |
| `_headers` rules | limit | 100 | Each header line up to 2,000 characters; use Pages Functions for larger headers. |
| `_redirects` | limit | 2,000 static + 100 dynamic = 2,100 | 1,000-character limit per rule. Use Bulk Redirects for more. |
| Deployment retention | limit | 30 days | A deployment is deleted after 30 days unless it is one of the project's 100 most recent deployments (production and preview both count) or the current production deployment. |
| Deployments always kept | limit | 100 most recent + current production | Example: a project with 250 deployments always keeps its 100 most recent; of the other 150, those created in the last 30 days are kept and older ones are deleted unless one is the current production deployment. |
| Preview deployments | limit | count toward retention | Preview deployments older than 30 days are deleted unless they are among the 100 most recent deployments. |
| Users | limit | unlimited | Managed through the dashboard. |
| Projects per account | limit | 100 | Not routinely increased. |

## Notes

- Cloudflare's Pages landing page says "For new static sites and full-stack applications, start with Cloudflare Workers" (Workers supports static assets, framework guides and Git-connected builds); see the cloudflare-workers skill (static-assets/migrate-from-pages). For more than 100 sites the source recommends Workers for Platforms (no project limit, supports static assets) or Workers Static Assets (paid plans: up to 500 Workers per account, each up to 100,000 static asset files). The Workers project limit (100 Free, 500 paid) is separate from the Pages limit.
- The page now says the limits apply by plan type (previously Free plan as the baseline); to request an increase where allowed, open **Settings** > **Limits** under **Manage account** in the Cloudflare dashboard (https://dash.cloudflare.com/?to=/:account/limits-usage), select **Request increase**, then choose the product and limit. If the product is listed but the limit is missing, select **Other** and describe the limit. If Cloudflare can increase the limit, it contacts you with next steps.
- Pages Functions requests count toward your Workers plan request quota and CPU limits. Subrequests from a Function to bindings such as KV or Durable Objects do not count as additional Workers requests, though each bound service has its own usage quotas and pricing. Pages supports the Workers Standard usage model.
- New Pages projects are rate-limited during your first 48 hours of use to prevent abuse; the block lifts automatically afterwards.

- When a deployment is deleted it disappears from the dashboard and API deployment list, its unique preview URL (`<hash>.<project>.pages.dev`) stops working, and you cannot roll back to it.
- Source: https://developers.cloudflare.com/pages/platform/limits/ (fetched 2026-12-23, cloudflare-docs 41582ade5)

## Related

- [Known issues](./known-issues.md)
- [Redirects](../configuration/redirects.md)
- [Headers](../configuration/headers.md)

---
source: https://developers.cloudflare.com/pages/
---

# Cloudflare Pages overview

Landing page for Cloudflare Pages: static and full-stack applications deployed to the Cloudflare global network, with a recommendation to use Workers for new static and full-stack applications.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/pages/get-started/c3/ (create a Pages project from the command line):

```
npm create cloudflare@latest -- --platform=pages
```

Deploy by connecting a Git provider, uploading prebuilt assets with Direct Upload, or using C3 from the command line.

## Notes

- Cloudflare's Pages landing page says "Start new projects with Workers" (the banner text now reads: "For new static sites and full-stack applications, start with Cloudflare Workers", pointing to static assets, framework guides, automatic configuration, Git-connected builds and the Pages to Workers migration guide). See the cloudflare-workers skill (static-assets/migrate-from-pages) for the migration guide and the Pages-versus-Workers compatibility matrix.
- Available on all plans. Features highlighted: Pages Functions (server-side code), Rollbacks, Redirects.
- Related products listed: Workers (Static Assets and Workers Builds), R2, D1, Zaraz. The landing page now links a "Migrate to Workers" card instead of the Framework guides card.
- Limits note on the landing page: 500 deploys per month on the Free plan (see Limits).
- This skill covers the Pages platform pages (configuration, get-started, how-to, limits). The Pages migration guides (Firebase, Netlify, Vercel, Workers Sites, Jekyll from GitHub Pages) and the Refactor a Worker guide were retired by the official docs and now redirect to the Workers migration guides (see the cloudflare-workers skill). Framework guides and Pages Functions are in the `framework-guides` and `functions` categories of this skill (see [overview.md](../framework-guides/overview.md) and [get-started.md](../functions/get-started.md)).
- Source: https://developers.cloudflare.com/pages/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [Get started with C3](./get-started-c3.md)
- [Get started with Direct Upload](./get-started-direct-upload.md)
- [Get started with Git integration](./get-started-git-integration.md)
- [Limits](./limits.md)
- [Known issues](./known-issues.md)

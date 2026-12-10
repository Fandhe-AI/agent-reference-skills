---
source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-hono-site/
---

# Hono

Hono on Pages: the official guide now redirects to the Hono Workers guides.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/pages/get-started/c3/ (scaffold a Pages project; with `--platform=pages` C3 offers only frameworks that support Pages):

```sh
npm create cloudflare@latest -- --platform=pages
```

## Notes

- Hono: the current official page is a navigation page (deploy a Hono web application or API to Workers). It points to the Workers guide (https://developers.cloudflare.com/workers/framework-guides/web-apps/more-web-frameworks/hono/ (web app) and https://developers.cloudflare.com/workers/framework-guides/apis/hono/ (API)) and, for an existing Pages project, to the Pages to Workers migration guide.
- The page's `canonical` is the Workers guide, and the previous Pages setup walkthrough (C3 flow, bindings, build settings) is no longer in the official page; this skill does not reproduce it. For new projects use the matching Workers guide; see cloudflare-workers framework-guides.
- The official page does not mention Framework presets; it only points to the Pages to Workers migration guide.
- The Hono framework API belongs to the hono skill.
- Source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-hono-site/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [overview.md](./overview.md)
- [static-html.md](./static-html.md)

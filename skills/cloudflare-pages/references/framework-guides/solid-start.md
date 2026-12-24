---
source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-solid-start-site/
---

# SolidStart

SolidStart on Pages: the official guide now redirects to the SolidStart Workers guide.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/pages/get-started/c3/ (scaffold a Pages project; with `--platform=pages` C3 offers only frameworks that support Pages):

```sh
npm create cloudflare@latest -- --platform=pages
```

## Notes

- SolidStart: the current official page is a navigation page (deploy a SolidStart application to Workers with Workers Static Assets). It points to the Workers guide (https://developers.cloudflare.com/workers/framework-guides/web-apps/more-web-frameworks/solid/) and, for an existing Pages project, to the Pages to Workers migration guide.
- The page's `canonical` is the Workers guide, and the previous Pages setup walkthrough (C3 flow, bindings, build settings) is no longer in the official page; this skill does not reproduce it. For new projects use the matching Workers guide; see cloudflare-workers framework-guides.
- SolidStart is not in the C3 list of frameworks that support Pages, so the scaffold command above is generic.
- The official page does not mention Framework presets; it only points to the Pages to Workers migration guide.
- Source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-solid-start-site/ (fetched 2026-12-23, cloudflare-docs 41582ade5)

## Related

- [overview.md](./overview.md)
- [qwik.md](./qwik.md)

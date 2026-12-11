---
source: https://developers.cloudflare.com/pages/framework-guides/deploy-an-angular-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-an-analog-site/
---

# Angular and Analog

Angular and Analog on Pages: both official guides now redirect to Workers guides.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/pages/get-started/c3/ (scaffold a Pages project; with `--platform=pages` C3 offers only frameworks that support Pages):

```sh
npm create cloudflare@latest -- --platform=pages
```

## Notes

- Angular: the current official page is a navigation page (deploy an Angular application to Workers with Workers Static Assets). It points to the Workers guide (https://developers.cloudflare.com/workers/framework-guides/web-apps/more-web-frameworks/angular/) and, for an existing Pages project, to Framework presets ([build-configuration.md](../configuration/build-configuration.md)) for build settings or to the Pages to Workers migration guide.
- Analog: the current official page is a navigation page (fullstack meta-framework for Angular, powered by Vite and Nitro). It points to the Workers guide (https://developers.cloudflare.com/workers/framework-guides/web-apps/more-web-frameworks/analog/) only.
- The page's `canonical` is the Workers guide, and the previous Pages setup walkthrough (C3 flow, bindings, build settings) is no longer in the official page; this skill does not reproduce it. For new projects use the matching Workers guide; see cloudflare-workers framework-guides.
- Source: https://developers.cloudflare.com/pages/framework-guides/deploy-an-angular-site/ ; https://developers.cloudflare.com/pages/framework-guides/deploy-an-analog-site/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [overview.md](./overview.md)
- [vue.md](./vue.md)

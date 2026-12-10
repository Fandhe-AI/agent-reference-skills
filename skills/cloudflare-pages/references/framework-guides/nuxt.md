---
source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-nuxt-site/
---

# Nuxt

Nuxt on Pages: the official guide now redirects to the Nuxt Workers guide.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/pages/get-started/c3/ (scaffold a Pages project; with `--platform=pages` C3 offers only frameworks that support Pages):

```sh
npm create cloudflare@latest -- --platform=pages
```

## Notes

- Nuxt: the current official page is a navigation page (deploy a Nuxt application to Workers with Workers Static Assets). It points to the Workers guide (https://developers.cloudflare.com/workers/framework-guides/web-apps/more-web-frameworks/nuxt/) and, for an existing Pages project, to Framework presets ([build-configuration.md](../configuration/build-configuration.md)) for build settings or to the Pages to Workers migration guide.
- The page's `canonical` is the Workers guide, and the previous Pages setup walkthrough (C3 flow, bindings, build settings) is no longer in the official page; this skill does not reproduce it. For new projects use the matching Workers guide; see cloudflare-workers framework-guides.
- Nuxt and Nitro APIs themselves are out of scope for this skill.
- Source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-nuxt-site/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [overview.md](./overview.md)
- [vue.md](./vue.md)

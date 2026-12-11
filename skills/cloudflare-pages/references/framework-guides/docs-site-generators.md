---
source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-docusaurus-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-a-vitepress-site/
---

# Docusaurus and VitePress

Documentation-site generators. The Docusaurus guide is now a pointer to the Docusaurus Workers guide; the VitePress guide still covers Pages.

## Signature / Usage

VitePress:

```
npx vitepress@latest init
```

Then install the dependency and create a `.gitignore`:

```
npm i -D vitepress@latest
```

```txt
node_modules
.vitepress/cache
.vitepress/dist
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Production branch | — | — | `main` |
| VitePress framework preset | — | — | *VitePress* |
| VitePress build command | — | — | `npx vitepress build` |
| VitePress build directory | — | — | `.vitepress/dist` |

## Notes

- For new projects Cloudflare recommends Workers; see cloudflare-workers framework-guides.
- Docusaurus: the current official page is a navigation page (`canonical` is the Docusaurus Workers guide, https://developers.cloudflare.com/workers/framework-guides/web-apps/more-web-frameworks/docusaurus/); for an existing project it points to Framework presets ([build-configuration.md](../configuration/build-configuration.md)) and the Pages to Workers migration guide. The previous C3 command and build settings are no longer on the page.
- VitePress: a note on the page says you can also deploy VitePress sites to Cloudflare Workers Static Assets (https://developers.cloudflare.com/workers/static-assets/) with Git-connected Workers Builds (https://developers.cloudflare.com/workers/ci-cd/builds/).
- VitePress: if setup fails, check local prerequisites in the VitePress guide (https://vitepress.dev/guide/getting-started#prerequisites).
- Docusaurus and VitePress themselves (Vite-based VitePress configuration belongs to the vite skill where relevant) are out of scope here.
- Source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-docusaurus-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-a-vitepress-site/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [python-generators.md](./python-generators.md)
- [node-static-generators.md](./node-static-generators.md)
- [overview.md](./overview.md)

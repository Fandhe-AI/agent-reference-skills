---
source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-react-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-a-preact-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-a-remix-site/
---

# React, Preact and Remix

Preact deploys as a static SPA with `dist` output. The React guide is now a pointer to the React + Vite Workers guide. Remix guidance points to Remix 3 or React Router on Workers.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/pages/get-started/c3/ (scaffold a Pages project; the React guide itself no longer contains a command):

```sh
npm create cloudflare@latest -- --platform=pages
```

Preact (no C3 command in the guide):

```sh
npm init preact
cd your-project-name
```

During Preact initialization, accept `Prerender app (SSG)?` to produce static HTML pages and assets for production builds, which suits Pages.

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Production branch | — | — | `main` (Preact) |
| Preact build command | — | — | `npm run build` |
| Preact build directory | — | — | `dist` |

## Notes

- For new projects Cloudflare recommends Workers; see cloudflare-workers framework-guides.
- React: the current official page is a navigation page (`canonical` is the React + Vite Workers guide, https://developers.cloudflare.com/workers/framework-guides/web-apps/react/); for an existing project it points to Framework presets ([build-configuration.md](../configuration/build-configuration.md)) and the Pages to Workers migration guide. The previous React C3 command and build settings are no longer on the page.
- Remix: the page now says to start a new Remix 3 application with the Remix 3 Workers guide (https://developers.cloudflare.com/workers/framework-guides/web-apps/remix/); for Remix v2 applications (successor React Router v7) use the React Router Workers guide (https://developers.cloudflare.com/workers/framework-guides/web-apps/react-router/) and the official Remix upgrade documentation (https://reactrouter.com/upgrading/remix). The Remix page contains no code or build settings.
- Preact: a note on the page says Vite-based Preact apps can be deployed directly to Cloudflare Workers (https://developers.cloudflare.com/workers/vite-plugin/) with Static Assets and server-side API routes.
- SPA rendering: by default Pages assumes a single-page application. See [serving-pages.md](../configuration/serving-pages.md).
- React, Preact and React Router APIs belong to the react, react-router and tanstack-start skills, not this one.
- Source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-react-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-a-preact-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-a-remix-site/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [overview.md](./overview.md)
- [vue.md](./vue.md)

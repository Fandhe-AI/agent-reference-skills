---
source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-hexo-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-an-eleventy-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-a-gatsby-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-an-emberjs-site/
---

# Hexo, Eleventy, Gatsby and Ember

Node.js-based static site generators and front-end build tools deployed through Git integration. The Gatsby guide is now a pointer to the Gatsby Workers guide; the Elder.js and Brunch guides were removed from the official docs.

## Signature / Usage

Hexo:

```sh
npm install hexo-cli -g
hexo init my-hexo-site
cd my-hexo-site
```

Eleventy:

```sh
git clone https://github.com/11ty/eleventy-base-blog.git my-blog-name
cd my-blog-name
npm install
```

Ember:

```sh
npm install -g ember-cli
npx ember new ember-quickstart --lang en
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Production branch | — | — | `main` (all guides) |
| Hexo build command | — | — | `npm run build` |
| Hexo build directory | — | — | `public` |
| Eleventy framework preset | — | — | *Eleventy* |
| Eleventy build command | — | — | `npx @11ty/eleventy` |
| Eleventy build directory | — | — | `_site` |
| Ember framework preset | — | — | *Ember.js* |
| Ember build command | — | — | `npx ember-cli build` |
| Ember build directory | — | — | `dist` |
| `NODE_VERSION` | — | — | Environment variable for Hexo themes or plugins needing a specific Node.js version (the guide's example is `22.23.4`, overriding the Build Image v3 default); set under **Settings** > **Variables and Secrets**. See [build-image.md](../configuration/build-image.md) |

## Notes

- For new projects Cloudflare recommends Workers; see cloudflare-workers framework-guides.
- Gatsby: the current official page is a navigation page (`canonical` is the Gatsby Workers guide, https://developers.cloudflare.com/workers/framework-guides/web-apps/more-web-frameworks/gatsby/); for an existing project it points to Framework presets ([build-configuration.md](../configuration/build-configuration.md)) and the Pages to Workers migration guide. The previous Gatsby starter command, build settings and the dynamic-routes proxy redirect example are no longer on the page.
- The Elder.js (`deploy-an-elderjs-site`) and Brunch (`deploy-a-brunch-site`) guides no longer exist in the official docs and were removed from this skill.
- Hexo, Eleventy and Ember pages each carry a note that you can also deploy to Cloudflare Workers Static Assets (https://developers.cloudflare.com/workers/static-assets/) with Git-connected Workers Builds (https://developers.cloudflare.com/workers/ci-cd/builds/). The Ember page carries the standard dashboard flow only.
- These generators are out of scope for this skill beyond the Cloudflare-side settings above.
- Source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-hexo-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-an-eleventy-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-a-gatsby-site/, https://developers.cloudflare.com/pages/framework-guides/deploy-an-emberjs-site/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [docs-site-generators.md](./docs-site-generators.md)
- [hugo-zola.md](./hugo-zola.md)
- [overview.md](./overview.md)

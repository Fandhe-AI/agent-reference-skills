---
source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-jekyll-site/
---

# Jekyll

Jekyll needs a committed `Gemfile`; Build Image v3 defaults to Ruby 3.4 and `RUBY_VERSION` is only needed to pin another Ruby.

## Signature / Usage

```sh
rbenv install <RUBY_VERSION> # For example, 3.4.4
gem install jekyll
jekyll new my-jekyll-site
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Production branch | — | — | `main` |
| Build command | — | — | `jekyll build` |
| Build directory | — | — | `_site` |
| `RUBY_VERSION` | — | — | Optional environment variable (example `3.4.4`) to pin a Ruby version instead of the Build Image v3 default; set under **Settings** > **Variables and Secrets** for both Production and Preview ([build-image.md](../configuration/build-image.md)) |

## Notes

- For new projects Cloudflare recommends Workers; see cloudflare-workers framework-guides.
- Pages reads your `Gemfile` and runs `bundle install`, so commit the `Gemfile` when migrating an existing project.
- Migrating from GitHub Pages: the official page now points to the Workers guide "Migrate from GitHub Pages to Workers" (https://developers.cloudflare.com/workers/static-assets/migration-guides/github-pages-to-workers/); the Pages-specific Jekyll migration page was removed from the official docs.
- A note on the page says you can also deploy Jekyll sites to Cloudflare Workers Static Assets (https://developers.cloudflare.com/workers/static-assets/) with Git-connected Workers Builds (https://developers.cloudflare.com/workers/ci-cd/builds/).
- Jekyll itself is out of scope for this skill.
- Source: https://developers.cloudflare.com/pages/framework-guides/deploy-a-jekyll-site/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [hugo-zola.md](./hugo-zola.md)
- [overview.md](./overview.md)

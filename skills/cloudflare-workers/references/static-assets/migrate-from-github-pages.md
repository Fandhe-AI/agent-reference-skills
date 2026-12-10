---
source: https://developers.cloudflare.com/workers/static-assets/migration-guides/github-pages-to-workers/
---

# Migrate from GitHub Pages to Workers

Migrate a static site or Jekyll site from GitHub Pages to Cloudflare Workers with Static Assets and Workers Builds.

## Signature / Usage

Jekyll sites: GitHub Pages preinstalls a default set of Jekyll plugins even when no `Gemfile` is present. If your Jekyll repository does not already contain a `Gemfile` and `Gemfile.lock`, create them so Workers Builds can install your dependencies. In your repository root, initialize a `Gemfile`:

```sh
bundle init
```

Add the `github-pages` gem to your `Gemfile`:

```ruby
source "https://rubygems.org"

gem "github-pages", group: :jekyll_plugins
```

Generate `Gemfile.lock` and commit both files:

```sh
bundle update
git add Gemfile Gemfile.lock
git commit -m "Add Gemfile for Jekyll build"
```

Create `wrangler.jsonc` in the root of your repository, pointing `assets.directory` to your site's output folder (for example `./_site` for Jekyll or `.` for plain HTML in the repository root):

```jsonc
{
	"name": "<your-project-name>",
	// Set this to today's date
	"compatibility_date": "2026-12-10",
	"assets": {
		"directory": "./_site"
	}
}
```

## Notes

- Plain HTML or JavaScript static sites: confirm your project's build command (if any) and static output directory (for example `dist`, `public`, `build`, or `.` for pre-built HTML files).
- If your site is a Single Page Application (SPA) rather than a static site, add `"not_found_handling": "single-page-application"` inside the `assets` object. If you have a custom `404.html` page, add `"not_found_handling": "404-page"` (see routing-single-page-application.md and routing-static-site-generation.md). Commit and push `wrangler.jsonc` to your GitHub repository.
- Connect the repository to Workers Builds (https://developers.cloudflare.com/workers/ci-cd/builds/#connect-a-new-worker) and set the Build command: Jekyll `bundle exec jekyll build`; plain HTML leave blank; other static site generators your framework build command (for example `npm run build` or `hugo`). Keep the default Deploy command (`npx wrangler deploy`) and select Save and Deploy. After the initial build, every push to your production branch deploys automatically and pull requests receive Preview URLs.
- Migrate your custom domain: Workers Custom Domains support domains whose DNS is managed by Cloudflare. Verify the deployed site on its `*.workers.dev` subdomain; in your GitHub repository settings under Pages, remove the custom domain so GitHub no longer serves it; in the Cloudflare dashboard under DNS > Records, remove the `CNAME` or `A` records pointing to `<your-username>.github.io` or GitHub Pages IP addresses; attach your domain to your Worker (https://developers.cloudflare.com/workers/configuration/routing/custom-domains/#add-a-custom-domain).
- Custom headers and redirects: see headers.md and redirects.md.
- Source: https://developers.cloudflare.com/workers/static-assets/migration-guides/github-pages-to-workers/ (cloudflare-docs production 9849621, fetched 2026-12-10)

## Related

- [Migrate from Pages](./migrate-from-pages.md)
- [Migrate from Firebase Hosting](./migrate-from-firebase.md)
- [Headers](./headers.md)
- [Redirects](./redirects.md)

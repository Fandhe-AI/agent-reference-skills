---
source: https://developers.cloudflare.com/workers/static-assets/migration-guides/firebase-to-workers/
---

# Migrate from Firebase Hosting to Workers

Migrate a static site or single-page application from Firebase Hosting to Cloudflare Workers with Static Assets.

## Signature / Usage

Check `firebase.json` for the `hosting.public` field, which specifies the build output directory Firebase deploys:

```json
{
	"hosting": {
		"public": "dist",
		"rewrites": [
			{
				"source": "**",
				"destination": "/index.html"
			}
		]
	}
}
```

Static site (Static Site Generation):

```jsonc
{
	"name": "<your-project-name>",
	// Set this to today's date
	"compatibility_date": "2026-12-10",
	"assets": {
		"directory": "<your-build-directory>"
	}
}
```

Single Page Application (matching a Firebase `**` -> `/index.html` rewrite):

```jsonc
{
	"name": "<your-project-name>",
	// Set this to today's date
	"compatibility_date": "2026-12-10",
	"assets": {
		"directory": "<your-build-directory>",
		"not_found_handling": "single-page-application"
	}
}
```

Deploy directly from your terminal:

```sh
npx wrangler deploy
```

## Notes

- If your Firebase Hosting project uses a supported web framework, review the Workers framework guides (../framework-guides/README.md) or run `wrangler deploy` to automatically detect your framework and generate a Workers configuration (../framework-guides/automatic-configuration.md).
- Find your build command in `package.json` (typically `npm run build` or a framework-specific command such as `ng build`). If `firebase.json` includes a catch-all rewrite to `/index.html`, your app is configured as a Single Page Application (SPA).
- Create `wrangler.jsonc` in the project root; replace `<your-project-name>` with your Worker name and `<your-build-directory>` with the `public` directory from `firebase.json`.
- If `firebase.json` defines custom HTTP headers or URL redirects, move them into `_headers` and `_redirects` files inside your static asset output directory (see headers.md and redirects.md).
- Connect and deploy with Workers Builds: push the repository (including `wrangler.jsonc`) to GitHub or GitLab, follow "Connect a new Worker" (https://developers.cloudflare.com/workers/ci-cd/builds/#connect-a-new-worker), set your Build command (for example `npm run build`), and keep the default Deploy command (`npx wrangler deploy`).
- Switch your custom domain: Workers Custom Domains support domains whose DNS is managed by Cloudflare. Verify the deployed Worker on its `*.workers.dev` subdomain; remove any Firebase Hosting `A`, `AAAA`, or `CNAME` records for the hostname in DNS > Records; attach the domain to your Worker (https://developers.cloudflare.com/workers/configuration/routing/custom-domains/#add-a-custom-domain); once traffic is serving from Workers, remove the old site from Firebase Hosting.
- Source: https://developers.cloudflare.com/workers/static-assets/migration-guides/firebase-to-workers/ (cloudflare-docs production 9849621, fetched 2026-12-10)

## Related

- [Migrate from Pages](./migrate-from-pages.md)
- [Migrate from GitHub Pages](./migrate-from-github-pages.md)
- [Single Page Application](./routing-single-page-application.md)
- [Static Site Generation and custom 404 pages](./routing-static-site-generation.md)

---
source: https://developers.cloudflare.com/pages/how-to/deploy-a-wordpress-site/
---

# Deploy a static WordPress site

Export a WordPress site with the Simply Static plugin and publish the ZIP to Pages with Direct Upload.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/pages/get-started/direct-upload/ (Wrangler alternative to the dashboard upload; Wrangler needs an unzipped folder, not a ZIP):

```sh
npx wrangler pages deploy <BUILD_OUTPUT_DIRECTORY>
```

Dashboard flow from the page: WordPress **Plugins** > **Add New** > install and activate **Simply Static**; **Simply Static** > **GENERATE STATIC FILES**; download the ZIP from the Activity Log; in Cloudflare **Create application** (if prompted), select the link at the bottom of the page to continue to Cloudflare Pages (**Get started** or **Continue to Pages**), **Drag and drop your files**, name the project (**Create project**), upload the ZIP (or unzipped folder), **Deploy site**.

## Notes

- Cloudflare's Pages landing page says "For new static sites and full-stack applications, start with Cloudflare Workers" (Workers supports static assets, framework guides and Git-connected builds); see the cloudflare-workers skill (static-assets/migrate-from-pages).
- The page notes that new static sites can also be deployed directly to Workers Static Assets.
- You need the Administrator account and permission to install plugins.
- Every change requires generating and uploading a new ZIP; automatic updates are not available with the free version of Simply Static.
- Not supported on the static site: WordPress forms, comments, and links to `/wp-admin` or similar internal routes.
- Follow-ups: move the WordPress instance to a custom domain or subdomain, run it locally or behind Cloudflare Access for contributors only, and downgrade hosting.
- Source: https://developers.cloudflare.com/pages/how-to/deploy-a-wordpress-site/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [Get started with Direct Upload](./get-started-direct-upload.md)
- [Custom domains](../configuration/custom-domains.md)

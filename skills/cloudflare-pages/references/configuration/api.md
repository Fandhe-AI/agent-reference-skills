---
source: https://developers.cloudflare.com/pages/configuration/api/
---

# REST API

Manage Pages projects, deployments and builds programmatically with the Cloudflare REST API.

## Signature / Usage

Create a custom API token with the **Cloudflare Pages** permission (Edit, or Read for read-only requests), then send it in the `Authorization` header.

List projects (`page` must be at least `1`, `per_page` accepts `1` to `10`; a larger `per_page` returns HTTP `400` error `8000024`). Adapted (not in the official docs): the official page renders this request with an `APIRequest` component (`GET /accounts/{account_id}/pages/projects`, `page: "2"`, `per_page: "10"`); the curl form below is equivalent.

```bash
curl "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/pages/projects?page=2&per_page=10" \
	--request GET \
	--header "Authorization: Bearer $CLOUDFLARE_API_TOKEN"
```

List deployments in a project:

```bash
curl "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/pages/projects/$PROJECT_NAME/deployments" \
	--request GET \
	--header "Authorization: Bearer $CLOUDFLARE_API_TOKEN"
```

Trigger a new build every hour from a Worker with a Cron Trigger (store the token as a secret named `API_TOKEN`; replace `{account_id}` and `{project_name}`):

```js
const endpoint =
	"https://api.cloudflare.com/client/v4/accounts/{account_id}/pages/projects/{project_name}/deployments";

export default {
	async scheduled(_, env) {
		const init = {
			method: "POST",
			headers: {
				"Content-Type": "application/json;charset=UTF-8",
				// Store the API token as a secret using the Workers dashboard or Wrangler:
				// https://developers.cloudflare.com/workers/wrangler/commands/workers/#secret
				Authorization: `Bearer ${env.API_TOKEN}`,
			},
		};

		await fetch(endpoint, init);
	},
};
```

Delete preview deployments older than `expirationDays`. Pages automatically deletes deployments older than 30 days (except the 100 most recent deployments and the current production deployment; see [Limits](../platform-howto/limits.md)). The latest deployment for a branch cannot be deleted:

```js
const endpoint =
	"https://api.cloudflare.com/client/v4/accounts/{account_id}/pages/projects/{project_name}/deployments";
const expirationDays = 7;

export default {
	async scheduled(_, env) {
		const init = {
			headers: {
				"Content-Type": "application/json;charset=UTF-8",
				// Store the API token as a secret using the Workers dashboard or Wrangler:
				// https://developers.cloudflare.com/workers/wrangler/commands/workers/#secret
				Authorization: `Bearer ${env.API_TOKEN}`,
			},
		};

		const response = await fetch(endpoint, init);
		const deployments = await response.json();

		for (const deployment of deployments.result) {
			// Skip production deployments so the live deployment is never deleted
			if (deployment.environment === "production") {
				continue;
			}

			// Check if the preview deployment is older than `expirationDays`
			if (
				(Date.now() - new Date(deployment.created_on)) / 86400000 >
				expirationDays
			) {
				// Delete the preview deployment (`force=true` also deletes aliased preview deployments)
				await fetch(`${endpoint}/${deployment.id}?force=true`, {
					method: "DELETE",
					headers: {
						"Content-Type": "application/json;charset=UTF-8",
						Authorization: `Bearer ${env.API_TOKEN}`,
					},
				});
			}
		}
	},
};
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Pages Read | token permission | — | Read access, for read-only requests. |
| Pages Write | token permission | — | Write access; grant **Cloudflare Pages** with **Edit** access on a custom token (**Create Custom Token** > **Get started**). |
| `$ACCOUNT_ID` | string | — | Account ID used in the URL path (see https://developers.cloudflare.com/fundamentals/account/find-account-and-zone-ids/). |
| `$PROJECT_NAME` | string | — | Pages project name used in the URL path. |

## Notes

- Cloudflare's Pages landing page says "For new static sites and full-stack applications, start with Cloudflare Workers" (Workers supports static assets, framework guides and Git-connected builds); see the cloudflare-workers skill (static-assets/migrate-from-pages).
- Deploy Hooks are the API-free way to trigger builds from a CMS.
- The `{account_id}` / `{project_name}` markers in the Worker examples are literal placeholders in the source; replace them (for example from `vars`) before deploying. Run the Workers with a Cron Trigger (see the cloudflare-workers skill).
- The delete example uses `expirationDays = 7` and skips production deployments.
- The delete example does not check `response.ok` and does not handle pagination; it processes only the deployments returned by a single list call.
- For build and deployment automation on Cloudflare Workers, see the Workers Builds API (cloudflare-wrangler / cloudflare-workers skills; https://developers.cloudflare.com/workers/ci-cd/builds/api-reference/).
- The third official example (a Worker that renders project status and preview links as HTML) is not reproduced here; it serves preview URLs to anyone who can reach the Worker, so protect such a Worker (for example with Cloudflare Access) before using it.
- Source: https://developers.cloudflare.com/pages/configuration/api/ (fetched 2026-12-10, cloudflare-docs 9849621)
- `wrangler pages deployment delete` deletes individual deployments from the command line (see the cloudflare-wrangler skill, commands/pages).

## Related

- [Deploy Hooks](./deploy-hooks.md)
- [Preview deployments](./preview-deployments.md)
- [Branch deployment controls](./branch-build-controls.md)

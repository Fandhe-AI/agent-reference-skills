---
source: https://developers.cloudflare.com/pages/how-to/add-custom-http-headers/
---

# Add custom HTTP headers

Use a Worker on the same custom domain to add, delete or change headers on responses from a Pages project, including Pages Functions responses.

## Signature / Usage

```js
export default {
	async fetch(request) {
		// This proxies your Pages application under the condition that your Worker script is deployed on the same custom domain as your Pages project
		const response = await fetch(request);

		// Clone the response so that it is no longer immutable
		const newResponse = new Response(response.body, response);

		// Add a custom header with a value
		newResponse.headers.append(
			"x-workers-hello",
			"Hello from Cloudflare Workers",
		);

		// Delete headers
		newResponse.headers.delete("x-header-to-delete");
		newResponse.headers.delete("x-header2-to-delete");

		// Adjust the value for an existing header
		newResponse.headers.set("x-header-to-change", "NewValue");

		return newResponse;
	},
};
```

Create a new Worker project (official step) and replace the contents of `src/index.ts` (or `src/index.js`) with the Worker code above. In TypeScript, type the handler parameter as `async fetch(request: Request)`:

```sh
npm create cloudflare@latest -- custom-headers-worker
```

Adapted (not in the official docs): `"$today"` (a docs placeholder) is replaced by a concrete date; set it to today's date.

```jsonc
{
	"$schema": "./node_modules/wrangler/config-schema.json",
	"name": "custom-headers-worker",
	"main": "src/index.ts",
	"compatibility_date": "2026-12-10",
	"workers_dev": false,
	"routes": [
		{
			"pattern": "example.com/*",
			"zone_name": "example.com"
		}
	]
}
```

```sh
npx wrangler deploy
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `main` | string | — | Worker entry file (`src/index.ts` or `src/index.js`). |
| `compatibility_date` | string | — | Set to today's date. |
| `workers_dev` | boolean | — | `false` here: the Worker runs only on the route. |
| `routes[].pattern` | string | — | Route on the custom domain of your Pages project. |
| `routes[].zone_name` | string | — | Zone (domain) name of that route. |

## Notes

- Cloudflare's Pages landing page says "For new static sites and full-stack applications, start with Cloudflare Workers" (Workers supports static assets, framework guides and Git-connected builds); see the cloudflare-workers skill (static-assets/migrate-from-pages).
- The Pages project must be connected to a custom domain. For static assets the simpler option is the `_headers` file; a Worker is for more advanced customization and is the way to change headers on Pages Functions responses.
- Responses are immutable; clone with `new Response(response.body, response)` before changing headers.
- The page now links Pages Functions middleware and, for new projects, Workers Static Assets as alternatives, and deploys the Worker from a project created with `npm create cloudflare@latest -- custom-headers-worker` (the earlier `custom-headers-example` template clone was removed, so no repository needs verifying).
- Dashboard deployment: **Workers & Pages** > create a new Worker, paste the header code, **Deploy**, then configure a route in the zone settings matching your Pages custom domain.
- The Workers docs have a ready-made security-headers example (https://developers.cloudflare.com/workers/examples/security-headers/).
- Source: https://developers.cloudflare.com/pages/how-to/add-custom-http-headers/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [Headers](../configuration/headers.md)
- [Custom domains](../configuration/custom-domains.md)

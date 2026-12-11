---
source: https://developers.cloudflare.com/d1/examples/d1-and-sveltekit/
---

# Query D1 from SvelteKit

Query D1 from a SvelteKit server endpoint on Cloudflare Workers via `env.DB` imported from `cloudflare:workers`, with the Cloudflare adapter applied in `vite.config.ts`.

Bind the database in the Wrangler configuration file:

```jsonc
{
	"d1_databases": [
		{
			"binding": "DB",
			"database_name": "my-database",
			"database_id": "<YOUR_DATABASE_ID>",
		},
	],
}
```

Local setup (generate binding types, apply the schema locally, start the dev server):

```sh
npm run cf-typegen
npx wrangler d1 execute my-database --local --file=./schema.sql
npm run dev
```

`schema.sql`:

```sql
DROP TABLE IF EXISTS users;
CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT);
INSERT INTO users (name) VALUES ('Alice'), ('Bob');
```

`src/routes/api/users/+server.ts`:

```ts
import { env } from "cloudflare:workers";
import type { RequestHandler } from "./$types";

export const GET: RequestHandler = async () => {
	try {
		const { results } = await env.DB.prepare(
			"SELECT * FROM users LIMIT 5",
		).run();
		return Response.json(results);
	} catch (error) {
		return Response.json(
			{ error: "Failed to fetch users" },
			{ status: 500 },
		);
	}
};
```

`vite.config.ts`:

```ts
import adapter from "@sveltejs/adapter-cloudflare";
import { sveltekit } from "@sveltejs/kit/vite";
import { defineConfig } from "vite";

export default defineConfig({
	plugins: [
		sveltekit({
			adapter: adapter(),
		}),
	],
});
```

## Notes

- Source: https://developers.cloudflare.com/d1/examples/d1-and-sveltekit/ (cloudflare-docs production `9849621`, retrieved 2026-12-10). The guide now targets Cloudflare Workers (SvelteKit Workers guide) instead of Pages; bindings come from `env` imported from `cloudflare:workers`, not `platform.env`, and `src/app.d.ts` / `svelte.config.js` are no longer part of the example. The earlier Adapted marker for `platform` no longer applies.
- To add the adapter to an existing project run `npm i -D @sveltejs/adapter-cloudflare`. With SvelteKit's file-based routing, `src/routes/api/users/+server.ts` is served at `/api/users`.
- Pages-based SvelteKit deployment: see the cloudflare-pages skill (https://developers.cloudflare.com/pages/framework-guides/deploy-a-svelte-kit-site/).
- Related: [D1 README](../references/d1/README.md), [prepared-statements](../references/d1/prepared-statements.md).

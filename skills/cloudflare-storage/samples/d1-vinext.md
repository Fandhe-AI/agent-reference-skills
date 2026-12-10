---
source: https://developers.cloudflare.com/d1/examples/d1-and-vinext/
---

# Query D1 from vinext

Query a D1 database from a vinext (Next.js on Vite and Cloudflare Workers) application by importing `env` from `cloudflare:workers` in React Server Components and Route Handlers.

Create the project and the database, then bind it in `cloudflare.config.ts`:

```sh
npm create vinext-app@latest -- my-d1-app
cf d1 create --name my-db
```

```ts
import { bindings, defineConfig, defineWorker } from "cf/config";

export default defineConfig({
	worker: defineWorker({
		// ...existing worker configuration
		env: {
			// ...existing bindings
			DB: bindings.d1({
				id: "<DATABASE_ID>",
				name: "my-db",
			}),
		},
	}),
});
```

Create a table and seed local data, then run `cf workers types` before a standalone type-check:

```sh
cf d1 raw <DATABASE_ID> --sql "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, email TEXT NOT NULL); INSERT INTO users (name, email) VALUES ('Ada Lovelace', 'ada@example.com');" --local
```

`app/page.tsx`:

```tsx
import { env } from "cloudflare:workers";

interface User {
	id: number;
	name: string;
	email: string;
}

export default async function UsersPage() {
	const { results } = await env.DB.prepare(
		"SELECT id, name, email FROM users LIMIT 10",
	).all<User>();

	return (
		<main>
			<h1>Users</h1>
			<ul>
				{results.map((user) => (
					<li key={user.id}>
						{user.name} ({user.email})
					</li>
				))}
			</ul>
		</main>
	);
}
```

`app/api/users/route.ts`:

Adapted (not in the official docs): `POST` requires a pre-shared `X-Custom-Auth-Key` header (compared with the `AUTH_KEY_SECRET` secret), rejects bodies over 4096 bytes (counted from the received stream, not only `Content-Length`), and validates `name` / `email` as bounded strings before the insert; replace the header check with your own authentication.

```ts
import { env } from "cloudflare:workers";
import { NextResponse } from "next/server";

export async function GET() {
	try {
		const { results } = await env.DB.prepare(
			"SELECT id, name, email FROM users LIMIT 10",
		).all();
		return NextResponse.json({ users: results });
	} catch {
		return NextResponse.json(
			{ error: "Failed to fetch users" },
			{ status: 500 },
		);
	}
}

export async function POST(request: Request) {
	// Authorize before any write (pre-shared secret set with `cf` / `wrangler secret`).
	if (request.headers.get("X-Custom-Auth-Key") !== env.AUTH_KEY_SECRET) {
		return NextResponse.json({ error: "Unauthorized" }, { status: 401 });
	}

	const MAX_BODY_BYTES = 4096;
	const declared = request.headers.get("content-length");
	if (declared !== null && Number(declared) > MAX_BODY_BYTES) {
		return NextResponse.json({ error: "Payload too large" }, { status: 413 });
	}

	// Count the bytes actually received; Content-Length may be absent (chunked) or wrong.
	const reader = request.body?.getReader();
	if (!reader) {
		return NextResponse.json({ error: "Invalid JSON" }, { status: 400 });
	}
	const chunks: Uint8Array[] = [];
	let received = 0;
	for (;;) {
		const { done, value } = await reader.read();
		if (done) break;
		received += value.byteLength;
		if (received > MAX_BODY_BYTES) {
			await reader.cancel();
			return NextResponse.json({ error: "Payload too large" }, { status: 413 });
		}
		chunks.push(value);
	}
	const bytes = new Uint8Array(received);
	let offset = 0;
	for (const chunk of chunks) {
		bytes.set(chunk, offset);
		offset += chunk.byteLength;
	}

	let body: unknown;
	try {
		body = JSON.parse(new TextDecoder().decode(bytes));
	} catch {
		return NextResponse.json({ error: "Invalid JSON" }, { status: 400 });
	}
	const { name, email } = (body ?? {}) as Record<string, unknown>;
	if (
		typeof name !== "string" ||
		typeof email !== "string" ||
		name.length === 0 ||
		name.length > 200 ||
		email.length === 0 ||
		email.length > 320
	) {
		return NextResponse.json(
			{ error: "name and email must be non-empty strings" },
			{ status: 400 },
		);
	}

	const result = await env.DB.prepare(
		"INSERT INTO users (name, email) VALUES (?, ?)",
	)
		.bind(name, email)
		.run();

	return NextResponse.json(
		{ id: result.meta.last_row_id, name, email },
		{ status: 201 },
	);
}
```

## Notes

- Source: https://developers.cloudflare.com/d1/examples/d1-and-vinext/ (cloudflare-docs production `9849621`, retrieved 2026-12-10). New example; the earlier Remix example (`d1-and-remix`) was removed upstream (the URL now redirects to the examples index).
- `@cloudflare/vite-plugin` runs the server environment inside the Workers runtime, so `env` from `cloudflare:workers` works without `getPlatformProxy()` or a custom Worker entrypoint. `npx vinext init` adds vinext to an existing Next.js project and configures `vite.config.ts` and `cloudflare.config.ts` for the Cloudflare CLI (`cf`).
- `id` is optional in `bindings.d1()` if you prefer `cf deploy` to provision the database automatically; provide it explicitly when targeting an existing database or running `cf d1` commands against it. Binding types are generated in `.cloudflare/types`; include that directory in `tsconfig.json`.
- Before deploying, apply your schema to the remote database with `cf d1 query <DATABASE_ID> --sql "..."` (without `--local`) or D1 migrations.
- Adapted from the official docs: the official `POST` handler inserts without authentication or body validation; the version above adds both (the body limit counts streamed bytes and cancels the read past 4096 bytes, since `Content-Length` can be absent or invalid). Declare `AUTH_KEY_SECRET` as a secret (and in your `Env` types) before deploying.
- Related: [D1 README](../references/d1/README.md), [prepared-statements](../references/d1/prepared-statements.md).

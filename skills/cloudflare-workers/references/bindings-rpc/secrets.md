---
source: https://developers.cloudflare.com/workers/configuration/secrets/
---

# Secrets

Secrets are a type of binding that attach encrypted text values (API keys, auth tokens) to a Worker. Values are not visible in Wrangler or the dashboard after being defined.

If the Worker calls AWS, Google Cloud, Anthropic, OpenAI, or any other OpenID Connect (OIDC) workload identity provider, use [federated credentials](../federated-credentials/overview.md) (`federated_credentials` or `oidc_tokens`) instead of storing static API keys as secrets. `federated_credentials` authenticates outbound requests outside the Worker's memory without exposing static keys or short-lived tokens to Worker code.

## Signature / Usage

Adapted (not in the official docs): the database client is created per request inside the handler instead of at the top level; see Notes.

```ts
import { env } from "cloudflare:workers";
import postgres from "postgres";

export default {
	async fetch(request: Request): Promise<Response> {
		// Create the database client per request using a secret
		const sql = postgres(env.DB_CONNECTION_STRING);
		try {
			const result = await sql`SELECT * FROM products;`;

			return new Response(JSON.stringify(result), {
				headers: { "Content-Type": "application/json" },
			});
		} finally {
			await sql.end();
		}
	},
};
```

Add or delete secrets with Wrangler (command details: cloudflare-wrangler skill):

```sh
npx wrangler secret put <KEY>
```

```sh
npx wrangler versions secret put <KEY>
```

```sh
npx wrangler deploy --secrets-file .env.production
```

```sh
npx wrangler secret delete <KEY>
```

Local development file (`.dev.vars` / `.env`, dotenv syntax):

```bash
SECRET_KEY="value"
API_TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"
```

## Notes

- Adapted from the official docs: the official example initializes the `postgres` client at module top level from a secret. A client cached in a global keeps stale credentials if the isolate is reused after a secret update and shares a connection across requests, so the example creates the client inside the handler and closes it with `sql.end()` in `finally`.
- Access via the `env` parameter of handlers, `import { env } from "cloudflare:workers"`, or `process.env` when Node.js compatibility is enabled. To the Worker, a secret is indistinguishable from an environment variable.
- `wrangler secret put` / `delete` create a new version and deploy it immediately; with gradual deployments use `wrangler versions secret put` / `delete` and then `wrangler versions deploy`. Wrangler versions before 3.73.0 require `--x-versions`.
- `--secrets-file` (on `wrangler deploy` or `wrangler versions upload`) takes a JSON or `.env` file, same formats as `wrangler secret bulk`, up to 100 secrets per bulk request for a single version. Secrets not in the file are preserved from the previous version.
- REST API uploads: you do not need to re-send secret values. Set `keep_bindings: ["secret_text"]` in `metadata`, or add an `inherit` binding with `version_id: "latest"` (https://developers.cloudflare.com/workers/configuration/multipart-upload-metadata/).
- Dashboard: Workers & Pages > your Worker > Settings > Variables and Secrets > Add (type Secret) > Deploy. Delete via Edit or the delete icon, then Deploy.
- Validation: the `secrets` configuration property (key spec: cloudflare-wrangler skill; https://developers.cloudflare.com/workers/wrangler/configuration/#secrets-configuration-property) declares required secret names; `wrangler deploy` and `wrangler versions upload` fail if any required secret is missing. Locally, Wrangler loads keys from `.dev.vars` or `.env` that are listed in `secrets.required` or that override an existing entry in `vars`; undeclared keys not in `secrets.required` or `vars` are excluded, and missing required secrets produce a warning.
- Do not use `vars` (plaintext) for sensitive information.
- Moving a value between a variable and a secret: variables and secrets share the same set of binding names, and a Worker version cannot define both with the same name. Adding a secret while a variable still uses that name fails with a binding-name conflict; deploying a variable with the same name as an existing secret does not fail, the variable replaces the secret and the secret is deleted. Renaming a binding also changes its `env` property, so code reading the old name receives `undefined` once the binding is removed. To change a variable to a secret (or the reverse): (1) create the new binding under a new name (for example an `API_TOKEN_SECRET` secret to replace an `API_TOKEN` variable; use a plaintext variable only for values safe to expose in configuration; if you use `secrets.required`, add the new name to that list); (2) update your code (`env.API_TOKEN` -> `env.API_TOKEN_SECRET`) and deploy; (3) remove the old binding after the new version works (and its name from `secrets.required` if it was a secret). Update your local secrets to the new name too.
- TypeScript types for optional secrets: `secrets.required` validates presence at deployment, so do not add an optional secret to that list just to generate its type. Declare optional secrets in your own interface that extends your generated `Env` (`interface AppEnv extends Env { OPTIONAL_API_TOKEN?: string; }`), use `AppEnv` in your handler, and check for `undefined` before use; this type does not create or load the secret. If `secrets.required` is set, undeclared keys in `.dev.vars` and `.env` are excluded unless they override an existing key in `vars`, so optional secrets outside `secrets.required` (and not in `vars`) are not loaded from local files; to test them with local files, use a local-only configuration without `secrets.required`.
- Use either `.dev.vars` or `.env`, not both: when Wrangler selects a `.dev.vars` (or `.dev.vars.<environment-name>`) file, it skips `.env` loading and does not read from `process.env`, including the automatic `process.env` lookup for `secrets.required`. Do not commit them; add `.dev.vars*` and `.env*` to `.gitignore`.
- Per-environment files `.dev.vars.<environment-name>` / `.env.<environment-name>`: for `.dev.vars.<environment-name>`, only that file is loaded and all secrets must be defined in it. For `.env`, all matching files merge; for default file selection each key takes the value from the highest-precedence file that defines it: `.env.<environment-name>.local` > `.env.<environment-name>` > `.env.local` > `.env`.
- Process variables: `CLOUDFLARE_LOAD_DEV_VARS_FROM_DOT_ENV="false"` disables loading from `.env` when no `.dev.vars` exists; `CLOUDFLARE_INCLUDE_PROCESS_ENV="true"` (with no `.dev.vars`) includes the whole process environment (set it only when no `.dev.vars` file is selected). With the `secrets` property, Wrangler automatically includes matching `secrets.required` keys from `process.env` only when it takes the enabled `.env` path, that is, when no `.dev.vars` (or `.dev.vars.<environment-name>`) file is selected and `CLOUDFLARE_LOAD_DEV_VARS_FROM_DOT_ENV` is not `"false"`; if a `.dev.vars` file is selected, shell values in `process.env` do not fill in missing keys, so add all required values to that file or switch to `.env` files.
- Per-Worker secrets differ from account-level Secrets Store secrets (https://developers.cloudflare.com/secrets-store/, binding: https://developers.cloudflare.com/secrets-store/integrations/workers/).
- Source: https://developers.cloudflare.com/workers/configuration/secrets/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)

## Related

- [environment-variables.md](./environment-variables.md)
- [bindings-overview.md](./bindings-overview.md)
- [../federated-credentials/overview.md](../federated-credentials/overview.md)

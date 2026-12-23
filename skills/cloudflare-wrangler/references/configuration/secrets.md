---
source: https://developers.cloudflare.com/workers/wrangler/configuration/#secrets
---

# Secrets and Local Dev Variables (`secrets`, `.dev.vars`, `.env`)

Secrets are a binding type for encrypted text values. The `secrets` configuration property declares required secret names; `.dev.vars` / `.env` hold local development values.

## Signature / Usage

```jsonc
{
	"secrets": {
		"required": ["API_KEY", "DB_PASSWORD"],
	},
}
```

```toml
[secrets]
required = [ "API_KEY", "DB_PASSWORD" ]
```

`.dev.vars` / `.env`:

```bash
SECRET_KEY="value"
API_TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9"
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `secrets.required` | `string[]` optional | Secret names that must be set to deploy the Worker. |

## Notes

- Type generation: when `secrets` is defined at any config level, `wrangler types` generates typed bindings from `secrets.required` and no longer infers names from `.dev.vars` or `.env`. Per-environment secrets are supported; each named environment produces its own interface and the aggregated `Env` type marks secrets appearing in only some environments as optional.
- Deploy: `wrangler deploy` and `wrangler versions upload` validate that all `secrets.required` are configured on the Worker; otherwise the command fails listing the missing secrets.
- Do not use `vars` for sensitive information; use secrets.
- Local files go in the same directory as the Wrangler configuration file. Choose `.dev.vars` or `.env` but not both: if `.dev.vars` exists, `.env` values are not included in `env`. When `secrets` is defined, keys listed in `secrets.required` or overriding an existing `vars` entry are loaded; other keys are excluded and missing required keys warn.
- Use dotenv syntax. Do not commit them: add `.dev.vars*` and `.env*` to `.gitignore`.
- Per-environment files: `.dev.vars.<environment-name>` or `.env.<environment-name>`, loaded ahead of the generic file. With `.dev.vars.<env>` present, only that file is loaded (all secrets must be defined per environment). `.env` files are merged; most specific wins: `.env.<environment-name>.local`, `.env.<environment-name>`, `.env.local`, `.env`.
- `CLOUDFLARE_LOAD_DEV_VARS_FROM_DOT_ENV="false"` disables loading from `.env` without a `.dev.vars`. `CLOUDFLARE_INCLUDE_PROCESS_ENV="true"` (with no `.dev.vars`) includes every process environment variable as a local dev variable; with the `secrets` property, matching `secrets.required` keys are read from `process.env` only when no `.dev.vars` is selected (see the last bullet).
- Secrets are non-inheritable and defined per environment; set remote ones with `wrangler secret put <KEY>` (with `--env`). Wrangler does not delete secrets unless you run `wrangler secret delete <key>`, with one exception: deploying a variable with the same name as an existing secret replaces the secret and deletes it (see "Move a value between a variable and a secret" below).
- This differs from Wrangler system env files (`.env` read by the CLI itself): see [system-environment-variables.md](./system-environment-variables.md), where `.env.<environment-name>` replaces rather than merges with `.env`.
- Docs quirk: the Environments page writes `wrangler secret put <KEY> -env`; the flag is `--env` / `-e`.
- Local files with `secrets.required`: Wrangler loads keys from `.dev.vars` or `.env` that are listed in `secrets.required` or that override an existing entry in `vars`; undeclared keys are excluded and missing required secrets warn. When Wrangler selects a `.dev.vars` (or `.dev.vars.<environment-name>`) file, it skips `.env` loading and does not read `process.env`, including the automatic `process.env` lookup for `secrets.required`; with no `.dev.vars` selected and `CLOUDFLARE_LOAD_DEV_VARS_FROM_DOT_ENV` not `"false"`, matching `secrets.required` keys are read from `process.env`.

### Move a value between a variable and a secret

Variables and secrets share binding names, and a Worker version cannot define both with the same name (adding a secret while a variable uses that name fails with a binding-name conflict). Deploying a variable with the same name as an existing secret does not fail: the variable replaces the secret and the secret is deleted. Renaming a binding also changes its `env` property. To change one into the other: (1) create the new binding under a new name (for example an `API_TOKEN_SECRET` secret replacing an `API_TOKEN` variable) and add it to `secrets.required` if used; (2) update code (`env.API_TOKEN` to `env.API_TOKEN_SECRET`) and deploy; (3) remove the old binding (and its name from `secrets.required`). Update local secrets to the new name too.

### Add TypeScript types for optional secrets

`secrets.required` validates presence at deployment, so do not add an optional secret to it just to generate its type. Declare optional secrets in your own interface that extends the generated `Env` and check for `undefined` before use; this type does not create or load the secret. If `secrets.required` is set, optional secrets outside it (and not in `vars`) are not loaded from `.dev.vars` or `.env`; use a local-only configuration without `secrets.required` to test them with local files.

```ts
interface AppEnv extends Env {
  OPTIONAL_API_TOKEN?: string;
}
```
- To call AWS, Google Cloud, Anthropic, OpenAI or another OIDC workload identity provider, the official page recommends Federated credentials (`federated_credentials` or `oidc_tokens`) instead of storing static API keys as secrets; see [bindings-identity.md](./bindings-identity.md).
- When uploading Worker code with the REST API, secret values need not be re-sent: set `keep_bindings: ["secret_text"]` in `metadata`, or add an `inherit` binding with `version_id: "latest"`.
- Source: https://developers.cloudflare.com/workers/configuration/secrets/ (cloudflare-docs production `71961e3`, fetched 2026-12-24)

## Related

- [environments.md](./environments.md)
- [system-environment-variables.md](./system-environment-variables.md)
- [bindings-misc.md](./bindings-misc.md)

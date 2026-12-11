# Cloudflare Workers

Deploy Hono to Cloudflare Workers. The app is the default export; the Worker runtime calls `app.fetch` automatically. The starter (`create-hono` template `cloudflare-workers`) uses Vite with `@cloudflare/vite-plugin` and the beta `cf` CLI; projects that use Wrangler are covered under "Using Wrangler".

## Signature / Usage

```ts
import { Hono } from 'hono'
const app = new Hono()

app.get('/', (c) => c.text('Hello Cloudflare Workers!'))

export default app
```

**Starter layout and run (the `dev` / `deploy` scripts of the template):**

```text
./
├── AGENTS.md // How a coding agent runs and checks the app.
├── cloudflare.config.ts // The Worker and its bindings.
├── package.json
├── src
│   └── index.ts // The Hono app.
├── tsconfig.json
└── vite.config.ts
```

```sh
npm create hono@latest my-app
cd my-app
npm i
npm run dev      # http://localhost:5173
npm run deploy
npx hono request /   # send a request without the server (Hono CLI)
```

**Bindings declared in `cloudflare.config.ts` (no ID is needed for local development):**

```ts
import { bindings, defineConfig } from 'cf/config'
import * as entrypoint from './src/index.ts' with { type: 'cf-worker' }

export default defineConfig({
  worker: {
    name: 'my-app',
    compatibilityDate: '2026-10-06',
    entrypoint,
    env: {
      MY_KV: bindings.kv(),
      MY_BUCKET: bindings.r2(),
      MY_NAME: bindings.text('Hono'),
    },
  },
})
```

The `typecheck` script writes the `Env` type from the config. Pass `Env` to `Hono` as generics and access the bindings in `c.env`:

```ts
const app = new Hono<{ Bindings: Env }>()

app.put('/upload/:key', async (c) => {
  const key = c.req.param('key')
  await c.env.MY_BUCKET.put(key, c.req.raw.body)
  return c.text(`Put ${key} successfully!`)
})
```

**Secrets:**

```ts
env: {
  API_TOKEN: bindings.secret(),
}
```

Put the value for local development in a `.dev.vars` file in the project root (do not commit it), then read `c.env.API_TOKEN`.

**Using variables in middleware** (for example Basic Auth credentials):

```ts
import { basicAuth } from 'hono/basic-auth'

const app = new Hono<{ Bindings: Env }>()

app.use('/auth/*', async (c, next) => {
  const auth = basicAuth({
    username: c.env.USERNAME,
    password: c.env.PASSWORD,
  })
  return auth(c, next)
})
```

**Module Worker with additional handlers:**

```ts
const app = new Hono()

export default {
  fetch: app.fetch,
  scheduled: async (batch, env) => {},
}
```

**Using Wrangler** (`wrangler.jsonc` project; the application code is the same):

```sh
wrangler types --env-interface CloudflareBindings
```

```ts
const app = new Hono<{ Bindings: CloudflareBindings }>()
```

```jsonc
"assets": { "directory": "public" }
```

## Notes

- The `cf` CLI is in beta and needs Node.js `^22.23.0`, `^24.22.0`, or `^26.12.0` (official page).
- Environment variables are accessed via `c.env`, not `process.env`. `process.env` needs the `nodejs_compat_populate_process_env` compatibility flag; `env` can also be imported from `cloudflare:workers`.
- With Wrangler: `wrangler dev` serves on `http://localhost:8787` and `wrangler deploy` deploys; bindings are declared in `wrangler.jsonc`; local variables go in `.dev.vars` or `.env`. Use `--env-interface` to avoid a name collision with Hono's built-in `Env` type. Static files use the Static Assets feature (`assets.directory`, e.g. `./public/static/hello.txt` is served as `/static/hello.txt`).
- CI/CD with Wrangler: store `CLOUDFLARE_API_TOKEN` (the **Edit Cloudflare Workers** token template) as a GitHub Actions repository secret and deploy with `cloudflare/wrangler-action`; the official page's workflow pins `actions/checkout@v4` and `cloudflare/wrangler-action@v3`, add `"main": "src/index.ts"` and `"minify": true` to `wrangler.jsonc`.
- Testing: the official page recommends `@cloudflare/vitest-plugin` (previously `@cloudflare/vitest-pool-workers`); see guides/testing.md and samples/testing.md. A plain `app.request('http://localhost/')` test also works.
- The official page changed on 2026-12-08 (Hono v5 GA) from the Wrangler-first setup (`wrangler.jsonc`, `npm run deploy` via Wrangler, port 8787) to the Vite + `cf` CLI starter above; the v4 era layout used `wrangler.toml` / `wrangler.jsonc`, `cf-typegen` and a Vite variant on a separate page (see cloudflare-workers-vite.md).
- Workers runtime APIs (handlers, bindings, compatibility flags) are in the cloudflare-workers skill; Wrangler CLI, wrangler.jsonc and the Cloudflare Vite plugin are in the cloudflare-wrangler skill.
- Source: https://hono.dev/docs/getting-started/cloudflare-workers (honojs/website@b82c004, retrieved 2026-12-10)

## Related

- [Basic](./basic.md)
- [Cloudflare Workers + Vite](./cloudflare-workers-vite.md)
- [Cloudflare Pages](./cloudflare-pages.md)

---
source: https://docs.aws.amazon.com/amplify/latest/userguide/astro-support.html
---

# Astro

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

Astro is a web framework for building content-focused websites. Amplify supports Astro through a dedicated adapter that provides access to backend features in your Astro apps.

### Why Astro \+ Amplify?

Astro and Amplify offer the following benefits when used together:
- **Content focus**: Astro’s partial hydration model suits content-heavy sites.
- **Performance**: Astro ships less JavaScript, which complements Amplify’s edge deployment.
- **Direct integration**: You can access the Amplify database and other capabilities directly in Astro.
- **Server-side rendering**: Amplify supports both static and server-side rendered Astro sites.

### Getting started

Start by creating a new Astro app:

```bash
# Create a new Astro app
npm create astro@latest my-astro-app
cd my-astro-app
```

When prompted, choose your preferred template. The "Empty" starter works for this example, but you can use any template.

Next, add Amplify to your existing Astro app:

```bash
# Add Amplify to your Astro app
aws amplifygen3 create
```

The `create` command detects that you’re using Astro and generates an `amplify.jsonc` file for your app. It then offers to install the Astro adapter, which the build requires. If you decline, or your shell can’t answer the prompt (as in an agent session or CI), `create` prints the steps instead. To accept without a prompt, add `--yes`.

To finish the adapter setup, do the following. If `create` already installed the adapter package, skip the install step.

1. Install the adapter:

   ```bash
   npm install @aws-amplifygen3/adapter-astro
   ```

1. In `astro.config.mjs`, import the adapter and add it to `defineConfig`:

   ```js
   import { defineConfig } from "astro/config"
   import amplify from "@aws-amplifygen3/adapter-astro"
   
   export default defineConfig({
     output: "server",
     adapter: amplify(),
   })
   ```

### Configuring Amplify for Astro

The generated `amplify.jsonc` file builds your app and writes the output to the `.amplify` directory:

```jsonc
{
  "name": "my-astro-app",
  "deploy": {
    "install": "npm ci",
    "build": "npm run build",
    "output_directory": ".amplify",
  },
}
```

### Configuring where middleware runs

To control which requests your middleware acts on, choose where it runs. Set the `middlewareMode` option of the adapter in `astro.config.mjs` to one of the following values:
- `classic` (default) – Your middleware runs inside your app’s server, for server-rendered routes only. For prerendered pages, it runs once at build time instead of on each request.
- `edge` – Your middleware runs in a separate compute function before every request, including requests for prerendered pages.

With `edge`, use the `middlewareMatch` option to choose which requests reach your middleware. Set it to one of the following values:
- `all` (default) – All requests reach your middleware, including requests for static files and optimized images. Use `all` when your middleware should run for every request.
- `routes` – Only requests for your app’s routes and for paths that don’t match a file reach your middleware. Requests for build assets, such as files in `/_astro/`, skip your middleware.

The following example runs your middleware in a separate compute function and skips requests for static files:

```js
import { defineConfig } from "astro/config"
import amplify from "@aws-amplifygen3/adapter-astro"

export default defineConfig({
  output: "server",
  adapter: amplify({
    middlewareMode: "edge",
    middlewareMatch: "routes",
  }),
})
```

Middleware that runs in a separate compute function has a shorter timeout than server-rendered routes. For the limit, see [Quotas](https://docs.aws.amazon.com/amplify/latest/userguide/quotas-chapter.html). To compare how middleware works across frameworks, see [Middleware](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-supported-features.html#ssr-supported-features-middleware).

### Using incremental static regeneration (ISR)

With incremental static regeneration (ISR), Amplify caches a server-rendered page at the edge and regenerates it after a time interval that you set. You can also remove pages from the cache on demand. ISR requires Astro 7 or later. On Astro 7 and later, the adapter configures the Astro cache provider for you, so you don’t configure anything in Amplify.

> [!NOTE]
> If you configure your own `cache.provider` in `astro.config.mjs`, Amplify uses your provider and doesn’t cache pages at the edge. To use Amplify ISR, remove `cache.provider` from your configuration.

#### Caching a page for a set time

To cache a server-rendered page, call `Astro.cache.set()` in the page. Set `maxAge` to the number of seconds that the cached page stays fresh. Set `swr` to the number of seconds after that when Amplify can still serve the cached page while it regenerates the page in the background. Use `tags` to group pages that you want to remove from the cache together.

The following example `src/pages/products/[id].astro` caches each product page for 60 seconds and serves the cached page for up to 10 more minutes while it regenerates:

```astro
---
export const prerender = false

const { id } = Astro.params

Astro.cache.set({
  maxAge: 60,
  swr: 600,
  tags: ["products", `product:${id}`],
})
---

<h1>Product {id}</h1>
```

Amplify doesn’t cache a response that sets a cookie. If a cached page sets a cookie, it renders on every request.

#### Removing pages from the cache on demand

To remove pages from the cache right away, call `cache.invalidate()` from a server endpoint. You can remove pages by tag or by path. The next request for a removed page renders a new version.

The following example `src/pages/api/products.ts` endpoint removes every page tagged `products` after a product changes:

```ts
import type { APIRoute } from "astro"

export const prerender = false

export const POST: APIRoute = async (context) => {
  // Update the product in your database here.

  await context.cache.invalidate({ tags: ["products"] })
  // To remove a single page instead:
  // await context.cache.invalidate({ path: "/products/1" })

  return new Response(null, { status: 204 })
}
```

To remove cached content from the console or the AWS CLI instead, see [Refresh cached content](https://docs.aws.amazon.com/amplify/latest/userguide/caching.html#caching-refresh). For ISR support across frameworks, see [ISR and on-demand revalidation](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-supported-features.html#ssr-supported-features-isr).

### Use a backend with Astro

If your app has an Amplify backend, your Astro code calls it with the client SDK, `@aws-amplifygen3/backend-client-js`. Amplify creates and runs the backend. You own and manage any database that you connect yourself. For those, see [Use integrations in Astro](https://docs.aws.amazon.com/amplify/latest/userguide/astro-support.html#astro-support-integrations) and [Working with a third-party database](https://docs.aws.amazon.com/amplify/latest/userguide/astro-support.html#astro-support-database). To add a backend and install the SDK, see [Amplify backend](https://docs.aws.amazon.com/amplify/latest/userguide/deploy-backend.html) and the [client SDK README](https://github.com/aws-amplifygen3/amplifygen3/blob/main/packages/client-sdk/js/README.md) on GitHub.

Each deployment and `aws amplifygen3 local run` set `AMPLIFY_BACKEND_URL` and `AMPLIFY_BACKEND_PUBLISHABLE_KEY` for your build and your dev server. Astro builds with Vite, so add a Vite `define` to `astro.config.mjs` that inlines both values into browser code:

```js
// astro.config.mjs
import { defineConfig } from "astro/config"
import amplify from "@aws-amplifygen3/adapter-astro"

export default defineConfig({
  output: "server",
  adapter: amplify(),
  vite: {
    define: {
      "import.meta.env.AMPLIFY_BACKEND_URL": JSON.stringify(process.env.AMPLIFY_BACKEND_URL ?? ""),
      "import.meta.env.AMPLIFY_BACKEND_PUBLISHABLE_KEY": JSON.stringify(process.env.AMPLIFY_BACKEND_PUBLISHABLE_KEY ?? ""),
    },
  },
})
```

Create one client on first use:

```ts
import { createClient } from '@aws-amplifygen3/backend-client-js'

let client: ReturnType<typeof createClient> | undefined

export function backend() {
  if (!client) {
    client = createClient(import.meta.env.AMPLIFY_BACKEND_URL, import.meta.env.AMPLIFY_BACKEND_PUBLISHABLE_KEY)
  }
  return client
}
```

Call `backend()` from a `<script>` in the page, which Astro bundles for the browser. Don’t call it from the frontmatter between the `---` lines, which runs on the server or at build time. In a server endpoint, `createClientFromEnv()` reads both variables from `process.env`. To read the signed-in user in server code, see [Server-side rendering](https://docs.aws.amazon.com/amplify/latest/userguide/backend-auth-server-side.html).

To develop locally, run `aws amplifygen3 local run`. It starts the local backend and runs your `dev` script, `astro dev`, with `--port` set to a free port from 4321, and the local backend trusts the origin that it prints. A dev server that you start with `npm run dev` gets neither variable, and the local backend doesn’t trust it.

### Use integrations in Astro

Amplify gives your app each integration’s connection details as environment variables, such as `BUCKET_NAME` for Amazon S3, `PGHOST` for Amazon Aurora DSQL, and `BEDROCK_MODEL_ID` for Amazon Bedrock. Each integration page lists its variables.

Read them with `process.env` in server code: server endpoints and the frontmatter of `.astro` pages that render on demand. Integration variables aren’t available in client scripts. To use a value in the browser, read it on the server and pass it down, for example as a prop or in the HTML that the page renders.

The following server endpoint queries Amazon Aurora DSQL on the server. Install the packages first:

```bash
npm install @aws/aurora-dsql-node-postgres-connector drizzle-orm pg
```

```ts
// src/pages/api/users.ts
import type { APIRoute } from "astro"
import { AuroraDSQLPool } from "@aws/aurora-dsql-node-postgres-connector"
import { drizzle } from "drizzle-orm/node-postgres"
import { sql } from "drizzle-orm"

const pool = new AuroraDSQLPool({
  host: process.env.PGHOST,
  user: process.env.PGUSER,
})

const db = drizzle({ client: pool })

export const GET: APIRoute = async ({ request }) => {
  const id = new URL(request.url).searchParams.get("id")
  const { rows } = await db.execute(sql`SELECT * FROM users WHERE id = ${id}`)
  return Response.json(rows)
}
```

This code works for the following reasons:
- The integration sets `PGHOST` and `PGUSER`. The Aurora DSQL connector reads them. Aurora DSQL has no password. The connector generates a short-lived IAM authentication token for each connection, and it refreshes the token for you.
- `sql` is a template tag from Drizzle. Drizzle turns the template into a query with parameters. A value in `${…}`, such as `id`, goes to the database as a parameter and not as part of the SQL text, so the value can’t change the query.
- `db.execute` sends the query through the connection pool and returns the rows.

If the browser must read a value, create a `custom` integration and give the variable a `PUBLIC_` prefix. For code that uses each service, see [Amazon Aurora DSQL](https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-aurora-dsql.html), [Amazon S3](https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-s3.html), and [Amazon Bedrock](https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-bedrock.html).

### Working with a third-party database

This section is for a database that Amplify doesn’t create, such as a Postgres database from a third-party provider, or a database in your VPC. For an Amazon Aurora DSQL cluster, see the example in [Use integrations in Astro](https://docs.aws.amazon.com/amplify/latest/userguide/astro-support.html#astro-support-integrations). If you use an Amplify backend, use the backend client library instead. See [Use a backend with Astro](https://docs.aws.amazon.com/amplify/latest/userguide/astro-support.html#astro-support-backend).

Connect the database to your app as a `custom` integration. Define the connection variables that the `postgres` library reads: `PGHOST`, `PGPORT`, `PGDATABASE`, `PGUSER`, and `PGPASSWORD`. Amplify reads the secret `PGPASSWORD` from a dotenv file, so the password doesn’t appear on the command line. Replace the values with your own, and connect the integration to the `preview` environment:

Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/environment-variables.html

> Don’t commit `.env` files to version control.

```bash
aws amplifygen3 integration connect custom --name my-database \
  --integ-env-var PGHOST=db.example.com \
  --integ-env-var PGPORT=5432 \
  --integ-env-var PGDATABASE=app \
  --integ-env-var PGUSER=app_user \
  --integ-secret-env-var PGPASSWORD --integ-secret-env-file .env.secrets \
  --env preview
```

A `custom` integration connects only to an environment whose role permissions mode is `full`.

You can use the same approach to connect to a database in your VPC. First connect your app to the VPC, as described in [Connect your app to private resources](https://docs.aws.amazon.com/amplify/latest/userguide/customize-your-app-vpc.html). Then set `PGHOST` to the private address of the database.

Then connect the integration to your other environments:

```bash
aws amplifygen3 integration connect --name my-database --env production
```

Create a server endpoint for database operations. The `postgres` library reads the `PG*` variables from `process.env`, so `postgres()` needs no arguments. The `sql` tag sends each `${…}` value to the database as a parameter, not as part of the SQL text:

```ts
// src/pages/api/notes.ts
import type { APIRoute } from "astro"
import postgres from "postgres"

const sql = postgres()

// Get notes
export const GET: APIRoute = async () => {
  const notes = await sql`select * from notes order by created_at desc`
  return Response.json({ notes })
}

// Add a new note
export const POST: APIRoute = async ({ request }) => {
  const { content } = await request.json()

  if (!content || typeof content !== "string") {
    return Response.json({ error: "Content is required" }, { status: 400 })
  }

  const [note] = await sql`
    insert into notes (content) values (${content}) returning *
  `
  return Response.json({ note }, { status: 201 })
}
```

The endpoint runs on demand, so the `GET` handler reads the current notes on each request.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/astro-support.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/astro-support.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/environment-variables.html (retrieved 2026-12-24): the warning about `.env` files is added before the example that uses `.env.secrets`.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; in-page links are written as absolute URLs of the source page; the wording is unchanged.

## Related

- [README](./README.md)
- [Frameworks](./frameworks.md)

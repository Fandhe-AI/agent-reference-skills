---
source: https://docs.aws.amazon.com/amplify/latest/userguide/nuxt-support.html
---

# Nuxt

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

Nuxt is a framework built on Vue.js for creating web applications. Amplify supports Nuxt through a dedicated adapter that integrates backend features into your Nuxt apps.

### Why Nuxt \+ Amplify?
- **Full-Stack Vue**: Combine Vue’s reactive UI with Amplify’s backend capabilities
- **File-Based Routing**: Use Nuxt’s automatic routing alongside Amplify’s backend features
- **Universal Rendering**: Use both server-side rendering (SSR) and static site generation (SSG)
- **Developer Experience**: Use hot module replacement, auto-imports, and direct backend access

### Getting started

Start by creating a new Nuxt app:

```bash
# Create a new Nuxt app
npm create nuxt@latest
```

Follow the prompts to set up your Nuxt app with your preferred configuration options.

Next, add Amplify to your existing Nuxt app:

```bash
# Add Amplify to your Nuxt app
aws amplifygen3 create
```

The `create` command detects that you’re using Nuxt and generates an `amplify.jsonc` file for your app. It then offers to install the Nuxt adapter, which the build requires. If you decline, or your shell can’t answer the prompt (as in an agent session or CI), `create` prints the steps instead. To accept without a prompt, add `--yes`.

To finish the adapter setup, do the following. If `create` already installed the adapter package, skip the install step.

1. Install the adapter as a development dependency:

   ```bash
   npm install -D @aws-amplifygen3/adapter-nuxt
   ```

1. In `nuxt.config.ts`, set the Nitro preset in `defineNuxtConfig`:

   ```ts
   export default defineNuxtConfig({
     nitro: { preset: '@aws-amplifygen3/adapter-nuxt/nitro.config' },
   })
   ```

### Configuring Amplify for Nuxt

The generated `amplify.jsonc` file builds your app and writes the output to the `.amplify` directory:

```jsonc
{
  "name": "my-nuxt-app",
  "deploy": {
    "install": "npm ci",
    "build": "npm run build",
    "output_directory": ".amplify",
  },
}
```

### Using incremental static regeneration (ISR)

With incremental static regeneration (ISR), Amplify caches a server-rendered page at the edge and regenerates it in the background after a time interval that you set. You don’t configure anything in Amplify. The adapter reads the `isr` and `swr` route rules in your `nuxt.config` file and sets the caching headers for you.

To cache a route with ISR, add a route rule with the number of seconds that the cached page stays fresh. The following example caches the products page for 60 seconds and every blog post for one hour:

```ts
export default defineNuxtConfig({
  nitro: { preset: '@aws-amplifygen3/adapter-nuxt/nitro.config' },
  routeRules: {
    '/products': { isr: 60 },
    '/blog/**': { swr: 3600 },
  },
})
```

After the interval passes, the next request still gets the cached page, and Amplify regenerates the page in the background. Later requests get the new page.

Note the following about ISR route rules on Amplify:
- The `isr` and `swr` rules work the same way. The adapter converts `swr` rules to `isr` rules.
- For a route with an `isr` or `swr` rule, the adapter sets the `Cache-Control` header. A `cache-control` value that you set in the `headers` rule for the same route is replaced.
- Nuxt doesn’t provide an API to revalidate a page on demand. To remove a page from the cache before its interval passes, see [Refresh cached content](https://docs.aws.amazon.com/amplify/latest/userguide/caching.html#caching-refresh).

For ISR support across frameworks, see [ISR and on-demand revalidation](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-supported-features.html#ssr-supported-features-isr).

### Use a backend with Nuxt

If your app has an Amplify backend, your Nuxt code calls it with the client SDK, `@aws-amplifygen3/backend-client-js`. Amplify creates and runs the backend. You own and manage any database that you connect yourself. For those, see [Use integrations in Nuxt](https://docs.aws.amazon.com/amplify/latest/userguide/nuxt-support.html#nuxt-support-integrations) and [Working with a third-party database](https://docs.aws.amazon.com/amplify/latest/userguide/nuxt-support.html#nuxt-support-database). To add a backend and install the SDK, see [Amplify backend](https://docs.aws.amazon.com/amplify/latest/userguide/deploy-backend.html) and the [client SDK README](https://github.com/aws-amplifygen3/amplifygen3/blob/main/packages/client-sdk/js/README.md) on GitHub.

Each deployment and `aws amplifygen3 local run` set `AMPLIFY_BACKEND_URL` and `AMPLIFY_BACKEND_PUBLISHABLE_KEY` for your build and your dev server. Nuxt reads them in `nuxt.config.ts` when the build or the dev server starts, and its server sends the public values with each page:

```ts
// nuxt.config.ts
export default defineNuxtConfig({
  nitro: { preset: '@aws-amplifygen3/adapter-nuxt/nitro.config' },
  runtimeConfig: {
    public: {
      amplifyBackendUrl: process.env.AMPLIFY_BACKEND_URL ?? '',
      amplifyBackendPublishableKey: process.env.AMPLIFY_BACKEND_PUBLISHABLE_KEY ?? '',
    },
  },
})
```

Create one client on first use, in a file in your app’s `composables/` folder, where Nuxt imports `useRuntimeConfig` and `backend` for you:

```ts
// composables/backend.ts
import { createClient } from '@aws-amplifygen3/backend-client-js'

let client: ReturnType<typeof createClient> | undefined

export function backend() {
  if (!client) {
    const { amplifyBackendUrl: url, amplifyBackendPublishableKey: key } = useRuntimeConfig().public
    client = createClient(url, key)
  }
  return client
}
```

Call `backend()` only from browser code, such as `onMounted` or an event handler. A page that Nuxt renders on the server has no browser session, so don’t call it while the page renders. In a server API route, `createClientFromEnv()` reads both variables from `process.env`. To read the signed-in user in server code, see [Server-side rendering](https://docs.aws.amazon.com/amplify/latest/userguide/backend-auth-server-side.html).

To develop locally, run `aws amplifygen3 local run`. It starts the local backend and runs your `dev` script with a free `PORT`, and the local backend trusts the origin that it prints. A dev server that you start with `npm run dev` gets neither variable, and the local backend doesn’t trust it.

### Use integrations in Nuxt

Amplify gives your app each integration’s connection details as environment variables, such as `BUCKET_NAME` for Amazon S3, `PGHOST` for Amazon Aurora DSQL, and `BEDROCK_MODEL_ID` for Amazon Bedrock. Each integration page lists its variables.

Read them with `process.env` in server code: Nuxt server API routes and server middleware. Integration variables aren’t available in client code. To use a value in the browser, read it in a server route, return it, and fetch it from your page.

The following server API route queries Amazon Aurora DSQL. Install the packages first:

```bash
npm install @aws/aurora-dsql-node-postgres-connector drizzle-orm pg
```

```ts
// server/api/users.get.ts
import { AuroraDSQLPool } from "@aws/aurora-dsql-node-postgres-connector"
import { drizzle } from "drizzle-orm/node-postgres"
import { sql } from "drizzle-orm"

const pool = new AuroraDSQLPool({
  host: process.env.PGHOST,
  user: process.env.PGUSER,
})

const db = drizzle({ client: pool })

export default defineEventHandler(async (event) => {
  const { id } = getQuery(event)
  const { rows } = await db.execute(sql`SELECT * FROM users WHERE id = ${id}`)
  return rows
})
```

This code works for the following reasons:
- The integration sets `PGHOST` and `PGUSER`. The Aurora DSQL connector reads them. Aurora DSQL has no password. The connector generates a short-lived IAM authentication token for each connection, and it refreshes the token for you.
- `sql` is a template tag from Drizzle. Drizzle turns the template into a query with parameters. A value in `${…}`, such as `id`, goes to the database as a parameter and not as part of the SQL text, so the value can’t change the query.
- `db.execute` sends the query through the connection pool and returns the rows.

If the browser must read a value, create a `custom` integration and pass the value to the client through a server route. For code that uses each service, see [Amazon Aurora DSQL](https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-aurora-dsql.html), [Amazon S3](https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-s3.html), and [Amazon Bedrock](https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-bedrock.html).

### Working with a third-party database

This section is for a database that Amplify doesn’t create, such as a Postgres database from a third-party provider, or a database in your VPC. For an Amazon Aurora DSQL cluster, see the example in [Use integrations in Nuxt](https://docs.aws.amazon.com/amplify/latest/userguide/nuxt-support.html#nuxt-support-integrations). If you use an Amplify backend, use the backend client library instead. See [Use a backend with Nuxt](https://docs.aws.amazon.com/amplify/latest/userguide/nuxt-support.html#nuxt-support-backend).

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

Create server API routes for database operations. The `postgres` library reads the `PG*` variables from `process.env`, so `postgres()` needs no arguments. The `sql` tag sends each `${…}` value to the database as a parameter, not as part of the SQL text:

```ts
// server/api/notes.get.ts
import postgres from "postgres"

const sql = postgres()

export default defineEventHandler(async () => {
  return await sql`select * from notes order by created_at desc`
})
```

```ts
// server/api/notes.post.ts
import postgres from "postgres"

const sql = postgres()

export default defineEventHandler(async (event) => {
  const { content } = await readBody(event)

  if (!content || typeof content !== "string") {
    throw createError({ statusCode: 400, message: "Content is required" })
  }

  const [note] = await sql`
    insert into notes (content) values (${content}) returning *
  `

  return note
})
```

Call these routes from your pages with `useFetch` or `$fetch`.

### Local development

The Amplify adapter runs only when Amplify builds your app, so the Nuxt development server doesn’t get your environment’s variables. To use them locally, download them to `.env`, the file that Nuxt reads in development. The file includes your integrations' variables, and it writes secrets with empty values, so fill those in yourself:

```bash
aws amplifygen3 var download .env --env preview
```

Then start the development server:

```bash
# Start development server
npm run dev
```

For an app with a backend, run `aws amplifygen3 local run` instead, which starts the local backend and your dev server with the backend’s URL and publishable key.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/nuxt-support.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/nuxt-support.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/environment-variables.html (retrieved 2026-12-24): the warning about `.env` files is added before the example that uses `.env.secrets`.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; in-page links are written as absolute URLs of the source page; the wording is unchanged.

## Related

- [README](./README.md)
- [Frameworks](./frameworks.md)

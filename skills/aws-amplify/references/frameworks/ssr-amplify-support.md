---
source: https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html
---

# Next.js

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

Next.js is a React framework built by Vercel that supports hybrid static and server rendering, TypeScript, smart bundling, and route prefetching. Amplify supports Next.js through a dedicated adapter that integrates backend capabilities into your Next.js apps.

### Why Next.js \+ Amplify?

Next.js with Amplify provides the following:
- **React Ecosystem**: Use the React component model you’re familiar with
- **Performance**: Use the image optimization, SSR, and ISR capabilities in Next.js
- **Developer Experience**: Get fast refresh, automatic routing, and type safety
- **Production Ready**: Build apps with the performance and security that production requires

### Getting started

Start by creating a new Next.js app:

```bash
# Create a new Next.js app
npm create next-app@latest
```

Follow the prompts to set up your Next.js app with your preferred configuration options.

Next, add Amplify to your existing Next.js app:

```bash
# Add Amplify to your Next.js app
aws amplifygen3 create
```

The `create` command does the following:

1. Detects that you’re using Next.js

1. Generates an `amplify.jsonc` file configured for Next.js

### Configuring Amplify for Next.js

Amplify supports Next.js through a single adapter that works across all supported Next.js versions (15.5.15 and later, with 16.2 and later recommended). The `create` command sets the adapter as the build command in `amplify.jsonc`, so you don’t install a separate package or change your `next.config` file.

The generated `amplify.jsonc` file runs the adapter at build time and writes the build output to the `.amplify` directory:

```jsonc
{
  "name": "my-nextjs-app",
  "deploy": {
    "install": "npm ci",
    "build": "npx @aws-amplifygen3/adapter-nextjs",
    "output_directory": ".amplify",
  },
}
```

### Using incremental static regeneration (ISR)

With incremental static regeneration (ISR), Amplify serves a cached page from edge locations and regenerates it after its revalidation period ends. You don’t configure ISR in Amplify. The adapter connects the Next.js cache to the Amplify edge cache, so the Next.js ISR APIs work as they do in Next.js. ISR works with both the App Router and the Pages Router.

#### Revalidating a page on a schedule

To regenerate a page at most once in a set number of seconds, export `revalidate` from the page. The following App Router code example regenerates the products page at most once every 60 seconds:

```tsx
// app/products/page.tsx
export const revalidate = 60

export default async function Page() {
  const res = await fetch("https://api.example.com/products")
  const products = await res.json()

  return (
    <ul>
      {products.map((product) => (
        <li key={product.id}>{product.name}</li>
      ))}
    </ul>
  )
}
```

#### Revalidating a page on demand

To refresh a page when its data changes, tag the data that the page fetches, and then call `revalidateTag` with that tag. The following code example tags the products data:

```tsx
// app/products/page.tsx
const res = await fetch("https://api.example.com/products", {
  next: { tags: ["products"] },
})
```

The following server action code example revalidates every page that uses data tagged `products`:

```ts
// app/actions.ts
"use server"

import { revalidateTag } from "next/cache"

export async function refreshProducts() {
  revalidateTag("products", "max")
}
```

How Amplify refreshes the page depends on your Next.js version:
- **Next.js 16.2 and later** – `revalidateTag` with a cache profile, such as `"max"`, marks the tagged pages as stale. Amplify keeps serving the cached page while it regenerates the page in the background. To expire the pages immediately, call `updateTag`, or call `revalidateTag` with `{ expire: 0 }`. The next request then waits for a new page.
- **Next.js 15.5.15 to 16.1** – Call `revalidateTag` with only the tag. Amplify expires the tagged pages immediately.

To revalidate by path instead of by tag, call `revalidatePath`, as the code examples in [Working with a third-party database](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html#ssr-amplify-support-database) show. You can also revalidate or purge tagged content from the console or the AWS CLI. For details, see [Refresh cached content](https://docs.aws.amazon.com/amplify/latest/userguide/caching.html#caching-refresh).

### Using middleware

Next.js middleware runs before Amplify serves cached content, so it can redirect, rewrite, or add headers on every matching request. It needs no additional configuration.

Use the file name that your Next.js version supports:
- `middleware.ts` works on all supported versions, with the default runtime.
- `proxy.ts` works on Next.js 16.2 and later. On an earlier version, a `proxy.ts` fails the build with `Node.js-runtime middleware is not supported by the OpenNext build path`. The same error happens when `middleware.ts` sets `runtime: "nodejs"`. Upgrade to Next.js 16.2 or later, or rename `proxy.ts` to `middleware.ts` and export `middleware`.

Keep the following in mind:
- Middleware has a shorter timeout than a server-rendered route: about 10 seconds, compared with 60 seconds for a function. A request that runs past the limit gets a `500` with an empty body. If your middleware waits for a slow outside call, set a timeout on the call and use a fallback, or make the call outside middleware. For the limits, see [Quotas](https://docs.aws.amazon.com/amplify/latest/userguide/quotas-chapter.html).
- Don’t use middleware as your only access check. Check the user in the server code that reads your data.
- Amplify skips a `headers()` rule in `next.config` that has a `has` or `missing` condition, and the build prints a warning that names the rule. To set a conditional header, set it in middleware. For more information, see [Set response headers](https://docs.aws.amazon.com/amplify/latest/userguide/custom-headers.html).
- If you use an Amplify backend and your middleware reads the session, write the session cookies back to the response. See [Write cookies back from middleware](https://docs.aws.amazon.com/amplify/latest/userguide/backend-auth-server-side.html#backend-auth-server-side-middleware).

### Use a backend with Next.js

If your app has an Amplify backend, your Next.js code calls it with the client SDK, `@aws-amplifygen3/backend-client-js`. Amplify creates and runs the backend. You own and manage any database that you connect yourself. For those, see [Use integrations in Next.js](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html#ssr-amplify-support-integrations) and [Working with a third-party database](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html#ssr-amplify-support-database). To add a backend and install the SDK, see [Amplify backend](https://docs.aws.amazon.com/amplify/latest/userguide/deploy-backend.html) and the [client SDK README](https://github.com/aws-amplifygen3/amplifygen3/blob/main/packages/client-sdk/js/README.md) on GitHub.

Each deployment and `aws amplifygen3 local run` set `AMPLIFY_BACKEND_URL` and `AMPLIFY_BACKEND_PUBLISHABLE_KEY` for your build and your dev server. Browser code gets them only through the `env` setting in `next.config.ts`:

```ts
// next.config.ts
export default {
  env: {
    AMPLIFY_BACKEND_URL: process.env.AMPLIFY_BACKEND_URL,
    AMPLIFY_BACKEND_PUBLISHABLE_KEY: process.env.AMPLIFY_BACKEND_PUBLISHABLE_KEY,
  },
}
```

Create one client on first use. Read both values with `!`, because without it the type check in `next build` fails:

```ts
import { createClient } from '@aws-amplifygen3/backend-client-js'

let client: ReturnType<typeof createClient> | undefined

export function backend() {
  if (!client) {
    client = createClient(process.env.AMPLIFY_BACKEND_URL!, process.env.AMPLIFY_BACKEND_PUBLISHABLE_KEY!)
  }
  return client
}
```

Call `backend()` only from browser code, such as an effect in `'use client'` code or an event handler. A page that renders on the server has no browser session, so don’t call it while the page renders. In server code, such as a route handler, `createClientFromEnv()` reads both variables from `process.env`. To read the signed-in user in server code, see [Server-side rendering](https://docs.aws.amazon.com/amplify/latest/userguide/backend-auth-server-side.html).

To develop locally, run `aws amplifygen3 local run`. It starts the local backend and runs your `dev` script, `next dev`, with a free `PORT` and `--hostname localhost`, and the local backend trusts the origin that it prints. A dev server that you start with `npm run dev` gets neither variable, and the local backend doesn’t trust it.

### Use integrations in Next.js

Amplify gives your app each integration’s connection details as environment variables, such as `BUCKET_NAME` for Amazon S3, `PGHOST` for Amazon Aurora DSQL, and `BEDROCK_MODEL_ID` for Amazon Bedrock. Each integration page lists its variables.

Read them with `process.env` in server code: Server Components, route handlers, and server actions. Integration variables aren’t available in client components. To use a value in the browser, read it on the server and pass it down as props.

The following route handler queries Amazon Aurora DSQL on the server. Install the packages first:

```bash
npm install @aws/aurora-dsql-node-postgres-connector drizzle-orm pg
```

```ts
// app/api/users/route.ts
import { AuroraDSQLPool } from "@aws/aurora-dsql-node-postgres-connector"
import { drizzle } from "drizzle-orm/node-postgres"
import { sql } from "drizzle-orm"

const pool = new AuroraDSQLPool({
  host: process.env.PGHOST,
  user: process.env.PGUSER,
})

const db = drizzle({ client: pool })

export async function GET(request: Request) {
  const id = new URL(request.url).searchParams.get("id")
  const { rows } = await db.execute(sql`SELECT * FROM users WHERE id = ${id}`)
  return Response.json(rows)
}
```

This code works for the following reasons:
- The integration sets `PGHOST` and `PGUSER`. The Aurora DSQL connector reads them. Aurora DSQL has no password. The connector generates a short-lived IAM authentication token for each connection, and it refreshes the token for you.
- `sql` is a template tag from Drizzle. Drizzle turns the template into a query with parameters. A value in `${…}`, such as `id`, goes to the database as a parameter and not as part of the SQL text, so the value can’t change the query.
- `db.execute` sends the query through the connection pool and returns the rows.

If the browser must read a value, create a `custom` integration and give the variable a `NEXT_PUBLIC_` prefix. For code that uses each service, see [Working with a third-party database](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html#ssr-amplify-support-database), [Amazon S3](https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-s3.html), and [Amazon Bedrock](https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-bedrock.html).

### Working with a third-party database

This section is for a database that Amplify doesn’t create, such as a Postgres database from a third-party provider, or a database in your VPC. For an Amazon Aurora DSQL cluster, see the example in [Use integrations in Next.js](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html#ssr-amplify-support-integrations). If you use an Amplify backend, use the backend client library instead. See [Use a backend with Next.js](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html#ssr-amplify-support-backend).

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

Create a server action for database operations. The `postgres` library reads the `PG*` variables from `process.env`, so `postgres()` needs no arguments. The `sql` tag sends each `${…}` value to the database as a parameter, not as part of the SQL text:

```ts
"use server"

import postgres from "postgres"
import { revalidatePath } from "next/cache"

const sql = postgres()

// Get notes
export async function getNotes() {
  return await sql`select * from notes order by created_at desc`
}

// Add a new note
export async function addNote(formData: FormData) {
  const content = formData.get("content")

  if (!content || typeof content !== "string") {
    throw new Error("Content is required")
  }

  await sql`insert into notes (content) values (${content})`

  // Revalidate the notes page to show new note
  revalidatePath("/notes")
}
```

Call `getNotes` from a Server Component, and call `addNote` from a form `action`. The `revalidatePath` call refreshes the page after the write.

### API routes with Amplify

Create a REST API for your notes:

```ts
import postgres from "postgres"
import type { NextRequest } from "next/server"

const sql = postgres()

// GET all notes
export async function GET(request: NextRequest) {
  const notes = await sql`select * from notes order by created_at desc`

  return Response.json({ notes })
}

// POST a new note
export async function POST(request: NextRequest) {
  const { content } = await request.json()

  if (!content) {
    return Response.json({ error: "Content is required" }, { status: 400 })
  }

  const [note] = await sql`
    insert into notes (content) values (${content}) returning *
  `

  return Response.json({ note }, { status: 201 })
}
```

### Local development

The Amplify adapter runs only when Amplify builds your app, so the Next.js development server doesn’t get your environment’s variables. To use them locally, download them to `.env.local`. The file includes your integrations' variables, and it writes secrets with empty values, so fill those in yourself:

Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/environment-variables.html

> Don’t commit `.env` files to version control.

```bash
aws amplifygen3 var download .env.local --env preview
```

Then start the development server:

```bash
# Start development server
npm run dev
```

For an app with a backend, run `aws amplifygen3 local run` instead, which starts the local backend and your dev server with the backend’s URL and publishable key.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/environment-variables.html (retrieved 2026-12-24): the warning about `.env` files is added before the examples that use `.env.secrets` or `.env.local`.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; in-page links are written as absolute URLs of the source page; the wording is unchanged.

## Related

- [README](./README.md)
- [Frameworks](./frameworks.md)
- [Tutorial: Deploy a Next.js app](../getting-started/getting-started-next.md)

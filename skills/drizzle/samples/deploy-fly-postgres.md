---
source: https://orm.drizzle.team/docs/tutorials/node-fly-pg
---

# Deploy: Node.js + Fly.io Managed Postgres

A Node.js server using Drizzle Postgres, deployed on Fly.io with migrations applied by a release command.

```json
{
  "name": "drizzle-fly-example",
  "private": true,
  "type": "module",
  "scripts": {
    "start": "tsx server.ts",
    "migrate": "tsx migrate.ts"
  }
}
```

```bash
npm install drizzle-orm@rc tsx
npm install -D drizzle-kit@rc
```

`schema.ts` and `drizzle.config.ts`:

```ts
import * as p from "drizzle-orm/pg-core";

export const messagesTable = p.pgTable("messages", {
  id: p.integer().primaryKey(),
  body: p.text().notNull(),
});
```

```ts
import { defineConfig } from "drizzle-kit";

export default defineConfig({
  schema: "./schema.ts",
  out: "./migrations",
  dialect: "postgresql",
  dbCredentials: {
    url: process.env.DATABASE_URL!,
  },
});
```

Generate the migrations (no database connection needed; commit the `migrations` directory):

```bash
npx drizzle-kit generate
```

`migrate.ts`, run before each release:

```ts
import { drizzle } from "drizzle-orm/postgres";
import { migrate } from "drizzle-orm/postgres/migrator";
import { messagesTable } from "./schema";

const db = drizzle(process.env.DATABASE_URL!);

try {
  await migrate(db, { migrationsFolder: "./migrations" });
  await db
    .insert(messagesTable)
    .values({ id: 1, body: "Hello from Fly.io" })
    .onConflictDoNothing();
} finally {
  await db.$client.end();
}
```

`server.ts`:

```ts
import { createServer } from "node:http";
import { eq } from "drizzle-orm";
import { drizzle } from "drizzle-orm/postgres";
import { messagesTable } from "./schema";

const db = drizzle({
  connection: {
    url: process.env.DATABASE_URL!,
    idleTimeoutMillis: 300_000,
  },
});

createServer(async (req, res) => {
  if (req.url !== "/") {
    res.writeHead(404).end();
    return;
  }
  try {
    const rows = await db
      .select()
      .from(messagesTable)
      .where(eq(messagesTable.id, 1));
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify(rows));
  } catch (err) {
    console.error(err);
    res.writeHead(503).end("Database unavailable");
  }
}).listen(8080, "0.0.0.0");
```

`Dockerfile` and `.dockerignore`:

```dockerfile
FROM node:22-slim
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --omit=dev
COPY schema.ts migrate.ts server.ts ./
COPY migrations ./migrations
USER node
EXPOSE 8080
CMD ["npm", "start"]
```

```plaintext
node_modules
.env
```

Create the app and the database:

```bash
fly auth login
fly launch --db=mpg --no-deploy --internal-port 8080
```

Add the release command to the generated `fly.toml`, then deploy and verify:

```toml
[deploy]
  release_command = "npm run migrate"
```

```bash
fly deploy
```

```bash
fly apps open
```

```bash
fly logs --no-tail
```

To use Drizzle Studio from your machine, open a proxy and keep it running in a separate terminal.

Adapted (not in the official docs): the placeholder is quoted so that the shell does not read `<` and `>` as redirections.

```bash
fly mpg list
fly mpg proxy "<cluster-id>"
```

Set `DATABASE_URL` in `.env` to the value `fly launch` printed, with the host replaced by `localhost:16380`:

```env
DATABASE_URL=postgresql://fly-user:password@localhost:16380/fly-db
```

Then start Studio:

```bash
npx drizzle-kit studio
```

## Notes

- Managed Postgres is billed monthly. Check the Postgres line in the launch summary before you confirm. The Basic plan costs $38 a month, and the Developer plan costs $4. Storage on Basic and larger plans is extra, and you are billed while the cluster exists, including when it is paused (https://docs.fly.io/postgres/developer-plan).
- Adapted: `<cluster-id>` is quoted in the proxy command; replace it with an ID from `fly mpg list`.
- `drizzle.config.ts` needs no `dotenv` import: the `drizzle-kit` 1.0.0-rc.6 CLI bundles `dotenv` and loads `.env` from the current directory when it starts (`bin.js`). `migrate.ts` and `server.ts` do not load `.env`; on Fly.io they get `DATABASE_URL` from the app secrets.
- `fly launch` prints the `DATABASE_URL` value. Do not store it in a file tracked by git: add `.env` to `.gitignore` so the password stays out of git.
- `tsx` is a regular dependency because the production image runs the TypeScript files with it; Drizzle Kit is a dev dependency and stays out of the image.
- The fixed `id` with `onConflictDoNothing()` keeps later deploys from inserting the example row again. A failed migration stops the deploy and the running version stays up.
- The server closes pool connections idle for 5 minutes, before Fly.io's proxy closes them (Fly.io client recommendations).
- Fly.io recommends the direct URL (`direct.<cluster>.flympg.net`) for migrations, because the pooled URL goes through PgBouncer (https://docs.fly.io/postgres/client-configuration). If your `DATABASE_URL` is the pooled one, store the direct URL as a separate secret such as `DIRECT_DATABASE_URL` and read `process.env.DIRECT_DATABASE_URL ?? process.env.DATABASE_URL` in `migrate.ts`.
- If the pool mode of the cluster is Transaction, also set `pooler: true` in the `server.ts` connection: `drizzle-orm@1.0.0-rc.6` does not detect a Fly.io pooler from its host name.
- Drizzle Postgres does not use TLS unless the URL has `sslmode` or `ssl` is set. The connection stays on the private network of Fly.io.
- Fly.io also recommends a maximum connection lifetime of 600 seconds. `drizzle-orm@1.0.0-rc.6` has no such pool option, so Fly.io's proxy can still close a long-lived connection.
- Source: https://orm.drizzle.team/docs/tutorials/node-fly-pg (docs repo commit db7f140, retrieved 2026-12-23; transcribed from `tutorials/node-fly-pg.mdx`)

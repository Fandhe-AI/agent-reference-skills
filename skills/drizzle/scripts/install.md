---
source: https://orm.drizzle.team/docs/get-started-postgresql, https://orm.drizzle.team/docs/connect-neon, https://orm.drizzle.team/docs/connect-vercel-postgres
---

# install

> **警告**: 無印 `npm i drizzle-orm` は現行安定版 v0.45.4（drizzle-kit は 0.31.11）がインストールされ、本スキルが記述する `1.0.0-rc.6` 系のコマンド・設定オプションとは一致しない。本スキルの内容に従う場合は必ず `@rc` タグを付けてインストールする。

Package installation commands for `drizzle-orm` / `drizzle-kit` (1.0.0-rc.6) with each PostgreSQL driver.

## Drizzle Postgres (bundled driver)

Corrected: the example below uses `ssl: 'verify-full'`; the official example uses `ssl: 'require'`, which encrypts but does not verify the server certificate (`rejectUnauthorized: false` in `drizzle-orm@1.0.0-rc.6`) and overrides a stricter `sslmode` in the URL. For a private CA, pass Node TLS options such as `ssl: { ca }`.

The driver ships inside `drizzle-orm`; no separate driver package (official recommendation for new projects).

```sh
npm i drizzle-orm@rc
npm i -D drizzle-kit@rc
```

```ts
import { drizzle } from 'drizzle-orm/postgres';

const db = drizzle({
  connection: {
    url: process.env.DATABASE_URL!,
    ssl: 'verify-full',
    max: 10, // pool size
  },
});

const result = await db.execute('select 1');
```

## node-postgres

```sh
npm i drizzle-orm@rc pg
npm i -D drizzle-kit@rc @types/pg
```

```ts
// Make sure to install the 'pg' package
import { drizzle } from 'drizzle-orm/node-postgres';

const db = drizzle(process.env.DATABASE_URL);

const result = await db.execute('select 1');
```

## postgres.js

```sh
npm i drizzle-orm@rc postgres
npm i -D drizzle-kit@rc
```

```ts
import { drizzle } from 'drizzle-orm/postgres-js';

const db = drizzle(process.env.DATABASE_URL);

const result = await db.execute('select 1');
```

## Neon serverless driver

Not required with Drizzle Postgres (`drizzle-orm/postgres/neon-http` / `neon-ws`), which needs no package beyond `drizzle-orm`.

```sh
npm i drizzle-orm@rc @neondatabase/serverless
npm i -D drizzle-kit@rc
```

```ts
// Make sure to install the '@neondatabase/serverless' package
import { drizzle } from 'drizzle-orm/neon-http';

const db = drizzle(process.env.DATABASE_URL);

const result = await db.execute('select 1');
```

## Vercel Postgres

Not required with Drizzle Postgres, which connects with `drizzle-orm` alone; `@vercel/postgres` is deprecated on npm.

```sh
npm i drizzle-orm@rc @vercel/postgres
npm i -D drizzle-kit@rc
```

```ts
import { drizzle } from 'drizzle-orm/vercel-postgres';

const db = drizzle();

const result = await db.execute('select 1');
```

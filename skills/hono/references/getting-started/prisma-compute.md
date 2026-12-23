# Prisma Compute

A hosting platform for TypeScript applications that runs them on Bun, so a Hono app written for Bun works without an adapter. The app is described with Prisma Composer and deployed by the Prisma CLI.

## Signature / Usage

Requires Bun, Node.js 22.18 or later (for the Prisma CLI) and a Prisma account. Create the project (select the `bun` template), add the packages, and set `type` and a `build` script:

```sh
bun create hono@latest my-app
```

```sh
cd my-app
bun add @prisma/composer @prisma/composer-prisma-cloud
bun add -d prisma
```

```json
{
  "type": "module",
  "scripts": {
    "dev": "bun run --hot src/index.ts",
    "build": "bun build src/index.ts --target=bun --outfile dist/server.mjs"
  }
}
```

Replace `compilerOptions` in `tsconfig.json`:

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "Preserve",
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "noEmit": true,
    "strict": true,
    "skipLibCheck": true,
    "types": ["bun"],
    "jsx": "react-jsx",
    "jsxImportSource": "hono/jsx"
  }
}
```

`src/service.ts`:

```ts
import node from '@prisma/composer/node'
import { compute } from '@prisma/composer-prisma-cloud'

export default compute({
  name: 'api',
  deps: {},
  build: node({
    module: import.meta.url,
    entry: '../dist/server.mjs',
  }),
})
```

`module.ts` (the module name, `my-app` here, becomes the project name):

```ts
import { module } from '@prisma/composer'
import apiService from './src/service.ts'

export default module('my-app', ({ provision }) => {
  provision(apiService)
})
```

`prisma.config.ts`:

```ts
import { defineConfig as composer } from '@prisma/composer/config'
import { nodeBuild } from '@prisma/composer/node/control'
import {
  prismaCloud,
  prismaState,
} from '@prisma/composer-prisma-cloud/control'
import { definePrismaConfig } from 'prisma/config'

export default definePrismaConfig({
  composer: composer({
    entry: './module.ts',
    extensions: [
      prismaCloud({ region: 'eu-central-1' }),
      nodeBuild(),
    ],
    state: prismaState(),
  }),
})
```

`src/index.ts`:

```ts
import { Hono } from 'hono'
import service from './service.ts'

const app = new Hono()

app.get('/', (c) => {
  return c.text('Hello Prisma Compute!')
})

Bun.serve({
  port: service.port(),
  hostname: '0.0.0.0',
  fetch: app.fetch,
})
```

Sign in, then build and deploy (`deploy` does not build):

```sh
npx prisma auth login
```

```sh
bun run build
npx prisma deploy
```

To add a Prisma Postgres database, declare it in `src/service.ts` and provision it in `module.ts`:

```ts
import node from '@prisma/composer/node'
import { compute, rawPostgres } from '@prisma/composer-prisma-cloud'

export default compute({
  name: 'api',
  deps: { db: rawPostgres() },
  build: node({
    module: import.meta.url,
    entry: '../dist/server.mjs',
  }),
})
```

```ts
import { module } from '@prisma/composer'
import { rawPostgres } from '@prisma/composer-prisma-cloud'
import apiService from './src/service.ts'

export default module('my-app', ({ provision }) => {
  const db = provision(rawPostgres({ name: 'database' }))
  provision(apiService, { deps: { db } })
})
```

## Options / Props

| Name | Description |
|------|-------------|
| `service.port()` | Port to listen on |
| `hostname: '0.0.0.0'` | Required so that Prisma Compute can reach the server |
| `deps: { db: rawPostgres() }` | Declares a Prisma Postgres database; `service.load()` returns its connection string as `db.url` |

## Notes

- Add `dist`, `.prisma-composer` and `.alchemy` to `.gitignore`.
- Prisma Compute suspends an idle service and open database connections are then unusable; the official database example opens a connection per request and closes it instead of keeping a pool.
- A service with a database dependency is run locally with `npx prisma dev` (after `bun run build`) instead of `bun run dev`.
- Source: https://hono.dev/docs/getting-started/prisma-compute (honojs/website@7b9e9a7, retrieved 2026-12-23)

## Related

- [Bun](./bun.md)

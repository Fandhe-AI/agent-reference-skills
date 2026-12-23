---
source: https://orm.drizzle.team/docs/graphql
---

# drizzle-graphql

Builds a GraphQL server schema (queries, mutations, types) directly from a Drizzle schema in one line, compatible with Apollo Server, GraphQL Yoga, or any standard `graphql` SDK consumer.

## Signature / Usage

Warning: this example is for `drizzle-orm` v0. `drizzle-graphql` 0.8.5 does not work with the `drizzle-orm@1.0.0-rc.6` that this skill describes (see Notes).

```ts
import { buildSchema } from 'drizzle-graphql';
import { drizzle } from 'drizzle-orm/...';
import { createYoga } from 'graphql-yoga';
import { createServer } from 'node:http';

import * as dbSchema from './schema';

const db = drizzle({ schema: dbSchema });
const { schema } = buildSchema(db);

const yoga = createYoga({ schema });
const server = createServer(yoga);
server.listen(4000);
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `buildSchema(db)` | function | `drizzle-orm` v0 only. Returns `{ schema, entities }`; `schema` is a ready `GraphQLSchema`, `entities` exposes generated `queries` / `mutations` / `types` / `inputs` for custom composition |

## Notes

- Requires `drizzle-orm` >= `0.30.9` according to the official page, but only the v0 line works.
- Checked against the published packages (source only, not run): `buildSchema()` in `drizzle-graphql` 0.8.5, the latest version on npm on 2026-12-23, reads `db._.fullSchema` and throws "Schema not found in drizzle instance" when it is missing. `drizzle-orm@1.0.0-rc.6` has no `schema` option in `DrizzleConfig` and no code that sets `fullSchema`, so passing `relations` instead does not help.
- To use `drizzle-graphql`, stay on `drizzle-orm` v0 (npm `latest`, 0.45.4). On v1, build the GraphQL schema with another library.
- `entities.types`, `entities.inputs`, `entities.queries`, and `entities.mutations` can be reused to compose a custom `GraphQLSchema` (e.g. picking specific queries or adding custom resolvers).
- Transcribed from root `graphql.mdx`.

## Related

- [eslint-plugin](./eslint-plugin.md)

---
source: https://orm.drizzle.team/docs/connect-aws-data-api-pg
---

# Drizzle <> AWS Data API Postgres

Drizzle ORM supports Aurora PostgreSQL over the AWS Data API via Drizzle Postgres (`drizzle-orm/postgres/aurora`, no AWS SDK) or the `drizzle-orm/aws-data-api/pg` driver built on `@aws-sdk/client-rds-data`.

## Signature / Usage

Drizzle Postgres:

```bash
npm i drizzle-orm@rc
npm i -D drizzle-kit@rc
```

```ts
import { drizzle } from 'drizzle-orm/postgres/aurora';

// resourceArn and secretArn are required. The region comes from resourceArn.
// Credentials come from the AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY and
// AWS_SESSION_TOKEN environment variables, or from the `credentials` option.
const db = drizzle({ connection: {
  database: process.env['DATABASE']!,
  secretArn: process.env['SECRET_ARN']!,
  resourceArn: process.env['RESOURCE_ARN']!,
}});

await db.select().from(...);
```

AWS SDK driver:

```bash
npm i drizzle-orm@rc @aws-sdk/client-rds-data
npm i -D drizzle-kit@rc
```

```ts
import { drizzle } from 'drizzle-orm/aws-data-api/pg';

// These three properties are required. You can also specify
// any property from the RDSDataClient type inside the connection object.
const db = drizzle({ connection: {
  database: process.env['DATABASE']!,
  secretArn: process.env['SECRET_ARN']!,
  resourceArn: process.env['RESOURCE_ARN']!,
}});

await db.select().from(...);
```

Providing an existing driver instance:

```ts
import { drizzle } from 'drizzle-orm/aws-data-api/pg';
import { RDSDataClient } from '@aws-sdk/client-rds-data';

const rdsClient = new RDSDataClient({ region: 'us-east-1' });

const db = drizzle({
  client: rdsClient,
  database: process.env['DATABASE']!,
  secretArn: process.env['SECRET_ARN']!,
  resourceArn: process.env['RESOURCE_ARN']!,
});

await db.select().from(...);
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `database` | `string` | Aurora database name. Required by `drizzle-orm/aws-data-api/pg` (AWS SDK); not required by `drizzle-orm/postgres/aurora` |
| `secretArn` | `string` | Required. ARN of the Secrets Manager secret with DB credentials |
| `resourceArn` | `string` | Required. ARN of the Aurora Serverless cluster |

## Notes

- Transcribed from `pg/connect-aws-data-api-pg.mdx`.
- `drizzle-orm/postgres/aurora` calls the Data API over `fetch` and signs requests itself. `resourceArn` and `secretArn` are required and the region comes from `resourceArn`. Credentials come from the `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` and `AWS_SESSION_TOKEN` environment variables, or from the `credentials` option.
- The rc.5 changes below describe the `drizzle-orm/aws-data-api/pg` driver (AWS SDK), not `drizzle-orm/postgres/aurora`.

### rc.5 changes

- Migration (rc.4 → rc.5): array params are sent as `pg` array literals, object params as JSON with a `JSON` type hint, multidimensional array results are no longer returned as raw `ArrayValue` objects, `char(n)` params are no longer truncated by the `::char` cast, `inet` values no longer gain a full-width netmask, and `time({ withTimezone: true })` values keep their offset.
- Source: https://orm.drizzle.team/docs/latest-releases/drizzle-orm-v1rc5 (docs repo commit 55f7f9e, retrieved 2026-11-14)
- Source: https://orm.drizzle.team/docs/connect-aws-data-api-pg (docs repo commit db7f140, retrieved 2026-12-24; transcribed from pg/connect-aws-data-api-pg.mdx)

## Related

- [PostgreSQL](./get-started-postgresql.md)
- [Database connection overview](./connect-overview.md)

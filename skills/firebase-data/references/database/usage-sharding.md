---
source: https://firebase.google.com/docs/database/usage/sharding
---

# Scale with multiple databases

Split data across several database instances of one project (sharding) to go beyond the limits of a single instance.

## Signature / Usage

### Connect to several instances

```js
import { initializeApp } from "firebase/app";
import { getDatabase } from "firebase/database";

const app1 = initializeApp({
  databaseURL: "https://testapp-1234-1.firebaseio.com"
});

const app2 = initializeApp({
  databaseURL: "https://testapp-1234-2.firebaseio.com"
}, 'app2');

// Get the default database instance for an app1
const database1 = getDatabase(app1);

// Get a database instance for app2
const database2 = getDatabase(app2);
```

### Use the CLI with an instance

```bash
firebase database:profile --instance "my-example-shard"
```

### Deploy rules for each instance

Associate databases that share a rules file with a deploy target:

```bash
firebase target:apply database main my-db-1 my-db-2
```

```bash
firebase target:apply database other my-other-db-3
```

Reference the targets in `firebase.json`:

```json
{
  "database": [
    {"target": "main", "rules": "foo.rules.json"},
    {"target": "other", "rules": "bar.rules.json"}
  ]
}
```

Deploy only the database rules:

Snippet taken from https://firebase.google.com/docs/rules/manage-deploy

```bash
firebase deploy --only database
```

## Options / Props

| Strategy | Description |
| --- | --- |
| Master shard | One database stores which instance holds which data; adds a lookup |
| Buckets by customer or category | Each organization or data type has its own instance |

| CLI command with `--instance` |
| --- |
| `database:get`, `database:profile`, `database:push`, `database:remove`, `database:set`, `database:update` |

## Notes

- Shard when you exceed 200,000 connections, 1,000 writes/second or another limit, have separate data sets, or need to balance load.
- Aim for queries that run on one instance, no shared or duplicated data, and one connected instance per app at a time. Queries cannot span instances.
- The Blaze plan allows up to 1,000 instances per project. After a downgrade to Spark, secondary instances are disabled, not deleted.
- Each instance has its own rules. Check every one of them. CLI deployments overwrite console edits and the other way round.
- `database:remove`, `database:set` and `database:update` change live data. Without `--instance` they act on the default database.
- The official page runs `firebase deploy`, which also deploys everything else configured in the project.
- Source: https://firebase.google.com/docs/rules/manage-deploy (`--only database`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/usage/sharding (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Limits](./usage-limits.md)
- [Optimize performance](./usage-optimize.md)
- [Manage and deploy Security Rules](../rules/manage-deploy.md)

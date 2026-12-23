---
source: https://firebase.google.com/docs/database/usage/optimize
---

# Optimize performance

Reduce load, connections, bandwidth and storage.

## Signature / Usage

Limit downloads with a query-based rule:

Adapted (not in the official docs): the key `messages` is quoted, as JSON requires.

```json
"messages": {
  ".read": "query.orderByKey &&
            query.limitToFirst <= 1000"
}
```

Adapted (not in the official docs): the query is rewritten to the modular API, and the argument of `orderByKey()` is removed.

```js
import { getDatabase, ref, query, orderByKey, limitToFirst } from "firebase/database";

const db = getDatabase();
const firstMessages = query(ref(db, "messages"), orderByKey(), limitToFirst(1000));
```

## Options / Props

| Goal | Measures |
| --- | --- |
| Lower load (`io/database_load`) | Flat data, sharding, efficient listeners, query-based rules, fewer connections |
| Fewer active connections | Sharding, fewer new connections |
| Less outgoing bandwidth | Persistent connections, flat data, query-based rules, TLS session reuse, restricted access |
| Less storage | Cleanup, sharding, files in Cloud Storage |

| Query order | Relative cost |
| --- | --- |
| `orderByKey()` | Best |
| `orderByChild()` | Can be 6 to 8 times slower |
| `orderByValue()` | Very slow for large data sets; reads the whole location |

## Notes

- First check that the app synchronizes only what you intend. On the Web, turn on debug logging with `enableLogging(true)`.
- Never listen at the database root. Attach listeners close to the data and remove them when they are no longer needed.
- Paths with thousands of leaves are expensive to delete. Split them into subtrees.
- One write can use 0.1% of the database's capacity. Batch writes with a multi-path `update()` or a REST `PATCH`.
- The example rule has no `auth` condition, so it lets everyone read up to 1,000 messages. Add one.
- Corrected: the official text says the rule orders by priority, and its query calls `orderByKey("value")`. The rule checks the key order, and `orderByKey()` takes no argument.
- Plan updates for IoT devices and other clients that are hard to change, for example before sharding.
- Source: https://www.npmjs.com/package/firebase/v/13.5.1 (`orderByKey`, `enableLogging`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/usage/optimize (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Profile a database](./usage-profile.md)
- [Scale with multiple databases](./usage-sharding.md)
- [Rule conditions](./security-rules-conditions.md)

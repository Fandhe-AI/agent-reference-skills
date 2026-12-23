---
source: https://firebase.google.com/docs/firestore/solutions
---

# Cloud Firestore solutions

Guidance for use cases beyond basic data management and queries.

## Signature / Usage

For apps that do not need offline persistence, Firestore Lite imports look like this:

Snippet taken from https://firebase.google.com/docs/firestore/solutions/firestore-lite

```js
import { initializeApp } from "firebase/app";
import {
   getFirestore,
   getDoc,
   updateDoc
} from 'firebase/firestore/lite';
```

## Options / Props

| Solution | Use case | Page |
| --- | --- | --- |
| Firestore Lite | Smaller web apps with online-only access | [solutions-firestore-lite.md](./solutions-firestore-lite.md) |
| Aggregation queries | Aggregate across collections | [solutions-aggregation.md](./solutions-aggregation.md) |
| Distributed counters | Frequent counter updates | [solutions-counters.md](./solutions-counters.md) |
| Full-text search | Search text fields | [official page](https://firebase.google.com/docs/firestore/solutions/search) |
| Presence | Show who is online | [solutions-presence.md](./solutions-presence.md) |
| Role-based access | Collaborative apps with roles | [solutions-role-based-access.md](./solutions-role-based-access.md) |
| Scheduled exports | Periodic data export | [official page](https://firebase.google.com/docs/firestore/solutions/schedule-export) |

## Notes

- For manual export / import and scheduled backups, see the `gcp-databases-nosql` skill. It doesn't cover scheduled exports.
- The official list says a document supports 2 writes per second in the counters context. The sustainable rate depends on the workload, so load-test hot documents (see [write-time aggregations](./solutions-aggregation.md)).
- Source: https://firebase.google.com/docs/firestore/solutions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Geo queries](./solutions-geoqueries.md)
- [Delete collections](./solutions-delete-collections.md)
- [Shard timestamps](./solutions-shard-timestamp.md)

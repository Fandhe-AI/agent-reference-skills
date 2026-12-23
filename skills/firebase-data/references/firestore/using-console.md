---
source: https://firebase.google.com/docs/firestore/using-console
---

# Use the Firebase console

View, edit and query data, manage rules and indexes, and monitor usage.

## Signature / Usage

In Databases & Storage > Firestore, the Data tab browses and edits documents; Query builder filters them. To check data from code instead:

Snippet taken from https://firebase.google.com/docs/firestore/quickstart

```js
import { collection, getDocs } from "firebase/firestore";

const querySnapshot = await getDocs(collection(db, "users"));
querySnapshot.forEach((doc) => {
  console.log(doc.id, "=>", doc.data());
});
```

## Options / Props

| Task | Where |
| --- | --- |
| Open a path or filter documents | Data tab: Edit path, Filter list |
| Query | Query builder tab: collection or collection group scope, add clauses, Run |
| Add / edit / delete | Data tab |
| Rules | Rules tab |
| Indexes | Indexes tab |
| Usage | Usage tab |

## Notes

- Deleting a document in the console deletes its nested data, including subcollections; an SDK delete does not. Deleting only the document's fields keeps subcollections.
- A document can exist under a parent that does not exist. The console shows such parent IDs in italics, but they do not appear in queries or snapshots.
- Query Builder requirements: indexes must support the query; `ORDER BY` must match the `WHERE` fields in order; range and not-equal clauses must all filter on the same field. These are Query Builder rules; see [Queries](./query-data-queries.md) for SDK queries.
- Console reads, writes and deletes count toward usage.
- Source: https://firebase.google.com/docs/firestore/using-console (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Delete data](./manage-data-delete-data.md)
- [Indexes](./query-data-index-overview.md)

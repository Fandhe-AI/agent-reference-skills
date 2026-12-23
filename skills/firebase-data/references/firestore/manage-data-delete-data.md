---
source: https://firebase.google.com/docs/firestore/manage-data/delete-data
---

# Delete data

Delete documents, fields and collections.

## Signature / Usage

Delete a document:

```javascript
import { doc, deleteDoc } from "firebase/firestore";

await deleteDoc(doc(db, "cities", "DC"));
```

```javascript
const res = await db.collection('cities').doc('DC').delete();
```

Delete specific fields with `deleteField()` (Web) / `FieldValue.delete()` (Node.js) in an update:

```javascript
import { doc, updateDoc, deleteField } from "firebase/firestore";

const cityRef = doc(db, 'cities', 'BJ');

// Remove the 'capital' field from the document
await updateDoc(cityRef, {
    capital: deleteField()
});
```

```javascript
// Create a document reference
const cityRef = db.collection('cities').doc('BJ');

// Remove the 'capital' field from the document
const res = await cityRef.update({
  capital: FieldValue.delete()
});
```

Delete a collection from a server (Admin SDK):

```javascript
async function deleteCollection(db, collectionPath) {
  const collectionRef = db.collection(collectionPath);
  return await db.recursiveDelete(collectionRef);
}
```

Firebase CLI (replace `DATABASE_ID` and `PATH`). This also deletes all subcollections under the path; check the path in the confirmation prompt:

Adapted (not in the official docs): `--recursive` is added.

```bash
firebase firestore:delete --recursive --database=DATABASE_ID PATH
```

## Options / Props

| Method | Use it for |
| --- | --- |
| Console | Small jobs; deleting a document deletes all nested data, including subcollections |
| Firebase CLI | Thousands of documents; larger jobs can time out and need several runs |
| Managed bulk delete | Millions of documents; deletes one or more collection groups |
| Dataflow connector | Most configurable bulk operations, more setup |
| TTL policy | A field marks the expiration time; TTL deletes count toward delete costs |

## Notes

- **Deleting a document does not delete its subcollections.** Such non-existent parents appear in the console but not in query results or snapshots.
- Deleting a collection means reading and deleting every document (read and delete costs); delete large collections in smaller batches.
- Delete whole collections only from a trusted server environment: doing it from a mobile / web client has security and performance implications.
- The Node.js snippet is simplified and omits error handling, security and performance optimizations.
- Many recent deletes can impact latency.
- CLI deletes incur read and delete costs.
- Adapted: the CLI command as published fails for a collection path without `-r` / `--recursive` or `--shallow`, and rejects a document that has children without one of them (`firebase-tools` 16.0.1, `lib/firestore/delete.js`). `-r` deletes all documents and subcollections at and under the path; `--shallow` deletes only documents at that level, so subcollections remain. The two flags cannot be combined.
- For server-side bulk delete and operations, see the `gcp-databases-nosql` skill.
- Source: https://firebase.google.com/docs/firestore/manage-data/delete-data (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Add data](./manage-data-add-data.md)
- [Data model](./data-model.md)
- [Pricing](./pricing.md)

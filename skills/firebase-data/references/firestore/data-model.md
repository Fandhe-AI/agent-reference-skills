---
source: https://firebase.google.com/docs/firestore/data-model
---

# Data model

Cloud Firestore is a document-oriented database without tables or rows. Data lives in **documents** organized into **collections**. Both are created implicitly when you assign data to a document.

## Signature / Usage

Document and collection references. A reference only points to a location; creating it performs no network operation and the data need not exist.

```javascript
import { doc } from "firebase/firestore";

const alovelaceDocumentRef = doc(db, 'users', 'alovelace');
```

```javascript
import { collection } from "firebase/firestore";

const usersCollectionRef = collection(db, 'users');
```

A slash-separated path string also works.

```javascript
import { doc } from "firebase/firestore";

const alovelaceDocumentRef = doc(db, 'users/alovelace');
```

Admin SDK (Node.js):

```javascript
const alovelaceDocumentRef = db.doc('users/alovelace');
```

Reference to a document inside a subcollection:

```javascript
import { doc } from "firebase/firestore";

const messageRef = doc(db, "rooms", "roomA", "messages", "message1");
```

## Options / Props

| Concept | Rules |
| --- | --- |
| Document | Unit of storage; named record of fields mapped to values. Values include boolean, number, string, geo point, binary blob, timestamp, arrays and nested maps |
| Collection | Contains documents only (no raw fields, no other collections). Document names are unique within it. No explicit create / delete: it exists while it has documents |
| Subcollection | Collection attached to a specific document. Paths alternate collection / document |
| Collection group | All collections sharing a collection ID at any depth (for example `messages`, `rooms/roomA/messages`) |

## Notes

- Firestore is optimized for large collections of small documents; documents are limited by the document size limit.
- Schemaless: documents in one collection may have different fields and types, but consistent fields make querying easier.
- You can provide your own document IDs or let Firestore create random ones.
- Data can be nested up to 100 levels deep.
- **Deleting a document does not delete its subcollections.** `coll/doc/subcoll/subdoc` can exist after `coll/doc` is gone; delete subcollection documents manually.
- Queries retrieve from a single collection by default; use collection group queries to span a collection group.
- This page is written from the Web SDK view. For server-side and operational topics, see the `gcp-databases-nosql` skill.
- Source: https://firebase.google.com/docs/firestore/data-model (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Add data](./manage-data-add-data.md)
- [Delete data](./manage-data-delete-data.md)
- [Queries](./query-data-queries.md)

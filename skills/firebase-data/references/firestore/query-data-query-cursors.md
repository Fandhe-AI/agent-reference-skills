---
source: https://firebase.google.com/docs/firestore/query-data/query-cursors
---

# Query cursors and pagination

Cursors set the start and end points of a query to return a subset or to paginate. To define a range, use `where()`.

## Signature / Usage

Start point:

```javascript
import { query, orderBy, startAt } from "firebase/firestore";

const q = query(citiesRef, orderBy("population"), startAt(1000000));
```

End point:

```javascript
import { query, orderBy, endAt } from "firebase/firestore";

const q = query(citiesRef, orderBy("population"), endAt(1000000));
```

Use a document snapshot as the cursor:

```javascript
import { collection, doc, getDoc, query, orderBy, startAt } from "firebase/firestore";
const citiesRef = collection(db, "cities");

const docSnap = await getDoc(doc(citiesRef, "SF"));

// Get all cities with a population bigger than San Francisco
const biggerThanSf = query(citiesRef, orderBy("population"), startAt(docSnap));
// ...
```

Paginate with `limit()`:

```javascript
import { collection, query, orderBy, startAfter, limit, getDocs } from "firebase/firestore";

// Query the first page of docs
const first = query(collection(db, "cities"), orderBy("population"), limit(25));
const documentSnapshots = await getDocs(first);

// Get the last visible document
const lastVisible = documentSnapshots.docs[documentSnapshots.docs.length-1];
console.log("last", lastVisible);

// Construct a new query starting at this document,
// get the next 25 cities.
const next = query(collection(db, "cities"),
    orderBy("population"),
    startAfter(lastVisible),
    limit(25));
```

```javascript
const first = db.collection('cities')
  .orderBy('population')
  .limit(3);

const snapshot = await first.get();

// Get the last document
const last = snapshot.docs[snapshot.docs.length - 1];

// Construct a new query starting at this document.
// Note: this will not have the desired effect if multiple
// cities have the exact same population value.
const next = db.collection('cities')
  .orderBy('population')
  .startAfter(last.data().population)
  .limit(3);

// Use the query for pagination
// ...
```

Cursor on multiple fields, to disambiguate equal values (for example several cities named Springfield):

```javascript
// Will return all Springfields
import { collection, query, orderBy, startAt } from "firebase/firestore";
const q1 = query(collection(db, "cities"),
   orderBy("name"),
   orderBy("state"),
   startAt("Springfield"));

// Will return "Springfield, Missouri" and "Springfield, Wisconsin"
const q2 = query(collection(db, "cities"),
   orderBy("name"),
   orderBy("state"),
   startAt("Springfield", "Missouri"));
```

## Options / Props

| Cursor | Includes the point |
| --- | --- |
| `startAt()` | yes |
| `startAfter()` | no |
| `endAt()` | yes |
| `endBefore()` | no |

## Notes

- Cursors add no cost, whereas offsets are billed per skipped document; prefer cursors (see [pricing](./pricing.md)).
- Source: https://firebase.google.com/docs/firestore/query-data/query-cursors (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Order and limit data](./query-data-order-limit-data.md)
- [Queries](./query-data-queries.md)

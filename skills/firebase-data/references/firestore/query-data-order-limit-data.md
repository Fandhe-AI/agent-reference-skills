---
source: https://firebase.google.com/docs/firestore/query-data/order-limit-data
---

# Order and limit data

By default a query returns all matching documents in ascending order by document ID. Use `orderBy()` and `limit()`; `limit()` must be greater than or equal to zero.

## Signature / Usage

First 3 cities alphabetically:

```javascript
import { query, orderBy, limit } from "firebase/firestore";

const q = query(citiesRef, orderBy("name"), limit(3));
```

```javascript
const firstThreeRes = await citiesRef.orderBy('name').limit(3).get();
```

Descending order:

```javascript
import { query, orderBy, limit } from "firebase/firestore";

const q = query(citiesRef, orderBy("name", "desc"), limit(3));
```

Multiple fields:

```javascript
import { query, orderBy } from "firebase/firestore";

const q = query(citiesRef, orderBy("state"), orderBy("population", "desc"));
```

Combine with `where()`:

```javascript
import { query, where, orderBy, limit } from "firebase/firestore";

const q = query(citiesRef, where("population", ">", 100000), orderBy("population"), limit(2));
```

```javascript
const biggestRes = await citiesRef.where('population', '>', 2500000)
  .orderBy('population').limit(2).get();
```

## Options / Props

| Clause | Behavior |
| --- | --- |
| `orderBy(field, direction)` | Sorts; also restricts results to documents that contain the field |
| `limit(n)` | Caps the number of documents, `n >= 0` |

## Notes

- With a range filter (`<`, `<=`, `>`, `>=`), the first ordering must be on the same field.
- `orderBy()` filters for existence of the field. An inequality filter implies an ordering, so documents missing that field are excluded. Run separate queries, or give every document a value for the ordered fields.
- This page is written from the Web SDK view. For server-side topics, see the `gcp-databases-nosql` skill.
- Source: https://firebase.google.com/docs/firestore/query-data/order-limit-data (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Queries](./query-data-queries.md)
- [Query cursors](./query-data-query-cursors.md)

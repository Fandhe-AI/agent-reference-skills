---
source: https://firebase.google.com/docs/firestore/query-data/queries
---

# Simple and compound queries

Queries select documents from a collection or collection group and work with `get()` and realtime listeners.

## Signature / Usage

Example data:

```javascript
import { collection, doc, setDoc } from "firebase/firestore";

const citiesRef = collection(db, "cities");

await setDoc(doc(citiesRef, "SF"), {
    name: "San Francisco", state: "CA", country: "USA",
    capital: false, population: 860000,
    regions: ["west_coast", "norcal"] });
await setDoc(doc(citiesRef, "LA"), {
    name: "Los Angeles", state: "CA", country: "USA",
    capital: false, population: 3900000,
    regions: ["west_coast", "socal"] });
await setDoc(doc(citiesRef, "DC"), {
    name: "Washington, D.C.", state: null, country: "USA",
    capital: true, population: 680000,
    regions: ["east_coast"] });
await setDoc(doc(citiesRef, "TOK"), {
    name: "Tokyo", state: null, country: "Japan",
    capital: true, population: 9000000,
    regions: ["kanto", "honshu"] });
await setDoc(doc(citiesRef, "BJ"), {
    name: "Beijing", state: null, country: "China",
    capital: true, population: 21500000,
    regions: ["jingjinji", "hebei"] });
```

Simple query:

```javascript
// Create a reference to the cities collection
import { collection, query, where } from "firebase/firestore";
const citiesRef = collection(db, "cities");

// Create a query against the collection.
const q = query(citiesRef, where("state", "==", "CA"));
```

Execute it:

```javascript
import { collection, query, where, getDocs } from "firebase/firestore";

const q = query(collection(db, "cities"), where("capital", "==", true));

const querySnapshot = await getDocs(q);
querySnapshot.forEach((doc) => {
  // doc.data() is never undefined for query doc snapshots
  console.log(doc.id, " => ", doc.data());
});
```

```javascript
const citiesRef = db.collection('cities');
const snapshot = await citiesRef.where('capital', '==', true).get();
if (snapshot.empty) {
  console.log('No matching documents.');
  return;
}

snapshot.forEach(doc => {
  console.log(doc.id, '=>', doc.data());
});
```

Comparisons:

```javascript
const stateQuery = query(citiesRef, where("state", "==", "CA"));
const populationQuery = query(citiesRef, where("population", "<", 100000));
const nameQuery = query(citiesRef, where("name", ">=", "San Francisco"));
```

Not equal and array membership:

```javascript
const notCapitalQuery = query(citiesRef, where("capital", "!=", false));
```

```javascript
import { query, where } from "firebase/firestore";
const q = query(citiesRef, where("regions", "array-contains", "west_coast"));
```

`in`, `not-in`, `array-contains-any`:

```javascript
import { query, where } from "firebase/firestore";

const q = query(citiesRef, where('country', 'in', ['USA', 'Japan']));
```

```javascript
import { query, where } from "firebase/firestore";

const q = query(citiesRef, where('country', 'not-in', ['USA', 'Japan']));
```

Adapted (not in the official docs): the nested arrays `[['west_coast'], ['east_coast']]` are changed to the flat list `['west_coast', 'east_coast']`.

```javascript
import { query, where } from "firebase/firestore";

const q = query(citiesRef,
  where('regions', 'array-contains-any', ['west_coast', 'east_coast']));
```

`in` with array values matches exact length, order and values:

```javascript
import { query, where } from "firebase/firestore";

const q = query(citiesRef, where('regions', 'in', [['west_coast'], ['east_coast']]));
```

Compound `AND` query:

```javascript
import { query, where } from "firebase/firestore";

const q1 = query(citiesRef, where("state", "==", "CO"), where("name", "==", "Denver"));
const q2 = query(citiesRef, where("state", "==", "CA"), where("population", "<", 1000000));
```

`OR` queries:

```
const q = query(citiesRef,
  or(where('capital', '==', true),
     where('population', '>=', 1000000)
  )
);
```

```javascript
const q = query(collection(db, "cities"), and(
  where('state', '==', 'CA'),
  or(
    where('capital', '==', true),
    where('population', '>=', 1000000)
  )
));
```

```javascript
const bigCitiesInCalifornia = await citiesRef
  .where('state', '==', 'CA')
  .where(
    Filter.or(
      Filter.where('capital', '==', true),
      Filter.where('population', '>=', 1000000)
    )
  )
  .get();
```

Collection group query (needs an index; web / mobile clients also need rules that allow it):

```javascript
import { collectionGroup, query, where, getDocs } from "firebase/firestore";

const museums = query(collectionGroup(db, 'landmarks'), where('type', '==', 'museum'));
const querySnapshot = await getDocs(museums);
querySnapshot.forEach((doc) => {
    console.log(doc.id, ' => ', doc.data());
});
```

```javascript
const querySnapshot = await db.collectionGroup('landmarks').where('type', '==', 'museum').get();
querySnapshot.forEach((doc) => {
  console.log(doc.id, ' => ', doc.data());
});
```

## Options / Props

| Operator | Meaning and limits |
| --- | --- |
| `<`, `<=`, `==`, `>`, `>=` | Comparisons |
| `!=` | Field exists and differs; excludes `null` and missing fields |
| `array-contains` | At most one per disjunction; not with `array-contains-any` in the same disjunction |
| `array-contains-any` | Up to 30 values, OR over array membership; results de-duplicated |
| `in` | Up to 30 values, OR over equality |
| `not-in` | Up to 10 values; excludes `null` and missing fields; a `null` comparison value matches nothing |

## Notes

- Adapted: the official Web example passes `[['west_coast'], ['east_coast']]` to `array-contains-any`, which compares array elements with arrays. The official Node.js example and the description (arrays containing `west_coast` or `east_coast`) use a flat list.
- The limits on the number of values, and on `array-contains` together with `array-contains-any`, apply only to Standard edition.
- `!=` and `not-in` can match many documents; bound them with `limit` or pagination.
- A field "exists" when set to any value, including `""`, `null` and `NaN`.
- Combining equality with `<`, `<=`, `>`, `!=` requires a composite index.
- Query Explain reports backend execution statistics.
- Source: https://firebase.google.com/docs/firestore/query-data/queries (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

### Standard edition limitations

These apply only to Standard edition:

- `OR` queries (`or`, `in`, `array-contains-any`) are limited to 30 disjunctions in disjunctive normal form (fixed).
- Only one `not-in` or `!=` per query; `not-in` cannot be combined with `in`, `array-contains-any` or `or`.
- Filters + sort orders + parent document path (1 for a subcollection, 0 for a root collection) cannot exceed 100, computed on the disjunctive normal form.
- An inequality filter implies ordering by that field and filters for its existence.

### Disjunctive normal form

Firestore converts `AND` / `OR` queries to an `OR` of `AND`s by flattening (`A and (B and C)`) and distributing (`(A or B) and (C or D)` becomes four terms); `a in [1,2]` is `a = 1 OR a = 2`. Examples: `or(a, b)` counts 2; `and(or(a, b), or(c, d))` counts 4; an `in` with 5 values and an `in` with 10 values joined by `and` counts 50 and returns an error. `AND` of several `OR` groups reaches the limit quickly.

## Related

- [Order and limit data](./query-data-order-limit-data.md)
- [Indexes](./query-data-index-overview.md)
- [Aggregation queries](./query-data-aggregation-queries.md)

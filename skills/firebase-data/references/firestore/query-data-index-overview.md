---
source: https://firebase.google.com/docs/firestore/query-data/index-overview
---

# Indexes

Firestore serves **every** query from an index, so performance depends on the result size, not the collection size. It uses **automatic** (formerly single-field) and **manual** (formerly composite) indexes. A document appears in an index only if it has a value for every indexed field.

## Signature / Usage

Queries served by automatic indexes (namespaced API, as in the official page):

```javascript
const stateQuery = citiesRef.where("state", "==", "CA");
const populationQuery = citiesRef.where("population", "<", 100000);
const nameQuery = citiesRef.where("name", ">=", "San Francisco");
```

```
citiesRef.where("regions", "array-contains", "west_coast")
// array-contains-any and array-contains use the same indexes
citiesRef.where("regions", "array-contains-any", ["west_coast", "east_coast"])
```

Queries that need a manual index:

```
citiesRef.where("country", "==", "USA").orderBy("population", "asc")
citiesRef.where("country", "==", "USA").where("population", "<", 3800000)
citiesRef.where("country", "==", "USA").where("population", ">", 690000)
// in and == clauses use the same index
citiesRef.where("country", "in", ["USA", "Japan", "China"])
         .where("population", ">", 690000)
```

Combining `array-contains` with other clauses (create a combined index to avoid index merging cost):

```
citiesRef.where("regions", "array-contains", "east_coast")
         .where("capital", "==", true)

// array-contains-any and array-contains use the same index
citiesRef.where("regions", "array-contains-any", ["west_coast", "east_coast"])
         .where("capital", "==", true)
```

Collection group query on a `landmarks` subcollection (needs a collection group scope index):

```
var landmarksGroupRef = db.collectionGroup("landmarks");

landmarksGroupRef.where("category", "==", "park")
landmarksGroupRef.where("category", "in", ["park", "museum"])
```

Index merging: for these queries, indexes on `(category, star_rating)`, `(city, star_rating)` and `(editors_pick, star_rating)` are enough.

```
db.collection("restaurants").where("category", "==", "burgers")
                            .orderBy("star_rating")

db.collection("restaurants").where("city", "==", "San Francisco")
                            .orderBy("star_rating")

db.collection("restaurants").where("category", "==", "burgers")
                            .where("city", "==", "San Francisco")
                            .orderBy("star_rating")

db.collection("restaurants").where("category", "==", "burgers")
                            .where("city", "==", "San Francisco")
                            .where("editors_pick", "==", true )
                            .orderBy("star_rating")
```

## Options / Props

| Index mode | Supports |
| --- | --- |
| Ascending / Descending | `<`, `<=`, `==`, `>=`, `>`, `!=`, `in`, `not-in` and sorting in that direction |
| Array-contains | `array-contains`, `array-contains-any` |
| Vector | `FindNearest` |

| Query scope | Returns results from |
| --- | --- |
| Collection (default) | One collection |
| Collection group | All collections with the same ID |

| Indexing limit | Value |
| --- | --- |
| Composite indexes per database | 200 without billing, 1000 with billing (can request more) |
| Single-field configurations per database | 200 without billing, 1000 with billing |
| Index entries per document | 40,000 |
| Fields in a composite index | 100 |
| Index entry size | 7.5 KiB |
| Sum of a document's index entry sizes | 8 MiB |
| Indexed field value size | 1500 bytes (longer values are truncated; queries may be inconsistent) |

## Notes

- Automatic indexes: ascending and descending for each field, also for a whole map and a whole array; array-contains for each array. Map subfields are indexed recursively: ascending and descending for subfields that are neither arrays nor maps, array-contains for array subfields. Collection group scope is not maintained by default.
- Exemptions override automatic indexing per field (`*` covers all fields of a collection group); subfields inherit a map's exemption. Exempted fields can still be in manual indexes.
- A manual index can contain at most one array field. A missing-index error message includes a link that creates it; indexes can also be managed in the console or Firebase CLI.
- Indexes get a final sort on `__name__` (full path), in the direction of the last sorted field; other directions need their own index.
- Index entries: a document with a string, a two-field map and a 3-element array has one entry per automatic index value (each array element separately in `array-contains`) and, for each manual index that includes the array, one entry per array element (two such indexes give 6 entries).
- Indexes count toward storage cost. Consider exemptions for large strings, TTL fields, large arrays / maps, and sequential values: indexing a sequential field (such as a timestamp) caps the collection at 500 writes per second.
- The snippets use the namespaced API (`db.collection(...).where(...)`), which in `firebase` 13.5.1 is provided by `firebase/compat/*`.
- Source: https://firebase.google.com/docs/firestore/query-data/index-overview (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Queries](./query-data-queries.md)
- [Pricing](./pricing.md)

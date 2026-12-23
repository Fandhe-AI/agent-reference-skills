---
source: https://firebase.google.com/docs/firestore/query-data/aggregation-queries
---

# Aggregation queries

`count()`, `sum()` and `average()` return a single summary value computed on the backend from index entries, saving billed reads and bytes compared with fetching every document.

## Signature / Usage

Count:

```javascript
const coll = collection(db, "cities");
const snapshot = await getCountFromServer(coll);
console.log('count: ', snapshot.data().count);
```

```javascript
const collectionRef = db.collection('cities');
const snapshot = await collectionRef.count().get();
console.log(snapshot.data().count);
```

Count with filters (`limit` clauses are honored too):

```javascript
const coll = collection(db, "cities");
const q = query(coll, where("state", "==", "CA"));
const snapshot = await getCountFromServer(q);
console.log('count: ', snapshot.data().count);
```

Sum:

```javascript
const coll = collection(firestore, 'cities');
const snapshot = await getAggregateFromServer(coll, {
  totalPopulation: sum('population')
});

console.log('totalPopulation: ', snapshot.data().totalPopulation);
```

```javascript
const coll = firestore.collection('cities');
const sumAggregateQuery = coll.aggregate({
         totalPopulation: AggregateField.sum('population'),
       });

const snapshot = await sumAggregateQuery.get();
console.log('totalPopulation: ', snapshot.data().totalPopulation);
```

Average:

```javascript
const coll = collection(firestore, 'cities');
const snapshot = await getAggregateFromServer(coll, {
  averagePopulation: average('population')
});

console.log('averagePopulation: ', snapshot.data().averagePopulation);
```

Several aggregations in one query:

```javascript
const coll = collection(firestore, 'cities');
const snapshot = await getAggregateFromServer(coll, {
  countOfDocs: count(),
  totalPopulation: sum('population'),
  averagePopulation: average('population')
});

console.log('countOfDocs: ', snapshot.data().countOfDocs);
console.log('totalPopulation: ', snapshot.data().totalPopulation);
console.log('averagePopulation: ', snapshot.data().averagePopulation);
```

```javascript
const coll = firestore.collection('cities');
const aggregateQuery = coll.aggregate({
    countOfDocs: AggregateField.count(),
    totalPopulation: AggregateField.sum('population'),
    averagePopulation: AggregateField.average('population')
  });

const snapshot = await aggregateQuery.get();
console.log('countOfDocs: ', snapshot.data().countOfDocs);
console.log('totalPopulation: ', snapshot.data().totalPopulation);
console.log('averagePopulation: ', snapshot.data().averagePopulation);
```

## Options / Props

| Behavior | Detail |
| --- | --- |
| Data source | Served only by the backend; skips the local cache and buffered updates |
| Listeners / offline | Not supported |
| Timeout | `DEADLINE_EXCEEDED` if not resolved within 60 seconds |
| Pricing | One read per batch of up to 1000 index entries read |

## Notes

- Aggregations use the existing indexes; latency grows with the number of index entries scanned. Multiple fields might require a composite index (Firestore suggests one).
- Security Rules apply as for ordinary queries: clients can aggregate a query only if rules allow that query.
- Only indexed fields are read. Adding `orderBy` limits the result to documents that have the sort field.
- `sum()` and `average()` ignore non-numeric values, while `count()` includes them. With aggregations on different fields, only documents containing all of those fields are counted.
- If an aggregation cannot finish in time, use [distributed counters](./solutions-counters.md).
- Source: https://firebase.google.com/docs/firestore/query-data/aggregation-queries (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Write-time aggregation](./solutions-aggregation.md)
- [Pricing](./pricing.md)

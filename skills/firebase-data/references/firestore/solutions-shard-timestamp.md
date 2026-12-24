---
source: https://firebase.google.com/docs/firestore/solutions/shard-timestamp
---

# Sharded timestamps

A collection with a monotonically increasing or decreasing indexed field (often a timestamp) is limited to 500 writes per second. A `shard` field spreads the index entries.

## Signature / Usage

Shard values and a helper that splits them into `in` chunks:

```js
// Define our 'K' shard values
const shards = ['x', 'y', 'z'];
// Define a function to help 'chunk' our shards for use in queries.
// When using the 'in' query filter there is a max number of values that can be
// included in the value. If our number of shards is higher than that limit
// break down the shards into the fewest possible number of chunks.
function shardChunks() {
  const chunks = [];
  let start = 0;
  while (start < shards.length) {
    const elements = Math.min(MAX_IN_VALUES, shards.length - start);
    const end = start + elements;
    chunks.push(shards.slice(start, end));
    start = end;
  }
  return chunks;
}

// Add a convenience function to select a random shard
function randomShard() {
  return shards[Math.floor(Math.random() * Math.floor(shards.length))];
}
```

Set `shard: randomShard()` on each new document. Query every shard and merge:

```js
function createQuery(fieldName, fieldOperator, fieldValue, limit = 5) {
  // For each shard value, map it to a new query which adds an additional
  // where clause specifying the shard value.
  return Promise.all(shardChunks().map(shardChunk => {
        return fs.collection('instruments')
            .where('shard', 'in', shardChunk)  // new shard condition
            .where(fieldName, fieldOperator, fieldValue)
            .orderBy('timestamp', 'desc')
            .limit(limit)
            .get();
      }))
      // Now that we have a promise of multiple possible query results, we need
      // to merge the results from all of the queries into a single result set.
      .then((snapshots) => {
        // Create a new container for 'all' results
        const docs = [];
        snapshots.forEach((querySnapshot) => {
          querySnapshot.forEach((doc) => {
            // append each document to the new all container
            docs.push(doc);
          });
        });
        if (snapshots.length === 1) {
          // if only a single query was returned skip manual sorting as it is
          // taken care of by the backend.
          return docs;
        } else {
          // When multiple query results are returned we need to sort the
          // results after they have been concatenated.
          //
          // since we're wanting the `limit` newest values, sort the array
          // descending and take the first `limit` values. By returning negated
          // values we can easily get a descending value.
          docs.sort((a, b) => {
            const aT = a.data().timestamp;
            const bT = b.data().timestamp;
            const secondsDiff = aT.seconds - bT.seconds;
            if (secondsDiff === 0) {
              return -(aT.nanoseconds - bT.nanoseconds);
            } else {
              return -secondsDiff;
            }
          });
          return docs.slice(0, limit);
        }
      });
}

function queryCommonStock() {
  return createQuery('instrumentType', '==', 'commonstock');
}

function queryExchange1Instruments() {
  return createQuery('exchange', '==', 'EXCHG1');
}

function queryUSDInstruments() {
  return createQuery('price.currency', '==', 'USD');
}
```

Composite indexes (`shard` before `timestamp`):

Adapted (not in the official docs): the `//` comment and the trailing commas are removed so the file is valid JSON, and only the `exchange` index is shown.

```json
{
  "indexes": [
    {
      "collectionGroup": "instruments",
      "queryScope": "COLLECTION",
      "fields": [
        {
          "fieldPath": "shard",
          "order": "DESCENDING"
        },
        {
          "fieldPath": "exchange",
          "order": "ASCENDING"
        },
        {
          "fieldPath": "timestamp",
          "order": "DESCENDING"
        }
      ]
    }
  ]
}
```

Disable single-field indexing on the timestamp:

Adapted (not in the official docs): the `//` comment and the trailing comma are removed so the file is valid JSON.

```json
{
 "fieldOverrides": [
   {
     "collectionGroup": "instruments",
     "fieldPath": "timestamp",
     "indexes": []
   }
 ]
}
```

```bash
firebase deploy --only firestore:indexes
```

## Options / Props

| Step | Action |
| --- | --- |
| Add `shard` | `n` distinct values raise the limit to `500 * n` writes per second |
| Write | Assign a random shard to each document |
| Query | One query per chunk of shards, then merge and re-sort |
| Indexes | Delete old indexes containing `timestamp`; disable single-field indexes for `shard` and `timestamp`; add composite indexes that start with `shard` |

## Notes

- Shard only for sustained rates above 500 writes per second; otherwise it is premature. If no query uses the timestamp, just do not index it.
- Adapted: the official index files contain `//` comments and trailing commas, which are not valid JSON.
- `MAX_IN_VALUES` is not defined in the snippet; an `in` query accepts up to 30 values.
- `fs` and `Timestamp` setup come from your own code. Repeat the composite index for each filtered field (`instrumentType`, `price.currency`); query errors link to the missing index.
- Index changes can also be made in the Firebase or Google Cloud console.
- Lexicographically close index values share a tablet, which creates hot spots.
- `firebase deploy --only firestore:indexes` compares the project with the file. It asks whether to delete indexes and field overrides that are not in the file, keeps them with `--non-interactive`, and deletes them without a question with `--force`. Export the current ones with `firebase firestore:indexes` first.
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/src/firestore/api.ts (deletion of indexes, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/firestore/query-data/queries (`in` limit, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/firestore/solutions/shard-timestamp (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Indexes](./query-data-index-overview.md)
- [Index configuration file](./query-data-configure-indexes-json.md)
- [Distributed counters](./solutions-counters.md)

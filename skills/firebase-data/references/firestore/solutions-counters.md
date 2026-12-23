---
source: https://firebase.google.com/docs/firestore/solutions/counters
---

# Distributed counters

One document cannot be updated at an unlimited rate. A distributed counter keeps a `shards` subcollection; the value is the sum of the shards, and write throughput grows linearly with the shard count.

## Signature / Usage

Initialize:

```javascript
function createCounter(ref, num_shards) {
    var batch = db.batch();

    // Initialize the counter document
    batch.set(ref, { num_shards: num_shards });

    // Initialize each shard with count=0
    for (let i = 0; i < num_shards; i++) {
        const shardRef = ref.collection('shards').doc(i.toString());
        batch.set(shardRef, { count: 0 });
    }

    // Commit the write batch
    return batch.commit();
}
```

Increment a random shard:

Web (compat):

```javascript
function incrementCounter(ref, num_shards) {
    // Select a shard of the counter at random
    const shard_id = Math.floor(Math.random() * num_shards).toString();
    const shard_ref = ref.collection('shards').doc(shard_id);

    // Update count
    return shard_ref.update("count", firebase.firestore.FieldValue.increment(1));
}
```

Node.js (Admin SDK):

```javascript
function incrementCounter(docRef, numShards) {
  const shardId = Math.floor(Math.random() * numShards);
  const shardRef = docRef.collection('shards').doc(shardId.toString());
  return shardRef.set({count: FieldValue.increment(1)}, {merge: true});
}
```

Read the total:

Web (compat):

```javascript
function getCount(ref) {
    // Sum the count of each shard in the subcollection
    return ref.collection('shards').get().then((snapshot) => {
        let total_count = 0;
        snapshot.forEach((doc) => {
            total_count += doc.data().count;
        });

        return total_count;
    });
}
```

Node.js (Admin SDK):

```javascript
async function getCount(docRef) {
  const querySnapshot = await docRef.collection('shards').get();
  const documents = querySnapshot.docs;

  let count = 0;
  for (const doc of documents) {
    count += doc.get('count');
  }
  return count;
}
```

## Options / Props

| Trade-off | Effect |
| --- | --- |
| Too few shards | Transactions may retry, slowing writes |
| Too many shards | Reads become slower and more expensive |
| Roll-up document | Cheaper reads, updated at a slower cadence |

## Notes

- Data layout: `counters/${ID}` with `num_shards` and a `shards` subcollection; each `counters/${ID}/shards/${NUM}` holds `count`.
- Reading costs grow linearly with the number of shards.
- The initialization and Web snippets use the namespaced API, which in `firebase` 13.5.1 is provided by `firebase/compat/*`.
- Source: https://firebase.google.com/docs/firestore/solutions/counters (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Write-time aggregations](./solutions-aggregation.md)

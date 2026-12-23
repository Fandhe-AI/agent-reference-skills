---
source: https://firebase.google.com/docs/firestore/solutions/aggregation
---

# Write-time aggregations

Aggregate at read time with [aggregation queries](./query-data-aggregation-queries.md), or at write time when you need realtime updates, client caching, or very large per-user aggregations are too costly to recompute.

## Signature / Usage

Client-side transaction. Store the aggregate on the parent document:

```javascript
var arinellDoc = {
  name: 'Arinell Pizza',
  avgRating: 4.65,
  numRatings: 683
};
```

```javascript
function addRating(restaurantRef, rating) {
    // Create a reference for a new rating, for use inside the transaction
    var ratingRef = restaurantRef.collection('ratings').doc();

    // In a transaction, add the new rating and update the aggregate totals
    return db.runTransaction((transaction) => {
        return transaction.get(restaurantRef).then((res) => {
            if (!res.exists) {
                throw "Document does not exist!";
            }

            // Compute new number of ratings
            var newNumRatings = res.data().numRatings + 1;

            // Compute new average rating
            var oldRatingTotal = res.data().avgRating * res.data().numRatings;
            var newAvgRating = (oldRatingTotal + rating) / newNumRatings;

            // Commit to Firestore
            transaction.update(restaurantRef, {
                numRatings: newNumRatings,
                avgRating: newAvgRating
            });
            transaction.set(ratingRef, { rating: rating });
        });
    });
}
```

Cloud Functions alternative (1st gen style `functions.firestore`, from `firebase-functions/v1`):

Adapted (not in the official docs): the trigger `onWrite` is changed to `onCreate`, the handler reads the rating from the created snapshot, and the transaction records the event ID so that a redelivered event is not counted twice.

```javascript
exports.aggregateRatings = functions.firestore
    .document('restaurants/{restId}/ratings/{ratingId}')
    .onCreate(async (snapshot, context) => {
      // Get value of the newly added rating
      const ratingVal = snapshot.data().rating;

      // Get a reference to the restaurant
      const restRef = db.collection('restaurants').doc(context.params.restId);

      // Records that this event has been processed
      const eventRef = db.collection('processedRatingEvents').doc(context.eventId);

      // Update aggregations in a transaction
      await db.runTransaction(async (transaction) => {
        const eventDoc = await transaction.get(eventRef);
        if (eventDoc.exists) return;

        const restDoc = await transaction.get(restRef);

        // Compute new number of ratings
        const newNumRatings = restDoc.data().numRatings + 1;

        // Compute new average rating
        const oldRatingTotal = restDoc.data().avgRating * restDoc.data().numRatings;
        const newAvgRating = (oldRatingTotal + ratingVal) / newNumRatings;

        // Update restaurant info
        transaction.update(restRef, {
          avgRating: newAvgRating,
          numRatings: newNumRatings
        });
        transaction.set(eventRef, { processedAt: new Date(context.timestamp) });
      });
    });
```

## Options / Props

| Approach | Trade-offs |
| --- | --- |
| Client transaction | Clients need write access to the aggregate; fails offline; several round trips |
| Cloud Function | Clients need no write access (functions bypass rules); each rating costs an invocation; result appears with latency |

## Notes

- Write rate: the official page says that a document can be updated at most once per second, but the best practices page says that the exact maximum rate depends highly on the workload (write rate, contention among requests, number of affected indexes). Load-test the aggregate document, and consider [distributed counters](./solutions-counters.md) when it shows contention. A transaction retries a finite number of times and then fails.
- Adapted: the official example uses `onWrite`, which also fires when a rating is updated or deleted. An update would add to `numRatings` again, and a delete would throw a `TypeError` because `change.after.data()` is `undefined`. `onCreate` fires only for new documents and passes the created snapshot. The example still does not handle edited or deleted ratings.
- Adapted: events are delivered at least once, so the example reads and writes a marker document named after `context.eventId` in the same transaction as the aggregate. The collection name `processedRatingEvents` is arbitrary; delete old markers, for example with a TTL policy.
- The Cloud Functions snippet does not define `db`; it must be an Admin SDK `Firestore` instance.
- The client snippets use the namespaced API, which in `firebase` 13.5.1 is provided by `firebase/compat/*`.
- Source: https://firebase.google.com/docs/firestore/best-practices#updates_to_a_single_document (write rate, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/functions/retries (idempotent event-driven functions, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/firestore/solutions/aggregation (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Transactions and batched writes](./manage-data-transactions.md)
- [Cloud Functions triggers](./extend-with-functions-2nd-gen.md)

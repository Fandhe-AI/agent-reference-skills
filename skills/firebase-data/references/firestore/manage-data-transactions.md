---
source: https://firebase.google.com/docs/firestore/manage-data/transactions
---

# Transactions and batched writes

Two kinds of atomic operations: all writes succeed or none are applied. A **transaction** reads and writes one or more documents; a **batched write** only writes.

## Signature / Usage

Transaction: any number of `get()` calls followed by writes.

```javascript
import { runTransaction } from "firebase/firestore";

try {
  await runTransaction(db, async (transaction) => {
    const sfDoc = await transaction.get(sfDocRef);
    if (!sfDoc.exists()) {
      throw "Document does not exist!";
    }

    const newPopulation = sfDoc.data().population + 1;
    transaction.update(sfDocRef, { population: newPopulation });
  });
  console.log("Transaction successfully committed!");
} catch (e) {
  console.log("Transaction failed: ", e);
}
```

```javascript
// Initialize document
const cityRef = db.collection('cities').doc('SF');
await cityRef.set({
  name: 'San Francisco',
  state: 'CA',
  country: 'USA',
  capital: false,
  population: 860000
});

try {
  await db.runTransaction(async (t) => {
    const doc = await t.get(cityRef);

    // Add one person to the city population.
    // Note: this could be done without a transaction
    //       by updating the population using FieldValue.increment()
    const newPopulation = doc.data().population + 1;
    t.update(cityRef, {population: newPopulation});
  });

  console.log('Transaction success!');
} catch (e) {
  console.log('Transaction failure:', e);
}
```

Pass information out through the return value instead of mutating app state:

```javascript
import { doc, runTransaction } from "firebase/firestore";

// Create a reference to the SF doc.
const sfDocRef = doc(db, "cities", "SF");

try {
  const newPopulation = await runTransaction(db, async (transaction) => {
    const sfDoc = await transaction.get(sfDocRef);
    if (!sfDoc.exists()) {
      throw "Document does not exist!";
    }

    const newPop = sfDoc.data().population + 1;
    if (newPop <= 1000000) {
      transaction.update(sfDocRef, { population: newPop });
      return newPop;
    } else {
      return Promise.reject("Sorry! Population is too big");
    }
  });

  console.log("Population increased to ", newPopulation);
} catch (e) {
  // This will be a "population is too big" error.
  console.error(e);
}
```

Batched write:

```javascript
import { writeBatch, doc } from "firebase/firestore";

// Get a new write batch
const batch = writeBatch(db);

// Set the value of 'NYC'
const nycRef = doc(db, "cities", "NYC");
batch.set(nycRef, {name: "New York City"});

// Update the population of 'SF'
const sfRef = doc(db, "cities", "SF");
batch.update(sfRef, {"population": 1000000});

// Delete the city 'LA'
const laRef = doc(db, "cities", "LA");
batch.delete(laRef);

// Commit the batch
await batch.commit();
```

```javascript
// Get a new write batch
const batch = db.batch();

// Set the value of 'NYC'
const nycRef = db.collection('cities').doc('NYC');
batch.set(nycRef, {name: 'New York City'});

// Update the population of 'SF'
const sfRef = db.collection('cities').doc('SF');
batch.update(sfRef, {population: 1000000});

// Delete the city 'LA'
const laRef = db.collection('cities').doc('LA');
batch.delete(laRef);

// Commit the batch
await batch.commit();
```

### Validating atomic operations in Security Rules

`getAfter()` checks the state after all operations complete but before commit. Here a city update must also update the country's `last_updated`:

```
service cloud.firestore {
  match /databases/{database}/documents {
    // If you update a city doc, you must also
    // update the related country's last_updated field.
    match /cities/{city} {
      allow write: if request.auth != null &&
        getAfter(
          /databases/$(database)/documents/countries/$(request.resource.data.country)
        ).data.last_updated == request.time;
    }

    match /countries/{country} {
      allow write: if request.auth != null;
    }
  }
}
```

## Options / Props

| Limit | Value |
| --- | --- |
| Maximum transaction request size | 10 MiB |
| Lock deadline | 20 seconds |
| Transaction time limit / idle expiration | 270 seconds / 60 seconds |
| Document access calls in rules for a whole transaction or batch | 20, in addition to the 10 per single document operation |
| Batched write request (large documents) | Under 10 MiB in Standard edition, 18 MiB in Enterprise edition |

## Notes

- The Security Rules example is a simplified illustration of `getAfter()`: neither `match` block checks who the user is beyond `request.auth != null`. Any signed-in user can overwrite the countries, and also the cities when the same operation updates `last_updated` of the country. Add owner or role conditions in production (see [Fix insecure Security Rules](./security-insecure-rules.md)).
- Reads must come before writes. A transaction function can run more than once on concurrent edits (finite retries), so it must not modify application state.
- Transactions fail when the client is offline; batched writes execute even offline.
- A failed transaction returns an error and writes nothing; no rollback is needed.
- Transaction size depends on the documents and index entries modified; a delete counts the deleted document and its index entries.
- Each operation in a batch counts separately toward usage.
- Batches of hundreds of documents may hit the transaction size limit; use fewer per batch. For bulk loads use a server client library with parallelized individual writes, not a mobile / web SDK.
- Documents larger than 1 MiB (up to 16 MiB in Enterprise edition): use parallel individual writes with bounded concurrency and exponential backoff, or `WriteBatch` where supported. Do not use `BulkWriter` for them, because server SDKs batch by document count, not bytes.
- For server-side contention and operations, see the `gcp-databases-nosql` skill.
- Version: the rules examples without a `rules_version` line run as version 1, the default. They do not need a version 2 feature. In your own file, put `rules_version = '2';` on the first line.
- Source: https://firebase.google.com/docs/firestore/manage-data/transactions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Add data](./manage-data-add-data.md)
- [Aggregation solution](./solutions-aggregation.md)

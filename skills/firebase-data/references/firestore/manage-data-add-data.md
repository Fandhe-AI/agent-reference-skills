---
source: https://firebase.google.com/docs/firestore/manage-data/add-data
---

# Add and update data

Set, add or update individual documents. For bulk or atomic writes see [transactions and batched writes](./manage-data-transactions.md).

## Signature / Usage

Initialize (Web). Replace `FIREBASE_CONFIGURATION` with your app's `firebaseConfig`.

```
import { initializeApp } from "firebase/app";
import { getFirestore } from "firebase/firestore";

// TODO: Replace the following with your app's Firebase project configuration
// See: https://support.google.com/firebase/answer/7015592
const firebaseConfig = {
    FIREBASE_CONFIGURATION
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);

// Initialize Cloud Firestore and get a reference to the service
const db = getFirestore(app);
```

Initialize (Node.js Admin SDK) on your own server with a service account key; on Cloud Functions `initializeApp()` without arguments is enough.

```javascript
const { initializeApp, applicationDefault, cert } = require('firebase-admin/app');
const { getFirestore, Timestamp, FieldValue, Filter } = require('firebase-admin/firestore');
```

```javascript
const serviceAccount = require('./path/to/serviceAccountKey.json');

initializeApp({
  credential: cert(serviceAccount)
});

const db = getFirestore();
```

### Set a document

`setDoc()` (Web) / `set()` (Node.js) creates the document or overwrites it.

```javascript
import { doc, setDoc } from "firebase/firestore";

// Add a new document in collection "cities"
await setDoc(doc(db, "cities", "LA"), {
  name: "Los Angeles",
  state: "CA",
  country: "USA"
});
```

Merge instead of overwrite:

```javascript
import { doc, setDoc } from "firebase/firestore";

const cityRef = doc(db, 'cities', 'BJ');
await setDoc(cityRef, { capital: true }, { merge: true });
```

```javascript
const cityRef = db.collection('cities').doc('BJ');

const res = await cityRef.set({
  capital: true
}, { merge: true });
```

### Data types

Strings, booleans, numbers, dates, null, arrays and nested objects (maps). In Standard edition databases an array cannot directly contain another array; in Enterprise edition databases it can. Numbers are stored as integers or doubles depending on the number type used in code.

```javascript
import { doc, setDoc, Timestamp } from "firebase/firestore";

const docData = {
    stringExample: "Hello world!",
    booleanExample: true,
    numberExample: 3.14159265,
    dateExample: Timestamp.fromDate(new Date("December 10, 1815")),
    arrayExample: [5, true, "hello"],
    nullExample: null,
    objectExample: {
        a: 5,
        b: {
            nested: "foo"
        }
    }
};
await setDoc(doc(db, "data", "one"), docData);
```

### Custom objects

The Web SDK supports custom classes through a data converter.

```javascript
class City {
    constructor (name, state, country ) {
        this.name = name;
        this.state = state;
        this.country = country;
    }
    toString() {
        return this.name + ', ' + this.state + ', ' + this.country;
    }
}

// Firestore data converter
const cityConverter = {
    toFirestore: (city) => {
        return {
            name: city.name,
            state: city.state,
            country: city.country
            };
    },
    fromFirestore: (snapshot, options) => {
        const data = snapshot.data(options);
        return new City(data.name, data.state, data.country);
    }
};
```

```javascript
import { doc, setDoc } from "firebase/firestore";

// Set with cityConverter
const ref = doc(db, "cities", "LA").withConverter(cityConverter);
await setDoc(ref, new City("Los Angeles", "CA", "USA"));
```

### Add a document

`setDoc()` requires an ID. `addDoc()` (Web) / `add()` (Node.js) generates one.

```javascript
import { collection, addDoc } from "firebase/firestore";

// Add a new document with a generated id.
const docRef = await addDoc(collection(db, "cities"), {
  name: "Tokyo",
  country: "Japan"
});
console.log("Document written with ID: ", docRef.id);
```

```javascript
// Add a new document with a generated id.
const res = await db.collection('cities').add({
  name: 'Tokyo',
  country: 'Japan'
});

console.log('Added document with ID: ', res.id);
```

Create the reference first and write later:

```javascript
import { collection, doc, setDoc } from "firebase/firestore";

// Add a new document with a generated id
const newCityRef = doc(collection(db, "cities"));

// later...
await setDoc(newCityRef, data);
```

### Update a document

`updateDoc()` / `update()` changes some fields without overwriting the document.

```javascript
import { doc, updateDoc } from "firebase/firestore";

const washingtonRef = doc(db, "cities", "DC");

// Set the "capital" field of the city 'DC'
await updateDoc(washingtonRef, {
  capital: true
});
```

```javascript
const cityRef = db.collection('cities').doc('DC');

// Set the 'capital' field of the city
const res = await cityRef.update({capital: true});
```

Server timestamp:

```javascript
import { updateDoc, serverTimestamp } from "firebase/firestore";

const docRef = doc(db, 'objects', 'some-id');

// Update the timestamp field with the value from the server
const updateTimestamp = await updateDoc(docRef, {
    timestamp: serverTimestamp()
});
```

Dot notation updates a nested field without overwriting its siblings.

```javascript
import { doc, setDoc, updateDoc } from "firebase/firestore";

// Create an initial document to update.
const frankDocRef = doc(db, "users", "frank");
await setDoc(frankDocRef, {
    name: "Frank",
    favorites: { food: "Pizza", color: "Blue", subject: "recess" },
    age: 12
});

// To update age and favorite color:
await updateDoc(frankDocRef, {
    "age": 13,
    "favorites.color": "Red"
});
```

Without dot notation the whole map field is overwritten (the official page shows this only with the namespaced API):

```
// Create our initial doc
db.collection("users").doc("frank").set({
  name: "Frank",
  favorites: {
    food: "Pizza",
    color: "Blue",
    subject: "Recess"
  },
  age: 12
}).then(function() {
  console.log("Frank created");
});

// Update the doc without using dot notation.
// Notice the map value for favorites.
db.collection("users").doc("frank").update({
  favorites: {
    food: "Ice Cream"
  }
}).then(function() {
  console.log("Frank food updated");
});

/*
Ending State, favorite.color and favorite.subject are no longer present:
/users
    /frank
        {
            name: "Frank",
            favorites: {
                food: "Ice Cream",
            },
            age: 12
        }
 */
```

Array elements (`arrayUnion()` adds elements not already present, `arrayRemove()` removes all instances):

```javascript
import { doc, updateDoc, arrayUnion, arrayRemove } from "firebase/firestore";

const washingtonRef = doc(db, "cities", "DC");

// Atomically add a new region to the "regions" array field.
await updateDoc(washingtonRef, {
    regions: arrayUnion("greater_virginia")
});

// Atomically remove a region from the "regions" array field.
await updateDoc(washingtonRef, {
    regions: arrayRemove("east_coast")
});
```

Atomic increment. If the field is missing or not numeric, it is set to the given value.

```javascript
import { doc, updateDoc, increment } from "firebase/firestore";

const washingtonRef = doc(db, "cities", "DC");

// Atomically increment the population of the city by 50.
await updateDoc(washingtonRef, {
    population: increment(50)
});
```

## Options / Props

| Web | Node.js | Effect |
| --- | --- | --- |
| `setDoc(ref, data)` | `ref.set(data)` | Create or overwrite |
| `setDoc(ref, data, { merge: true })` | `ref.set(data, { merge: true })` | Merge into the existing document |
| `addDoc(collectionRef, data)` | `collectionRef.add(data)` | Write with an auto-generated ID |
| `updateDoc(ref, data)` | `ref.update(data)` | Update selected fields |

## Notes

- With a merge `set`, a field containing an empty map overwrites the target map field.
- `add()` and `doc().set()` are equivalent on the backend.
- Auto-generated IDs have no automatic ordering (unlike Realtime Database push IDs); store a timestamp field to order by creation time.
- `set`, `add` and `update` work the same on subcollections such as `cities/LA/landmarks`.
- Multiple server-timestamp fields updated inside one transaction get the same value.
- Frequent updates to one document can cause contention; see [distributed counters](./solutions-counters.md).
- Mobile / web clients are authorized by Security Rules; server client libraries use IAM. For REST it depends on the credentials: requests with a Firebase ID token and unauthenticated requests are checked by Security Rules, while requests with a service account and a Google Identity OAuth 2.0 token ignore the rules and are authorized by IAM.
- Source: https://firebase.google.com/docs/firestore/use-rest-api (REST authorization, retrieved 2026-12-23)
- The dot-notation counter-example uses the namespaced API, which in `firebase` 13.5.1 is provided by `firebase/compat/*`.
- Source: https://firebase.google.com/docs/firestore/manage-data/data-types (array restriction by edition, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/firestore/manage-data/add-data (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Delete data](./manage-data-delete-data.md)
- [Transactions and batched writes](./manage-data-transactions.md)
- [Get data](./query-data-get-data.md)

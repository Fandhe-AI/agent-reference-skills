---
source: https://firebase.google.com/docs/database/admin/retrieve-data
---

# Retrieve data (Admin SDK)

Listen for events, read once and query in Node.js.

## Signature / Usage

Adapted (not in the official docs): the `require` line is added.

```js
const { getDatabase } = require('firebase-admin/database');

// Get a database reference to our posts
const db = getDatabase();
const ref = db.ref('server/saving-data/fireblog/posts');

// Attach an asynchronous callback to read the data at our posts reference
ref.on('value', (snapshot) => {
  console.log(snapshot.val());
}, (errorObject) => {
  console.log('The read failed: ' + errorObject.name);
});
```

### Child events

```js
// Retrieve new posts as they are added to our database
ref.on('child_added', (snapshot, prevChildKey) => {
  const newPost = snapshot.val();
  console.log('Author: ' + newPost.author);
  console.log('Title: ' + newPost.title);
  console.log('Previous Post ID: ' + prevChildKey);
});
```

```js
// Get the data on a post that has changed
ref.on('child_changed', (snapshot) => {
  const changedPost = snapshot.val();
  console.log('The updated post title is ' + changedPost.title);
});
```

```js
// Get a reference to our posts
const ref = db.ref('server/saving-data/fireblog/posts');

// Get the data on a post that has been removed
ref.on('child_removed', (snapshot) => {
  const deletedPost = snapshot.val();
  console.log('The blog post titled \'' + deletedPost.title + '\' has been deleted');
});
```

### Read once

```js
ref.once('value', (data) => {
  // do some stuff once
});
```

### Detach

```js
ref.off('value', originalCallback);
```

```js
// Remove all value callbacks
ref.off('value');

// Remove all callbacks of any type
ref.off();
```

### Query

```js
const ref = db.ref('dinosaurs');

ref.orderByChild('height').on('child_added', (snapshot) => {
  console.log(snapshot.key + ' was ' + snapshot.val().height + ' meters tall');
});
```

Order by a nested child:

Adapted (not in the official docs): the log line reads `dimensions.height`, the path the query orders by, instead of `height`.

```js
const ref = db.ref('dinosaurs');
ref.orderByChild('dimensions/height').on('child_added', (snapshot) => {
  console.log(snapshot.key + ' was ' + snapshot.val().dimensions.height + ' meters tall');
});
```

```js
const scoresRef = db.ref('scores');
scoresRef.orderByValue().limitToLast(3).on('value', (snapshot)  =>{
  snapshot.forEach((data) => {
    console.log('The ' + data.key + ' dinosaur\'s score is ' + data.val());
  });
});
```

Ranges:

```js
const ref = db.ref('dinosaurs');
ref.orderByChild('height').startAt(3).on('child_added', (snapshot) => {
  console.log(snapshot.key);
});
```

```js
var ref = db.ref('dinosaurs');
ref.orderByKey().startAt('b').endAt('b\uf8ff').on('child_added', (snapshot) => {
  console.log(snapshot.key);
});
```

The dinosaur just shorter than Stegosaurus:

```js
  const ref = db.ref('dinosaurs');
  ref.child('stegosaurus').child('height').on('value', (stegosaurusHeightSnapshot) => {
    const favoriteDinoHeight = stegosaurusHeightSnapshot.val();

    const queryRef = ref.orderByChild('height').endAt(favoriteDinoHeight).limitToLast(2);
    queryRef.on('value', (querySnapshot) => {
      if (querySnapshot.numChildren() === 2) {
        // Data is ordered by increasing height, so we want the first entry
        querySnapshot.forEach((dinoSnapshot) => {
          console.log('The dinosaur just shorter than the stegasaurus is ' + dinoSnapshot.key);

          // Returning true means that we will only loop through the forEach() one time
          return true;
        });
      } else {
        console.log('The stegosaurus is the shortest dino');
      }
    });
});
```

## Options / Props

| Event | When it fires |
| --- | --- |
| `value` | Initial data, then every change; the snapshot holds everything at the path |
| `child_added` | Once per existing child, then for each new child; second argument is the previous child's key |
| `child_changed` | A child or any descendant changes |
| `child_removed` | An immediate child is removed; the snapshot holds the removed data |
| `child_moved` | An item changes position in ordered data |

| Query method | Effect |
| --- | --- |
| `orderByChild(path)` / `orderByKey()` / `orderByValue()` | Sort order; the sequence is the same as in [Lists of data](./web-lists-of-data.md) |
| `limitToFirst(n)` / `limitToLast(n)` | At most `n` children |
| `startAt()` / `endAt()` / `equalTo()` | Inclusive range or exact match |

## Notes

- Run `initializeApp()` with `databaseURL` once before these examples. See [Get started (Admin)](./admin-start.md).
- Event guarantees: local changes always trigger events; events eventually reflect the correct state; writes of one client are broadcast in order; `value` events fire last and include every earlier event.
- A callback added several times runs several times and must be detached as many times. A context passed to `on()` must also be passed to `off()`.
- `\uf8ff` is a very high code point, so the range matches every key that starts with `b`.
- Corrected: the official nested-child example orders by `dimensions/height` but prints `height`, which is `undefined` in that structure.
- Source: https://firebase.google.com/docs/database/admin/retrieve-data (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Save data](./admin-save-data.md)
- [Index your data](./security-indexing-data.md)
- [Retrieve data (REST)](./rest-retrieve-data.md)

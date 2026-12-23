---
source: https://firebase.google.com/docs/database/web/lists-of-data
---

# Lists of data (Web)

Append to lists, listen for child events, and sort or filter with queries.

## Signature / Usage

### Append

```js
import { getDatabase, ref, push, set } from "firebase/database";

// Create a new post reference with an auto-generated id
const db = getDatabase();
const postListRef = ref(db, 'posts');
const newPostRef = push(postListRef);
set(newPostRef, {
    // ...
});
```

`push()` generates a unique, time-based key, so several clients can append at once and items stay in chronological order. `newPostRef.key` holds the key.

### Child events

```js
import { getDatabase, ref, onChildAdded, onChildChanged, onChildRemoved } from "firebase/database";

const db = getDatabase();
const commentsRef = ref(db, 'post-comments/' + postId);
onChildAdded(commentsRef, (data) => {
  addCommentElement(postElement, data.key, data.val().text, data.val().author);
});

onChildChanged(commentsRef, (data) => {
  setCommentValues(postElement, data.key, data.val().text, data.val().author);
});

onChildRemoved(commentsRef, (data) => {
  deleteComment(postElement, data.key);
});
```

### Read a whole list

```js
import { getDatabase, ref, onValue } from "firebase/database";

const db = getDatabase();
const dbRef = ref(db, '/a/b/c');

onValue(dbRef, (snapshot) => {
  snapshot.forEach((childSnapshot) => {
    const childKey = childSnapshot.key;
    const childData = childSnapshot.val();
    // ...
  });
}, {
  onlyOnce: true
});
```

### Sort and filter

```js
import { getDatabase, ref, query, orderByChild } from "firebase/database";
import { getAuth } from "firebase/auth";

const db = getDatabase();
const auth = getAuth();

const myUserId = auth.currentUser.uid;
const topUserPostsRef = query(ref(db, 'user-posts/' + myUserId), orderByChild('starCount'));
```

Order by a nested child with a relative path:

```js
import { getDatabase, ref, query, orderByChild } from "firebase/database";

const db = getDatabase();
const mostViewedPosts = query(ref(db, 'posts'), orderByChild('metrics/views'));
```

```js
import { getDatabase, ref, query, limitToLast } from "firebase/database";

const db = getDatabase();
const recentPostsRef = query(ref(db, 'posts'), limitToLast(100));
```

This only defines a query. Data is read when a listener is attached or `get()` is called.

## Options / Props

| Event | When it fires |
| --- | --- |
| `child_added` | Once per existing child, then for each new child |
| `child_changed` | A child or any of its descendants changes |
| `child_removed` | An immediate child is removed; the snapshot holds the removed data |
| `child_moved` | The order of an item changes; always follows the `child_changed` that caused it |

| Constraint | Effect |
| --- | --- |
| `orderByChild(path)` / `orderByKey()` / `orderByValue()` | Sort order; only one per query |
| `limitToFirst(n)` / `limitToLast(n)` | At most `n` items from the start or end |
| `startAt(v)` / `startAfter(v)` | Items at or after / strictly after a key or value |
| `endAt(v)` / `endBefore(v)` | Items at or before / strictly before a key or value |
| `equalTo(v)` | Items equal to a key or value |

| Sort order | Sequence |
| --- | --- |
| `orderByChild`, `orderByValue` | `null`, `false`, `true`, numbers ascending, strings lexicographically, objects by key |
| `orderByKey` | Keys that parse as 32-bit integers ascending, then other keys lexicographically |

## Notes

- Ties are sorted by key. Limit and range constraints can be combined; a second order-by throws an error.
- With a limit, items that enter the window fire `child_added` and items that leave it fire `child_removed`.
- A query result is always a list, even for one match, so loop over it.
- Define `.indexOn` for the keys you query. Without an index, the client downloads the data and filters it locally.
- `child_added` listeners read existing children too, so do not use them alone to detect only new items.
- Detach a listener with the unsubscribe function its `on*()` call returns.
- Source: https://firebase.google.com/docs/database/usage/profile (unindexed queries, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/web/lists-of-data (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Index your data](./security-indexing-data.md)
- [Read and write data](./web-read-and-write.md)
- [Query-based rules](./security-rules-conditions.md)

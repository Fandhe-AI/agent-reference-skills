---
source: https://firebase.google.com/docs/database/web/read-and-write
---

# Read and write data (Web)

Set, read, update, delete and increment values with the modular SDK.

## Signature / Usage

### Write

```js
import { getDatabase, ref, set } from "firebase/database";

function writeUserData(userId, name, email, imageUrl) {
  const db = getDatabase();
  set(ref(db, 'users/' + userId), {
    username: name,
    email: email,
    profile_picture : imageUrl
  });
}
```

`set()` replaces everything at the path, including child nodes. It returns a `Promise` that settles when the server has committed or rejected the write:

```js
import { getDatabase, ref, set } from "firebase/database";

const db = getDatabase();
set(ref(db, 'users/' + userId), {
  username: name,
  email: email,
  profile_picture : imageUrl
})
.then(() => {
  // Data saved successfully!
})
.catch((error) => {
  // The write failed...
});
```

### Listen for changes

```js
import { getDatabase, ref, onValue } from "firebase/database";

const db = getDatabase();
const starCountRef = ref(db, 'posts/' + postId + '/starCount');
onValue(starCountRef, (snapshot) => {
  const data = snapshot.val();
  updateStarCount(postElement, data);
});
```

### Read once

`get()` asks the server first and falls back to the local cache:

```js
import { getDatabase, ref, child, get } from "firebase/database";

const dbRef = ref(getDatabase());
get(child(dbRef, `users/${userId}`)).then((snapshot) => {
  if (snapshot.exists()) {
    console.log(snapshot.val());
  } else {
    console.log("No data available");
  }
}).catch((error) => {
  console.error(error);
});
```

`onValue()` with `onlyOnce` can return the cached value immediately:

Adapted (not in the official docs): the top-level `return` is removed.

```js
import { getDatabase, ref, onValue } from "firebase/database";
import { getAuth } from "firebase/auth";

const db = getDatabase();
const auth = getAuth();

const userId = auth.currentUser.uid;
onValue(ref(db, '/users/' + userId), (snapshot) => {
  const username = (snapshot.val() && snapshot.val().username) || 'Anonymous';
  // ...
}, {
  onlyOnce: true
});
```

### Update several paths atomically

```js
import { getDatabase, ref, child, push, update } from "firebase/database";

function writeNewPost(uid, username, picture, title, body) {
  const db = getDatabase();

  // A post entry.
  const postData = {
    author: username,
    uid: uid,
    body: body,
    title: title,
    starCount: 0,
    authorPic: picture
  };

  // Get a key for a new Post.
  const newPostKey = push(child(ref(db), 'posts')).key;

  // Write the new post's data simultaneously in the posts list and the user's post list.
  const updates = {};
  updates['/posts/' + newPostKey] = postData;
  updates['/user-posts/' + uid + '/' + newPostKey] = postData;

  return update(ref(db), updates);
}
```

### Transaction

```js
import { getDatabase, ref, runTransaction } from "firebase/database";

function toggleStar(uid) {
  const db = getDatabase();
  const postRef = ref(db, '/posts/foo-bar-123');

  runTransaction(postRef, (post) => {
    if (post) {
      if (post.stars && post.stars[uid]) {
        post.starCount--;
        post.stars[uid] = null;
      } else {
        post.starCount++;
        if (!post.stars) {
          post.stars = {};
        }
        post.stars[uid] = true;
      }
    }
    return post;
  });
}
```

### Server-side increment

Adapted (not in the official docs): the `import` is moved out of the function, and the `user-posts` paths include the author's ID, as `writeNewPost()` writes them.

```js
import { getDatabase, increment, ref, update } from "firebase/database";

function addStar(uid, authorId, key) {
  const dbRef = ref(getDatabase());

  const updates = {};
  updates[`posts/${key}/stars/${uid}`] = true;
  updates[`posts/${key}/starCount`] = increment(1);
  updates[`user-posts/${authorId}/${key}/stars/${uid}`] = true;
  updates[`user-posts/${authorId}/${key}/starCount`] = increment(1);
  return update(dbRef, updates);
}
```

## Options / Props

| Function | Behavior |
| --- | --- |
| `set(ref, value)` | Replaces the data at the path |
| `update(ref, values)` | Writes only the given children; keys can be paths; all succeed or all fail |
| `remove(ref)` | Deletes the data; `null` in `set()` or `update()` does the same |
| `get(query)` | One-time read, server first |
| `onValue(query, cb, options?)` | Fires for the initial value and every change below the path; returns an unsubscribe function |
| `runTransaction(ref, updateFn)` | Re-runs `updateFn` with the current value until the write is accepted or aborted |
| `increment(delta)` | Atomic increment on the server |
| `off(query, eventType?, cb?)` | Removes listeners; not the recommended way |

## Notes

- Attach listeners at the lowest level needed. A listener at the root downloads the whole database.
- `snapshot.exists()` is `false` and `snapshot.val()` is `null` when there is no data.
- A transaction function can first receive `null` even when data exists, so it must handle `null`.
- `increment()` does not conflict, but it also does not detect a user who stars the same post twice. Enforce that with Security Rules.
- Writes update the local copy first and trigger local events immediately. The Web API does not persist data outside the session, so keep the page open until a write reaches the server.
- Detach a listener with the function that `onValue()` returns. `off()` on a parent does not remove listeners on its children.
- Corrected: the official text says `set()` and `update()` take a completion callback. In `@firebase/database` 1.1.8 (`firebase` 13.5.1) the modular functions return a `Promise` and take no callback.
- Corrected: the official `addStar()` puts an `import` statement inside a function, which is a syntax error.
- To test locally, run `firebase emulators:start` and connect with `connectDatabaseEmulator(db, host, port)`.
- Source: https://www.npmjs.com/package/firebase/v/13.5.1 (type definitions, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/web/read-and-write (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Lists of data](./web-lists-of-data.md)
- [Offline capabilities](./web-offline-capabilities.md)
- [Rule conditions](./security-rules-conditions.md)

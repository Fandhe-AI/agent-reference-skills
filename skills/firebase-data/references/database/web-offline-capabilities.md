---
source: https://firebase.google.com/docs/database/web/offline-capabilities
---

# Offline capabilities and presence (Web)

Run writes on the server when a client disconnects, observe the connection state and use server time.

## Signature / Usage

### Write on disconnect

```js
import { getDatabase, ref, onDisconnect } from "firebase/database";

const db = getDatabase();
const presenceRef = ref(db, "disconnectmessage");
// Write a string when this client loses connection
onDisconnect(presenceRef).set("I disconnected!");
```

Check that the operation was registered:

```js
onDisconnect(presenceRef).remove().catch((err) => {
  if (err) {
    console.error("could not establish onDisconnect event", err);
  }
});
```

Cancel it:

```js
const onDisconnectRef = onDisconnect(presenceRef);
onDisconnectRef.set("I disconnected");
// some time later when we change our minds
onDisconnectRef.cancel();
```

### Connection state

```js
import { getDatabase, ref, onValue } from "firebase/database";

const db = getDatabase();
const connectedRef = ref(db, ".info/connected");
onValue(connectedRef, (snap) => {
  if (snap.val() === true) {
    console.log("connected");
  } else {
    console.log("not connected");
  }
});
```

### Server time

```js
import { getDatabase, ref, onDisconnect, serverTimestamp } from "firebase/database";

const db = getDatabase();
const userLastOnlineRef = ref(db, "users/joe/lastOnline");
onDisconnect(userLastOnlineRef).set(serverTimestamp());
```

```js
import { getDatabase, ref, onValue } from "firebase/database";

const db = getDatabase();
const offsetRef = ref(db, ".info/serverTimeOffset");
onValue(offsetRef, (snap) => {
  const offset = snap.val();
  const estimatedServerTimeMs = new Date().getTime() + offset;
});
```

### Presence

Adapted (not in the official docs): the callback waits until both `onDisconnect` operations are registered before `set()` marks the user online, and it handles errors.

```js
import { getDatabase, ref, onValue, push, onDisconnect, set, serverTimestamp } from "firebase/database";

// Since I can connect from multiple devices or browser tabs, we store each connection instance separately
// any time that connectionsRef's value is null (i.e. has no children) I am offline
const db = getDatabase();
const myConnectionsRef = ref(db, 'users/joe/connections');

// stores the timestamp of my last disconnect (the last time I was seen online)
const lastOnlineRef = ref(db, 'users/joe/lastOnline');

const connectedRef = ref(db, '.info/connected');
onValue(connectedRef, async (snap) => {
  if (snap.val() === true) {
    // We're connected (or reconnected)! Do anything here that should happen only if online (or on reconnect)
    const con = push(myConnectionsRef);

    try {
      // When I disconnect, remove this device
      await onDisconnect(con).remove();

      // When I disconnect, update the last time I was seen online
      await onDisconnect(lastOnlineRef).set(serverTimestamp());

      // Add this device to my connections list
      // this value could contain info about the device or a timestamp too
      await set(con, true);
    } catch (err) {
      console.error("could not register presence", err);
    }
  }
});
```

## Options / Props

| Location or function | Meaning |
| --- | --- |
| `.info/connected` | Boolean connection state of this client only; not synchronized |
| `.info/serverTimeOffset` | Milliseconds to add to local time to estimate server time |
| `onDisconnect(ref).set / update / remove / cancel` | Operations the server runs on disconnect |
| `serverTimestamp()` | Placeholder replaced with the server time |

## Notes

- `onDisconnect` operations live on the server and run after a clean disconnect, a crash or a timeout. Security Rules are checked when the operation is registered and again when it runs.
- Adapted: the official text asks to queue the disconnect operations before marking the user online, but its example sets the connection first, registers `lastOnline` afterwards and does not wait for the results. If the registration of `remove()` failed, the user would stay online after disconnecting; if the one for `lastOnline` failed, the timestamp would stay old.
- `serverTimeOffset` is affected by network latency. Use it to detect clock differences above 1 second.
- `users/joe` is a fixed sample path. Build it from the signed-in user's ID and allow only that user to write it.
- Source: https://firebase.google.com/docs/database/web/offline-capabilities (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Read and write data](./web-read-and-write.md)
- [Presence with Cloud Firestore](../firestore/solutions-presence.md)

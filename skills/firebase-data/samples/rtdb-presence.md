---
source: https://firebase.google.com/docs/database/web/offline-capabilities
---

# Realtime Database: presence

Each tab of a user adds a connection. The server removes it on disconnect, also after a crash.

Adapted (not in the official docs): the official presence example with the ID of the signed-in user, and rules for it.

`database.rules.json`:

```json
{
  "rules": {
    "presence": {
      ".read": "auth !== null",
      "$uid": {
        ".write": "auth !== null && auth.uid === $uid",
        "connections": {
          "$connection": { ".validate": "newData.isBoolean()" }
        },
        "lastOnline": { ".validate": "newData.isNumber()" },
        "$other": { ".validate": false }
      }
    }
  }
}
```

App:

```js
import {
  getDatabase, onDisconnect, onValue, push, ref, serverTimestamp, set
} from "firebase/database";

// Call it after sign-in. Returns the function that stops listening.
export function trackPresence(uid) {
  const db = getDatabase();
  const myConnectionsRef = ref(db, `presence/${uid}/connections`);
  const lastOnlineRef = ref(db, `presence/${uid}/lastOnline`);

  return onValue(ref(db, '.info/connected'), async (snap) => {
    if (snap.val() !== true) return;
    const con = push(myConnectionsRef);
    try {
      // Register both operations before the user appears online
      await onDisconnect(con).remove();
      await onDisconnect(lastOnlineRef).set(serverTimestamp());
      await set(con, true);
    } catch (err) {
      console.error("could not register presence", err);
    }
  });
}

// A user is online while there is at least one connection
export function watchPresence(uid, callback) {
  return onValue(ref(getDatabase(), `presence/${uid}`), (snap) => {
    callback(snap.child('connections').exists(), snap.child('lastOnline').val());
  });
}
```

## Notes

- Call `initializeApp()` with your configuration, including `databaseURL`, first.
- Every signed-in user can read who is online. Narrow the `.read` rule if that is not wanted.
- Before the user signs out, call `goOffline()`, or remove the connection. Otherwise the user stays online until the tab closes.
- Source: https://firebase.google.com/docs/database/security/rules-conditions (auth and validation, retrieved 2026-12-23)
- Source: https://www.npmjs.com/package/firebase/v/13.5.1 (goOffline, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/web/offline-capabilities (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Offline capabilities](../references/database/web-offline-capabilities.md)
- [Rule conditions](../references/database/security-rules-conditions.md)

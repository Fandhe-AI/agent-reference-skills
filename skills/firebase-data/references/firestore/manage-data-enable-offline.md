---
source: https://firebase.google.com/docs/firestore/manage-data/enable-offline
---

# Offline data

Firestore caches the data your app actively uses, so you can write, read, listen to and query it offline. Local changes sync when the device is back online.

## Signature / Usage

Choose the cache at initialization (Web):

```
// Memory cache is the default if no config is specified.
initializeFirestore(app);

// This is the default behavior if no persistence is specified.
initializeFirestore(app, {localCache: memoryLocalCache()});

// Defaults to single-tab persistence if no tab manager is specified.
initializeFirestore(app, {localCache: persistentLocalCache(/*settings*/{})});

// Same as `initializeFirestore(app, {localCache: persistentLocalCache(/*settings*/{})})`,
// but more explicit about tab management.
initializeFirestore(app,
  {localCache:
    persistentLocalCache(/*settings*/{tabManager: persistentSingleTabManager()})
});

// Use multi-tab IndexedDb persistence.
initializeFirestore(app,
  {localCache:
    persistentLocalCache(/*settings*/{tabManager: persistentMultipleTabManager()})
  });
```

Change the cache size threshold, or disable cleanup:

Adapted (not in the official docs): the top-level `cacheSizeBytes` is moved into `persistentLocalCache()`, which also enables IndexedDB persistence.

```javascript
import { initializeFirestore, persistentLocalCache, CACHE_SIZE_UNLIMITED } from "firebase/firestore";

const firestoreDb = initializeFirestore(app, {
  localCache: persistentLocalCache({ cacheSizeBytes: CACHE_SIZE_UNLIMITED })
});
```

Check whether data came from the server or the cache:

```javascript
import { collection, onSnapshot, where, query } from "firebase/firestore";

const q = query(collection(db, "cities"), where("state", "==", "CA"));
onSnapshot(q, { includeMetadataChanges: true }, (snapshot) => {
    snapshot.docChanges().forEach((change) => {
        if (change.type === "added") {
            console.log("New city: ", change.doc.data());
        }

        const source = snapshot.metadata.fromCache ? "local cache" : "server";
        console.log("Data came from " + source);
    });
});
```

Disable and re-enable the network (reads come from the cache, writes are queued):

```javascript
import { disableNetwork } from "firebase/firestore";

await disableNetwork(db);
console.log("Network disabled!");
// Do offline actions
// ...
```

```javascript
import { enableNetwork } from "firebase/firestore";

await enableNetwork(db);
// Do online actions
// ...
```

## Options / Props

| Behavior | Detail |
| --- | --- |
| Default | Enabled on Android and Apple platforms, disabled on web |
| Conflict resolution | Multiple changes to one document: last write wins |
| `fromCache` | `true` means cached and possibly stale or incomplete |
| `includeMetadataChanges` | Needed to get events when only `SnapshotMetadata` changes |
| Offline `get` | A collection query with nothing cached returns an empty result; fetching a specific document returns an error |

## Notes

- **The cache is not cleared automatically between sessions.** If the web app handles sensitive data, ask whether the device is trusted before enabling persistence.
- Web persistence is supported only in Chrome, Safari and Firefox.
- Offline persistence exists only for Android, Apple and web; server client libraries do not support it, and pipeline operations do not either.
- Offline queries scan the whole local collection by default. With persistent cache, automatic local index creation can be enabled (it must be enabled on every app start); the SDK also provides index deletion.
- The official text says to call `enablePersistence` on web, while its code configures `localCache` with `persistentLocalCache()`. In `@firebase/firestore` 4.21.0 (`firebase` 13.5.1) `enableIndexedDbPersistence()` is deprecated in favor of `localCache`.
- Adapted: the official example passes only the top-level `cacheSizeBytes`. Without `localCache` the default is the memory cache, and in `@firebase/firestore` 4.21.0 the default memory provider does not receive that value; only the deprecated `enableIndexedDbPersistence()` and `enableMultiTabIndexedDbPersistence()` read it.
- Passing both the top-level `cacheSizeBytes` and `localCache` to `initializeFirestore` throws at initialization (per the 4.21.0 type definitions).
- Source: https://firebase.google.com/docs/firestore/manage-data/enable-offline (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Listen for realtime updates](./query-data-listen.md)
- [Pricing](./pricing.md)

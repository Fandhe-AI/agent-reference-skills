---
source: https://firebase.google.com/docs/database
---

# Realtime Database

A cloud-hosted NoSQL database that stores one JSON tree and synchronizes it to every connected client in realtime.

## Signature / Usage

Snippet taken from https://firebase.google.com/docs/database/web/start

```js
import { initializeApp } from "firebase/app";
import { getDatabase } from "firebase/database";

// TODO: Replace the following with your app's Firebase project configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
  // The value of `databaseURL` depends on the location of the database
  databaseURL: "https://DATABASE_NAME.firebaseio.com",
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);

// Initialize Realtime Database and get a reference to the service
const database = getDatabase(app);
```

## Options / Props

| Capability | Description |
| --- | --- |
| Realtime | Connected devices receive changes within milliseconds through data synchronization, not HTTP requests |
| Offline | Clients keep working while offline and synchronize when the connection returns |
| Direct client access | No application server is needed; Security Rules authorize and validate each operation |
| Multiple databases | On the Blaze plan, data can be split across database instances in one project, each with its own rules |

Locations and the URL format of each:

| Region | Description | Database URL |
| --- | --- | --- |
| `us-central1` | Iowa | `DATABASE_NAME.firebaseio.com` |
| `europe-west1` | Belgium | `DATABASE_NAME.europe-west1.firebasedatabase.app` |
| `asia-southeast1` | Singapore | `DATABASE_NAME.asia-southeast1.firebasedatabase.app` |

| Other storage option | Use it for |
| --- | --- |
| Cloud Firestore | Richer data models, queries, scalability and availability |
| Remote Config | Key-value pairs that change app behavior without an update |
| Cloud Storage | Images, video, audio and other user-generated files |

## Notes

- The location of a database instance cannot be changed after it is created. It does not control the location of other resources, such as Cloud Firestore databases or Cloud Storage buckets.
- The API only allows operations that run quickly, so plan the data structure around how users read it.
- Offline persistence to disk is a feature of the Apple and Android SDKs. The Web API does not persist data outside the session.
- Source: https://firebase.google.com/docs/database/locations (locations, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/web/read-and-write (no Web persistence, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on the Web](./web-start.md)
- [Structure data](./web-structure-data.md)
- [Security Rules](./security.md)
- [Cloud Firestore or Realtime Database](../firestore/rtdb-vs-firestore.md)

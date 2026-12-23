---
source: https://firebase.google.com/docs/database/web/start
---

# Get started on the Web

Create a database and connect the JavaScript SDK to it.

## Signature / Usage

1. In the Firebase console, open **Databases & Storage** > **Realtime Database** and click **Create database**.
2. Select a starting mode for the Security Rules (see the table below).
3. Choose a location, then click **Done**. This also enables the API in the Cloud API Manager.
4. Initialize the SDK with the database URL:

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

| Starting mode | Effect |
| --- | --- |
| Locked mode | Denies all reads and writes from mobile and web clients; authenticated application servers still have access |
| Test mode | Anyone can read and overwrite the data. After a trial period with unchanged rules, all requests are denied; the console shows the expiration date |

| Database URL | Location |
| --- | --- |
| `https://DATABASE_NAME.firebaseio.com` | `us-central1` |
| `https://DATABASE_NAME.REGION.firebasedatabase.app` | All other locations |

## Notes

- Prefer locked mode and add rules for signed-in users. Test mode exposes the data to everyone, including people who do not use your app.
- Corrected: this page says that by default only authenticated users can read or write. The Security Rules page says the default rules do not allow anyone access.
- Before launch: enable App Check, set up budget alerts, monitor the usage dashboard and review the launch checklist.
- Source: https://firebase.google.com/docs/database/security (default rules, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/web/start (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Read and write data](./web-read-and-write.md)
- [Structure data](./web-structure-data.md)
- [Security Rules](./security.md)
- [Scale with multiple databases](./usage-sharding.md)

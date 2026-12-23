---
source: https://firebase.google.com/docs/projects/multiprojects
---

# Multiple projects in one app

Select a Firebase project for each environment, or use more than one project in the same app.

## Signature / Usage

### Web

```javascript
// The following fields are REQUIRED:
//  - Project ID
//  - App ID
//  - API Key
const secondaryAppConfig = {
    projectId: "<PROJECT_ID>",
    appId: "<APP_ID>",
    apiKey: "<API_KEY>",
    // databaseURL: "...",
    // storageBucket: "...",
};
```

Adapted (not in the official docs): the official example uses the namespaced API. This is the modular API of `firebase` 13. Add `databaseURL` to the configuration to use Realtime Database.

```javascript
import { initializeApp } from "firebase/app";
import { getDatabase } from "firebase/database";

// Initialize another app with a different config
const secondaryApp = initializeApp(secondaryAppConfig, "secondary");
// Access services, such as the Realtime Database
const secondaryDatabase = getDatabase(secondaryApp);
```

### Node.js

Corrected: the official example calls `secondary.database()`, which `firebase-admin` 14 does not have. Adapted (not in the official docs): ES module imports, and the path of the key file comes from an environment variable.

```javascript
import { initializeApp, cert } from "firebase-admin/app";
import { getDatabase } from "firebase-admin/database";

// Initialize another app with a different config
const secondary = initializeApp({
  credential: cert(process.env.SECONDARY_SERVICE_ACCOUNT_PATH),
  databaseURL: "https://<DATABASE_NAME>.firebaseio.com",
}, "secondary");
// Access services, such as the Realtime Database
const secondaryDatabase = getDatabase(secondary);
```

## Options / Props

| Parameter of `initializeApp` | Description |
| --- | --- |
| `options` | Configuration of the project |
| `name` | Name of the app instance. Without it, you initialize the default app |

## Notes

- Pass the app instance to every service function: `getDatabase()` without an argument uses the default app.
- To change the environment, select the configuration at run time or at build time. Do not let a pre-production build fall back to the production configuration if a value is missing.
- A service account key gives access to its project. Keep the file outside the repository. On Google Cloud, prefer the attached service account, and give it roles in the second project.
- Databases outside `us-central1` have a URL of the form `https://<DATABASE_NAME>.<REGION>.firebasedatabase.app`.
- The official page also describes configuration files, build targets, and Analytics for iOS, Android, Unity, and C++. They are out of scope here.
- Source: https://firebase.google.com/docs/projects/multiprojects (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Environments](./dev-workflows-overview-environments.md)
- [Firebase CLI](../cli/overview.md) (project aliases)
- [Connect the Realtime Database emulator](../emulator-suite/connect_rtdb.md)

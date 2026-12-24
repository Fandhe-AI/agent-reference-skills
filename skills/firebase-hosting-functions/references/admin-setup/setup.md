---
source: https://firebase.google.com/docs/admin/setup
---

# Set up the Firebase Admin SDK

Install and initialize `firebase-admin` on a server. The Admin SDK has **full access** and ignores Security Rules, so never use it in code that runs on the devices of users.

## Signature / Usage

### Install

Node.js 22 or later:

```bash
npm install firebase-admin --save
```

### Initialize in Google environments

App Hosting, Cloud Run, App Engine, and Cloud Functions supply the credentials automatically:

```javascript
import { initializeApp } from 'firebase-admin/app';

const app = initializeApp();
```

### Initialize in other environments

Prefer [Workload Identity Federation](https://cloud.google.com/iam/docs/workload-identity-federation). If you must use a service account key, store the file outside the repository and set its path:

```bash
export GOOGLE_APPLICATION_CREDENTIALS="KEY_FILE_PATH"
```

Adapted (not in the official docs): the import is added.

```javascript
import { initializeApp, applicationDefault } from 'firebase-admin/app';

initializeApp({
    credential: applicationDefault(),
    databaseURL: 'https://<DATABASE_NAME>.firebaseio.com'
});
```

### Test on your computer with your own account

Authentication does not accept the credentials of the default gcloud client. Create an OAuth client ID of the type **Desktop app**, and pass its file:

```bash
gcloud auth application-default login \
  --client-id-file=PATH_TO_CLIENT_ID_FILE
```

Then set the project ID with `GOOGLE_CLOUD_PROJECT`, or in the code:

```javascript
import { initializeApp, applicationDefault } from 'firebase-admin/app';

initializeApp({
  credential: applicationDefault(),
  projectId: 'PROJECT_ID',
});
```

### Several apps

Adapted (not in the official docs): the imports are added.

```javascript
import { initializeApp, getApp } from 'firebase-admin/app';
import { getAuth } from 'firebase-admin/auth';
import { getDatabase } from 'firebase-admin/database';

// Initialize the default app
initializeApp(defaultAppConfig);

// Initialize another app with a different config
var otherApp = initializeApp(otherAppConfig, 'other');

console.log(getApp().name);  // '[DEFAULT]'
console.log(otherApp.name);     // 'other'

// Use the shorthand notation to retrieve the default app's services
const defaultAuth = getAuth();
const defaultDatabase = getDatabase();

// Use the otherApp variable to retrieve the other app's services
const otherAuth = getAuth(otherApp);
const otherDatabase = getDatabase(otherApp);
```

### OAuth 2.0 refresh token

Corrected: the official example passes the token itself as a string. In `firebase-admin` 14.7.0, `refreshToken()` reads a string as the **path of a JSON file** with `client_id`, `client_secret`, `refresh_token`, and `type`.

```javascript
import { initializeApp, refreshToken } from 'firebase-admin/app';

initializeApp({
  credential: refreshToken('path/to/refreshToken.json'),
  databaseURL: 'https://<DATABASE_NAME>.firebaseio.com'
});
```

### Compute Engine: access scopes

Realtime Database and Authentication need the scope `userinfo.email`, and `cloud-platform` or `firebase.database`. Check the scopes of the VM:

```bash
gcloud compute instances describe \
  INSTANCE_NAME \
  --format=json
```

To change them, you must **stop the VM**, which interrupts its service:

```bash
gcloud compute instances set-service-account \
  INSTANCE_NAME \
  --service-account "SERVICE_ACCOUNT_EMAIL" \
  --scopes "https://www.googleapis.com/auth/firebase.database,https://www.googleapis.com/auth/userinfo.email"
```

The command replaces all scopes. Include the scopes that other programs on the VM need.

## Options / Props

| Option of `initializeApp()` | Description |
| --- | --- |
| `credential` | `applicationDefault()`, `cert()`, or `refreshToken()` |
| `projectId` | Project ID; Authentication requires it with gcloud end user credentials |
| `databaseURL` | For the Realtime Database |
| `storageBucket` | Default bucket for Cloud Storage |

| Environment variable | Description |
| --- | --- |
| `GOOGLE_APPLICATION_CREDENTIALS` | Path of the credentials file. Applies to the current shell session |
| `GOOGLE_CLOUD_PROJECT` | Project ID |
| `FIREBASE_CONFIG` | Options as JSON (starts with `{`), or the path of a JSON file. App Hosting and Cloud Functions set it |

## Notes

- **A leaked key of any service account is dangerous.** If the project uses Authentication, the key can sign custom tokens and act as every user, even if the account has no IAM role. Never commit a key; delete it in the Google Cloud console if it leaks.
- Refresh tokens do not work with Cloud Firestore.
- Do not pass Admin SDK objects to the client SDK. See [best practices](../web-setup/best-practices.md).
- For a Node.js app of an end user, such as a desktop app, use the [client SDK](../web-setup/alt-setup.md).
- Other languages: Java, Python, Go, and .NET, and Dart (experimental). See the source page.
- Source: https://firebase.google.com/docs/admin/setup (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Service accounts](../projects/service-accounts.md)
- [Multiple projects](../projects/multiprojects.md)
- [Get started with Cloud Functions](../functions/get-started.md)

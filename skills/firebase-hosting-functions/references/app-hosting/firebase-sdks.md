---
source: https://firebase.google.com/docs/app-hosting/firebase-sdks
---

# Integrate Firebase SDKs

Initialize the Admin SDK and web SDK automatically, and use them for SSR.

## Signature / Usage

Admin SDK (also works on Cloud Run, App Engine, and Cloud Run functions):

```javascript
import { initializeApp } from 'firebase-admin/app';
const app = initializeApp();
```

JavaScript SDK (works in App Hosting):

```javascript
import { initializeApp } from 'firebase/app';
const app = initializeApp();
```

Override the Admin SDK options. A value starting with `{` is parsed as JSON; otherwise it is read as a file path:

```yaml
# apphosting.yaml

env:
  - variable: FIREBASE_CONFIG
    value: '{"databaseURL":"https://project-id-default-rtdb.firebaseio.com","projectId":"my-project-id"}'
```

Override the web app configuration:

```yaml
# apphosting.yaml

env:
  - variable: FIREBASE_WEBAPP_CONFIG
    value: '{"apiKey":"myApiKey","appId":"app:123","authDomain":"project-id.firebaseapp.com","databaseURL":"https://project-id-default-rtdb.firebaseio.com","messagingSenderId":"0123456789","projectId":"project-id","storageBucket":"project-id.firebasestorage.app"}'
```

Automatic initialization uses an npm `postinstall` script that reads `FIREBASE_WEBAPP_CONFIG` at install time. Outside Cloud Build, set it yourself:

Corrected: the value is valid JSON in single quotes. Replace the placeholders with your web app's configuration.
```bash
FIREBASE_WEBAPP_CONFIG='{"apiKey":"API_KEY","appId":"APP_ID","projectId":"PROJECT_ID"}' npm install firebase
```

For SSR, `FirebaseServerApp` runs server code in the *user* context (the Admin SDK has full administrative rights), supports App Check, and continues an Auth session created in the client. See [SSR apps](https://firebase.google.com/docs/web/ssr-apps) and protect backends with [App Check](https://firebase.google.com/docs/web/ssr-apps#use-app-check).

## Notes

- **pnpm disables `postinstall` scripts by default**, so no-argument initialization of the JavaScript SDK does not work until you allow it with [`allowBuilds`](https://pnpm.io/settings/build#allowbuilds) in `pnpm-workspace.yaml` (pnpm 10 and earlier: [`onlyBuiltDependencies`](https://pnpm.io/10.x/settings#onlybuiltdependencies)).
- The App Hosting emulator warns that JS SDK autoinit does not support pnpm (`firebase-tools` 16.0.1).
- Corrected: the official command writes `FIREBASE_WEBAPP_CONFIG="{...}"`. In double quotes the shell removes the quotes inside the JSON, and the `postinstall` script of `@firebase/util` 1.15.4 then treats the value as a file path, warns, and ignores it.
- After changing the Firebase project or web app, reinstall the SDK with the new value, and clear intermediate caches such as `.next/cache` if needed.
- Source: https://firebase.google.com/docs/app-hosting/firebase-sdks (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure a backend](./configure.md)
- [Test locally with the App Hosting emulator](./emulate.md)

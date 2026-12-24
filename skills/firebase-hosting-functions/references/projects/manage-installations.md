---
source: https://firebase.google.com/docs/projects/manage-installations
---

# Manage Firebase installations

The Firebase installations service gives each installation of an app a Firebase installation ID (FID). Cloud Messaging, Remote Config, Performance Monitoring, and other services use it. You usually do not need to call the SDK directly; you do, for example, to target, authenticate, or delete installations.

## Signature / Usage

### Get the installation ID (web)

```javascript
import { getInstallations, getId } from "firebase/installations";

const installations = getInstallations();
const installationId = await getId(installations);
console.log(installationId);
```

### Get an installation auth token (web)

Adapted (not in the official docs): the official example logs the token. This one does not, because the token is a credential.

```javascript
import { getInstallations, getToken } from "firebase/installations";

const installations = getInstallations();
const installationToken = await getToken(installations, /* forceRefresh */ true);
```

### React to a new ID (web)

```javascript
import { getInstallations, onIdChange } from "firebase/installations";

const installations = getInstallations();
onIdChange(installations, (newId) => {
  console.log(newId);
  // TODO: Handle new installation ID.
});
```

### Delete an installation

From the web app:

```javascript
import { getInstallations, deleteInstallations } from "firebase/installations";

const installations = getInstallations();
await deleteInstallations(installations);
```

From a server:

Adapted (not in the official docs): the modular API of `firebase-admin` 14 instead of `admin.installations()`, and the ID as a parameter.

```javascript
import { initializeApp } from "firebase-admin/app";
import { getInstallations } from "firebase-admin/installations";

initializeApp();

export async function deleteInstallation(idToDelete) {
  await getInstallations().deleteInstallation(idToDelete);
}
```

> [!CAUTION]
> The server call deletes any installation of the project. If a client sends the ID, check that the signed-in user owns this installation before you delete it.

## Options / Props

| Function (`firebase/installations`) | Result |
| --- | --- |
| `getInstallations(app?)` | `Installations` instance |
| `getId(installations)` | `Promise<string>` with the FID |
| `getToken(installations, forceRefresh?)` | `Promise<string>` with the auth token |
| `onIdChange(installations, callback)` | Function that unsubscribes the callback |
| `deleteInstallations(installations)` | `Promise<void>` |

## Notes

- Deleting an ID removes the data tied to it from the Firebase services within 180 days. It does **not** delete [Analytics data](https://support.google.com/firebase/answer/9019185#delete_analytics_data).
- Unless you disable all services that use the ID, a new one is created within a few days. It is not associated with the old one.
- An ID also changes when the user reinstalls the app or clears its cache, and it is deleted after 270 days of inactivity. If you store IDs on a server, handle changes.
- An auth token is a JWT with the FID, the project number, the app ID, and the expiration date. It is valid for one week by default and **cannot be revoked**. It is not a token of Firebase Authentication.
- To delete an ID from a server, the service account needs `firebaseinstallations.instances.delete`.
- Instance ID, the predecessor for Android and iOS, will shut down as early as September 29, 2027.
- Source: https://firebase.google.com/docs/projects/manage-installations (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Import segments](./import-segments.md)
- [Permissions](./iam-permissions.md)

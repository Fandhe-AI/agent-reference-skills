---
source: https://firebase.google.com/docs/projects/dev-workflows/general-security-guidelines
---

# General security guidelines

The most important security practices for pre-production and production environments. The [security checklist](https://firebase.google.com/support/guides/security-checklist) is more complete.

## Signature / Usage

Work locally if the environment is for one person or one test run:

Snippet taken from https://firebase.google.com/docs/hosting/test-preview-deploy

```bash
firebase emulators:start
```

Restrict a pre-production web app to the accounts of your domain with a blocking function:

Adapted (not in the official docs): the official page names a blocking function for this purpose without code. This function also requires a verified address.

```javascript
const { beforeUserSignedIn, HttpsError } = require("firebase-functions/identity");

exports.restrictToDomain = beforeUserSignedIn((event) => {
  const user = event.data;
  if (!user?.emailVerified || !user.email?.toLowerCase().endsWith("@example.com")) {
    throw new HttpsError("permission-denied", "Unauthorized email");
  }
});
```

## Options / Props

| Environment | Practice |
| --- | --- |
| Pre-production | Limit who can sign in with a blocking function that allows only users with email addresses of your domain |
| Pre-production | Share a temporary version of a web app with a [preview URL](../hosting/test-preview-deploy.md). This is **not** an access restriction |
| Pre-production | Use the [Local Emulator Suite](../emulator-suite/overview.md) if the environment does not have to persist |
| Pre-production | Set up Security Rules as in production |
| Production | Enable **and enforce** [App Check](https://firebase.google.com/docs/app-check) for all products that support it, before you have users |
| Production | Write robust [Security Rules](https://firebase.google.com/docs/rules) for Realtime Database, Cloud Firestore, and Cloud Storage |

## Notes

- With separate projects, an attacker who gets into a pre-production environment does not get data of real users.
- Corrected: the official page lists temporary preview URLs as a way to limit access. The official [Hosting page](../hosting/test-preview-deploy.md) says that they are hard to guess but **public**: anyone with the URL can open the app, which uses your real backend resources.
- A blocking function needs Firebase Authentication with Identity Platform. It controls sign-in, not the access to static files.
- Before you launch, use the [launch checklist](https://firebase.google.com/support/guides/launch-checklist).
- Source: https://firebase.google.com/docs/projects/dev-workflows/general-security-guidelines (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Environments](./dev-workflows-overview-environments.md)
- [Auth blocking events](../functions/auth-blocking-events.md)
- [API keys](./api-keys.md)

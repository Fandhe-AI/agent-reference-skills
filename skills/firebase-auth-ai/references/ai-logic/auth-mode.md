---
source: https://firebase.google.com/docs/ai-logic/auth-mode
---

# Authenticated-users mode

A project setting that requires every Gemini API request via Firebase AI Logic to come from an end user signed in with Firebase Authentication. Unauthenticated requests are blocked with a `401: unauthenticated` error.

## Signature / Usage

**Important:** the credentials must come from [Firebase Authentication](../auth/overview.md). If your app does not directly use it, enforcing this mode **blocks** your users' requests. To use another authentication solution, integrate Firebase Authentication with a [custom authentication system](../auth/where-to-start.md), where your authentication server produces custom signed tokens on sign-in.

After you implement Firebase Authentication, the app automatically sends the signed-in user's credentials with every request to Firebase AI Logic. With custom auth, you need to fetch a signed auth token to send with the request.

### Enforce the mode

1. Review the considerations in Notes.
2. [Set up Firebase Authentication](../auth/web-start.md) in the app.
3. In the Firebase console, go to **AI Services** > **AI Logic** > **Settings** tab.
4. Under **Authenticated-users mode**, turn **Enforce authenticated-users mode** to **Enforced**.
5. Review the confirmation dialog and click **Confirm**.

### Check the sign-in state before a request

With the mode enforced, send requests only while a user is signed in.

Snippet taken from <https://firebase.google.com/docs/auth/web/start>

```javascript
import { getAuth, onAuthStateChanged } from "firebase/auth";

const auth = getAuth();
onAuthStateChanged(auth, (user) => {
  if (user) {
    // User is signed in, see docs for a list of available properties
    // https://firebase.google.com/docs/reference/js/auth.user
    const uid = user.uid;
    // ...
  } else {
    // User is signed out
    // ...
  }
});
```

### Stop enforcing

In the same **Settings** tab, turn off **Enforce authenticated-users mode**, review the dialog, and click **Confirm**. Requests without Firebase Authentication credentials are then allowed, for the whole project.

## Options / Props

| Request or case | Effect while enforced |
| --- | --- |
| Gemini Developer API and Agent Platform Gemini API via Firebase AI Logic | Blocked without credentials |
| Requests that use server prompt templates | Blocked without credentials |
| REST *inference* requests, including `templateGenerateContent` and `templateStreamGenerateContent` | Blocked without credentials |
| REST *control-plane* requests (managing templates and configurations) | Not blocked (guarded by IAM) |
| `countTokens` (Count Tokens API) | Not blocked |
| Hybrid: cloud-hosted model | Blocked if unauthenticated |
| Hybrid: on-device model | Not blocked, whatever the auth state |
| Gemini Live API from web apps (Firebase JS SDK or Flutter web) | Blocked, **even for authenticated users** |
| Gemini API requests in the project that are not via Firebase AI Logic | Not blocked |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/auth-mode (retrieved 2026-12-23)
- The setting is **project-wide**: it applies to all apps registered in the project, and only to that project. It cannot be applied per user, per API, or per template.
- It is one way to secure Gemini API usage; it is still **critical** to also [enforce App Check](./app-check.md).
- Managing the setting needs the `firebasevertexai.configs.update` permission, included by default in Owner, Editor, Firebase Admin, and Firebase AI Logic Admin.
- On the official page, the **Settings** tab link points to the console's `ailogic/templates` URL, so follow the menu path above.
- The official page has no Web code for this mode. The snippet comes from the Firebase Authentication [get started guide](../auth/web-start.md).
- Source: https://firebase.google.com/docs/auth/web/start (retrieved 2026-12-23; the snippet)

### Before enforcing

Released app versions that do not use Firebase Authentication are **blocked**. Update all active clients first.

The official page also describes a requirement for older Flutter plugin versions, which is not covered here.

### Anonymous and email/password users

They count as *authenticated*, so their requests are not blocked. These methods are **not robust forms of authentication, especially for protecting a paid resource**, because by default they do not require identity verification. With their default implementation, less protection is possible even with this mode enforced. Make sure App Check is enforced too.

## Related

- [App Check](./app-check.md)
- [Security checklist](./security-checklist.md)
- [Anonymous authentication](../auth/web-anonymous-auth.md)

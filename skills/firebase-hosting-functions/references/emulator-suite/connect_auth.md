---
source: https://firebase.google.com/docs/emulator-suite/connect_auth
---

# Connect the Authentication emulator

Emulate Firebase Authentication: create and manage users for email/password, phone/SMS, SMS MFA, and identity providers, and prototype custom tokens.

## Signature / Usage

Start the suite:

```bash
firebase emulators:start
```

Web SDK, modular and namespaced.

Adapted (not in the official docs): the emulator is used only on `localhost`, so that a deployed app does not connect to it.

```javascript
import { getAuth, connectAuthEmulator } from "firebase/auth";

const auth = getAuth();
if (location.hostname === "localhost") {
  connectAuthEmulator(auth, "http://127.0.0.1:9099");
}
```

```javascript
const auth = firebase.auth();
if (location.hostname === "localhost") {
  auth.useEmulator("http://127.0.0.1:9099");
}
```

Admin SDKs connect automatically when this variable is set (no `http://`):

```bash
export FIREBASE_AUTH_EMULATOR_HOST="127.0.0.1:9099"
```

The Functions emulator sets it automatically. To use a shared emulator elsewhere, pass the same project ID as the CLI, to `initializeApp` or through the environment:

```javascript
admin.initializeApp({ projectId: "your-project-id" });
```

```bash
export GCLOUD_PROJECT="your-project-id"
```

Email verification and email-link sign-in print a URL to the terminal:

```text
i  To verify the email address customer@ex.com, follow this link:
http://127.0.0.1:9099/emulator/action?mode=verifyEmail&lang=en&oobCode=XYZ123&apiKey=fake-api-key
```

Opening it returns, for example:

```json
{
  "authEmulator": {
    "success": "The email has been successfully verified.",
    "email": "customer@example.com"
  }
}
```

Password reset prints a similar URL with a `newPassword` parameter that you can change:

```text
http://127.0.0.1:9099/emulator/action?mode=resetPassword&oobCode=XYZ!23&apiKey=fake-api-key&newPassword=YOUR_NEW_PASSWORD
```

Scripts can drive the flows through REST: [signUp](https://firebase.google.com/docs/reference/rest/auth#section-create-email-password), [out-of-band codes](https://firebase.google.com/docs/reference/rest/auth#section-auth-emulator-oob), [SMS codes](https://firebase.google.com/docs/reference/rest/auth#section-auth-emulator-smsverification), and [clear accounts](https://firebase.google.com/docs/reference/rest/auth#section-auth-emulator-clearaccounts). For phone auth, no SMS is sent: the code is printed to the terminal; call `signInWithPhoneNumber`, fetch the code, and call `confirmationResult.confirm(code)`.

### Identity providers

For SDK-driven flows (`signInWithPopup`, `signInWithRedirect`), the emulator serves a local sign-in page with mock accounts. For manual credential flows, only ID-token (JWT) providers such as Google and Apple work with `signInWithCredential`; access-token providers (Facebook, Twitter) do not. In tests you can pass a literal JSON string as the token:

```javascript
firebase.auth().signInWithCredential(firebase.auth.GoogleAuthProvider.credential(
  '{"sub": "abc123", "email": "foo@example.com", "email_verified": true}'
));
```

`sub` is the user key; change it to sign in another user, or use `new firebase.auth.OAuthProvider('yahoo.com')` and other provider IDs.

## Options / Props

| Project type | Behavior |
| --- | --- |
| Real | Emulate any supported product; products not emulated use **live** resources |
| Demo (`demo-` prefix) | No live resources; calls to products without a running emulator fail |

## Notes

- Choose the project with `firebase use` or `--project`, and use one project ID everywhere. Prefer demo projects.
- **For the emulator only:** its ID tokens are unsigned, and with `FIREBASE_AUTH_EMULATOR_HOST` set the Admin SDK accepts them (`verifyIdToken`, `createSessionCookie`). Never set that variable in production. Production services reject these tokens.
- Differences from production: custom token signatures and expiry are not checked; no rate limiting or anti-abuse; no IAM; no emails or SMS are sent; test phone numbers with fixed codes are unsupported; reCAPTCHA and APN flows are disabled.
- Blocking functions: the emulator writes the user twice, so `getAuth().getUser()` works in `beforeSignIn` there but fails for a new user in production.
- On mobile, email-link sign-in opens on the web platform in the emulator.
- Adapted: the official examples do not check where the app runs. The `location.hostname` check is the one that the official namespaced Firestore example uses.
- Corrected: the official text writes `signinWithPopup` and `signInWithCredentials`; the methods are `signInWithPopup` and `signInWithCredential`.
- Source: https://firebase.google.com/docs/emulator-suite/connect_auth (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Connect your app and prototype](./connect_and_prototype.md)
- [Authentication triggers](../functions/auth-events.md)
- [Auth blocking triggers](../functions/auth-blocking-events.md)

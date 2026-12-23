---
source: https://firebase.google.com/docs/auth/web/email-link-auth
---

# Email Link (Passwordless) Sign-In

Sign in a user by emailing a link. Completing the flow also verifies the email address.

## Signature / Usage

Enable **Email/Password** and then **Email link (passwordless sign-in)** under **Security > Authentication > Sign-in method**, and add your domain under **Settings > Authorized domains**. Projects created after April 28, 2025 do not authorize `localhost` by default; authorizing it in production is strongly discouraged.

### Send the link

```javascript
const actionCodeSettings = {
  // URL you want to redirect back to. The domain (www.example.com) for this
  // URL must be in the authorized domains list in the Firebase Console.
  url: 'https://www.example.com/finishSignUp?cartId=1234',
  // This must be true.
  handleCodeInApp: true,
  iOS: {
    bundleId: 'com.example.ios'
  },
  android: {
    packageName: 'com.example.android',
    installApp: true,
    minimumVersion: '12'
  },
  // The domain must be configured in Firebase Hosting and owned by the project.
  linkDomain: 'custom-domain.com'
};
```

```javascript
import { getAuth, sendSignInLinkToEmail } from "firebase/auth";

const auth = getAuth();
sendSignInLinkToEmail(auth, email, actionCodeSettings)
  .then(() => {
    // The link was successfully sent. Inform the user.
    // Save the email locally so you don't need to ask the user for it again
    // if they open the link on the same device.
    window.localStorage.setItem('emailForSignIn', email);
    // ...
  })
  .catch((error) => {
    const errorCode = error.code;
    const errorMessage = error.message;
    // ...
  });
```

### Complete the sign-in

The user must supply the email address the link was sent to. Do not pass the email in redirect URL parameters and reuse it, which may enable session injection. Use an HTTPS URL in production.

```javascript
import { getAuth, isSignInWithEmailLink, signInWithEmailLink } from "firebase/auth";

// Confirm the link is a sign-in with email link.
const auth = getAuth();
if (isSignInWithEmailLink(auth, window.location.href)) {
  // Additional state parameters can also be passed via URL.
  // This can be used to continue the user's intended action before triggering
  // the sign-in operation.
  // Get the email if available. This should be available if the user completes
  // the flow on the same device where they started it.
  let email = window.localStorage.getItem('emailForSignIn');
  if (!email) {
    // User opened the link on a different device. To prevent session fixation
    // attacks, ask the user to provide the associated email again. For example:
    email = window.prompt('Please provide your email for confirmation');
  }
  // The client SDK will parse the code from the link for you.
  signInWithEmailLink(auth, email, window.location.href)
    .then((result) => {
      // Clear email from storage.
      window.localStorage.removeItem('emailForSignIn');
      // You can access the new user by importing getAdditionalUserInfo
      // and calling it with result:
      // getAdditionalUserInfo(result)
      // You can access the user's profile via:
      // getAdditionalUserInfo(result)?.profile
      // You can check if the user is new or existing:
      // getAdditionalUserInfo(result)?.isNewUser
    })
    .catch((error) => {
      // Some error occurred, you can inspect the code: error.code
      // Common errors could be invalid email and invalid or expired OTPs.
    });
}
```

On completion, previous unverified sign-in mechanisms are removed from the user and existing sessions are invalidated (for example, an unverified password set by someone else for the same email).

The link format is the same as for other email actions; see [custom email handler](./custom-email-handler.md). Completing sign-in in mobile apps is covered by the Android and Apple platform guides.

### Link or re-authenticate with an email link

```javascript
import { getAuth, linkWithCredential, EmailAuthProvider } from "firebase/auth";

// Construct the email link credential from the current URL.
const credential = EmailAuthProvider.credentialWithLink(
  email, window.location.href);

// Link the credential to the current user.
const auth = getAuth();
linkWithCredential(auth.currentUser, credential)
  .then((usercred) => {
    // The provider is now successfully linked.
    // The phone user can now sign in with their phone number or email.
  })
  .catch((error) => {
    // Some error occurred.
  });
```

Re-authentication is the same with `reauthenticateWithCredential(auth.currentUser, credential)`.

The link may open on a device where the original user is not signed in. Then show an error asking the user to open it on the same device; state about the operation and the user ID can be passed in the link.

## Options / Props

`ActionCodeSettings` fields.

| Field | Description |
| --- | --- |
| `url` | Deep link to embed, plus state to pass along. Its domain must be authorized |
| `handleCodeInApp` | Must be `true` for email link sign-in |
| `android`, `iOS` | Whether to create a web-only or mobile link |
| `linkDomain` | Custom Hosting link domain to use for mobile app links. Defaults to for example `PROJECT_ID.firebaseapp.com` |
| `dynamicLinkDomain` | Deprecated. Do not specify |

## Notes

- Source: https://firebase.google.com/docs/auth/web/email-link-auth (retrieved 2026-12-23)
- Dynamic Links shut down on August 25, 2025, which affects email link authentication for mobile apps, OAuth flows for Android apps using older Auth SDKs, and Cordova OAuth support. Upgrade the SDK and follow the [Dynamic Links deprecation FAQ](https://firebase.google.com/support/dynamic-links-faq#impacts-on-email-link-authentication).
- Projects created on or after September 15, 2023 have email enumeration protection enabled by default, which disables `fetchSignInMethodsForEmail()` (formerly recommended for identifier-first flows). Disabling the protection is not recommended.
- The default link email includes a timestamp in the subject and body so that later emails are not collapsed into one thread.
- Corrected from the official docs: the page's field description writes `ios`, but the SDK type (`ActionCodeSettings` in `@firebase/auth` 1.13.13) and the official example use `iOS`.

## Related

- [Custom email handler](./custom-email-handler.md)
- [Email action links (Admin SDK)](./admin-email-action-links.md)

---
source: https://firebase.google.com/docs/auth/admin/email-action-links
---

# Email Action Links (Admin SDK)

Generate password reset, email verification, and email link sign-in links so you can send them with your own templates and mail service (for branding, localization, or context).

## Signature / Usage

```javascript
const actionCodeSettings = {
  // URL you want to redirect back to. The domain (www.example.com) for
  // this URL must be whitelisted in the Firebase Console.
  url: 'https://www.example.com/checkout?cartId=1234',
  // This must be true for email link sign-in.
  handleCodeInApp: true,
  iOS: {
    bundleId: 'com.example.ios',
  },
  android: {
    packageName: 'com.example.android',
    installApp: true,
    minimumVersion: '12',
  },
  // The domain must be configured in Firebase Hosting and owned by the project.
  linkDomain: 'custom-domain.com',
};
```

Password reset (the user must exist):

```javascript
// Admin SDK API to generate the password reset link.
const userEmail = 'user@example.com';
getAuth()
  .generatePasswordResetLink(userEmail, actionCodeSettings)
  .then((link) => {
    // Construct password reset email template, embed the link and send
    // using custom SMTP server.
    return sendCustomPasswordResetEmail(userEmail, displayName, link);
  })
  .catch((error) => {
    // Some error occurred.
  });
```

Email verification (the user must exist):

```javascript
// Admin SDK API to generate the email verification link.
const useremail = 'user@example.com';
getAuth()
  .generateEmailVerificationLink(useremail, actionCodeSettings)
  .then((link) => {
    // Construct email verification template, embed the link and send
    // using custom SMTP server.
    return sendCustomVerificationEmail(useremail, displayName, link);
  })
  .catch((error) => {
    // Some error occurred.
  });
```

Sign-in link (`actionCodeSettings` is required; the user need not exist, so it can sign up new users). Email link sign-in must be [enabled](./web-email-link-auth.md) first.

```javascript
// Admin SDK API to generate the sign in with email link.
const useremail = 'user@example.com';
getAuth()
  .generateSignInWithEmailLink(useremail, actionCodeSettings)
  .then((link) => {
    // Construct sign-in with email link template, embed the link and
    // send using custom SMTP server.
    return sendSignInEmail(useremail, displayName, link);
  })
  .catch((error) => {
    // Some error occurred.
  });
```

## Options / Props

`ActionCodeSettings`:

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | string | State / continue URL: the `continueUrl` query parameter in the web action widget, or in the Hosting link when the app handles it |
| `iOS` | `{bundleId: string}` \| undefined | Whether to create a web-only or mobile link for Apple devices |
| `android` | `{packageName: string, installApp?: boolean, minimumVersion?: string}` \| undefined | Same for Android |
| `handleCodeInApp` | boolean \| undefined | Default `false`: web widget first, then redirect to the app. `true`: Universal Link / Android App Link opened by the app |
| `linkDomain` | string \| undefined | Custom Hosting link domain to use; default such as `PROJECT_ID.firebaseapp.com` |
| `dynamicLinkDomain` | string \| undefined | Deprecated. Do not specify |

## Notes

- Source: https://firebase.google.com/docs/auth/admin/email-action-links (retrieved 2026-12-23)
- `sendCustomPasswordResetEmail`, `sendCustomVerificationEmail`, `sendSignInEmail`, and `displayName` are your own code.
- The `url` domain must be allowlisted in the Firebase console; `linkDomain` must be configured in Firebase Hosting.
- If you replace the default landing page, see [custom email handlers](./custom-email-handler.md). For mobile links, see <https://firebase.google.com/docs/auth/web/passing-state-in-email-actions>.

## Related

- [Custom email handler](./custom-email-handler.md)
- [Email link sign-in](./web-email-link-auth.md)

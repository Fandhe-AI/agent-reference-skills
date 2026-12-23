---
source: https://firebase.google.com/docs/auth/web/passing-state-in-email-actions
---

# Passing State in Email Actions

Pass state through a continue URL when sending password reset or email verification emails, so the user can return to the app, and choose whether a mobile app handles the link.

## Signature / Usage

Add the continue URL's domain to **Authorized domains**. Then pass an `ActionCodeSettings` object when sending the email. This example sends a verification link that opens in a mobile app first, using the custom Hosting domain `custom-domain.com`.

```javascript
const actionCodeSettings = {
  url: 'https://www.example.com/?email=' + firebase.auth().currentUser.email,
  iOS: {
    bundleId: 'com.example.ios'
  },
  android: {
    packageName: 'com.example.android',
  },
  handleCodeInApp: true,
  // Specify a custom Hosting link domain to use. The domain must be
  // configured in Firebase Hosting and owned by the project.
  linkDomain: "custom-domain.com"
};
firebase.auth().currentUser.sendEmailVerification(actionCodeSettings)
  .then(function() {
    // Verification email sent.
  })
  .catch(function(error) {
    // Error occurred. Inspect error.code.
  });
```

## Options / Props

| Parameter | Type | Description |
| --- | --- | --- |
| `url` | string | State or continue URL. Handled by the web action widgets, it is the deep link in the `continueUrl` query parameter; handled in the app, the `continueUrl` parameter in the deep link of the Hosting link |
| `iOS` | `{bundleId}` | Helps decide whether to create a web-only or mobile link opened on Apple devices |
| `android` | `{packageName, installApp, minimumVersion}` | The same for Android devices |
| `handleCodeInApp` | boolean | `false` (default): the code goes to the web widget first, then redirects to the app if installed. `true`: sent as a Universal Link or Android App Link and opened by the app if installed |
| `linkDomain` | string | Which custom Hosting link domain to use; otherwise the default, such as `PROJECT_ID.firebaseapp.com` |
| `dynamicLinkDomain` | string | Deprecated; don't specify it |

## Notes

- Source: https://firebase.google.com/docs/auth/web/passing-state-in-email-actions (retrieved 2026-12-23)
- The official example uses the namespaced API (`firebase/compat/auth`). In the modular API, pass the same object to `sendEmailVerification(user, actionCodeSettings)` or `sendPasswordResetEmail(auth, email, actionCodeSettings)`.
- Firebase Dynamic Links shut down on August 25, 2025. Email link authentication for mobile apps, OAuth flows for Android apps on older SDKs, and Cordova OAuth for web apps need a newer SDK and extra steps; see the [Dynamic Links deprecation FAQ](https://firebase.google.com/support/dynamic-links-faq#impacts-on-email-link-authentication).
- Mobile links need Hosting links: for Android, the package name and SHA-1 and SHA-256 in project settings and an intent filter; for iOS, the domain as an Associated Domain.
- When you handle the action yourself, read `oobCode` from the deep link and apply it with `applyActionCode`, for example to verify the email. Handled in the app, the link carries `oobCode`, `mode`, `apiKey`, and `continueUrl`.
- The example puts the email address in the continue URL; treat query parameters as visible to anyone who sees the link.

## Related

- [Custom email handlers](./custom-email-handler.md)
- [Email action links (Admin SDK)](./admin-email-action-links.md)
- [Email link authentication](./web-email-link-auth.md)

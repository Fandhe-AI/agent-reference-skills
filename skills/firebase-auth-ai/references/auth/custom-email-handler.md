---
source: https://firebase.google.com/docs/auth/custom-email-handler
---

# Custom Email Action Handler

Host your own page for password reset, email change revocation, and email verification links instead of the default Firebase Hosting handler.

## Signature / Usage

Links carry query parameters:

```text
https://example.com/usermgmt?mode=resetPassword&oobCode=ABC123&apiKey=AIzaSy...&lang=fr
```

Dispatch on `mode`:

```javascript
import { initializeApp } from "firebase/app";
import { getAuth } from "firebase/auth";

document.addEventListener('DOMContentLoaded', () => {
  // TODO: Implement getParameterByName()

  // Get the action to complete.
  const mode = getParameterByName('mode');
  // Get the one-time code from the query parameter.
  const actionCode = getParameterByName('oobCode');
  // (Optional) Get the continue URL from the query parameter if available.
  const continueUrl = getParameterByName('continueUrl');
  // (Optional) Get the language code if available.
  const lang = getParameterByName('lang') || 'en';

  // Configure the Firebase SDK.
  // This is the minimum configuration required for the API to be used.
  const config = {
    'apiKey': "YOUR_API_KEY" // Copy this key from the web initialization
                             // snippet found in the Firebase console.
  };
  const app = initializeApp(config);
  const auth = getAuth(app);

  // Handle the user management action.
  switch (mode) {
    case 'resetPassword':
      // Display reset password handler and UI.
      handleResetPassword(auth, actionCode, continueUrl, lang);
      break;
    case 'recoverEmail':
      // Display email recovery handler and UI.
      handleRecoverEmail(auth, actionCode, lang);
      break;
    case 'verifyEmail':
      // Display email verification handler and UI.
      handleVerifyEmail(auth, actionCode, continueUrl, lang);
      break;
    default:
      // Error: invalid mode.
  }
}, false);
```

Password reset: verify the code, then confirm the new password.

```javascript
import { verifyPasswordResetCode, confirmPasswordReset } from "firebase/auth";

function handleResetPassword(auth, actionCode, continueUrl, lang) {
  // Localize the UI to the selected language as determined by the lang
  // parameter.

  // Verify the password reset code is valid.
  verifyPasswordResetCode(auth, actionCode).then((email) => {
    const accountEmail = email;

    // TODO: Show the reset screen with the user's email and ask the user for
    // the new password.
    const newPassword = "...";

    // Save the new password.
    confirmPasswordReset(auth, actionCode, newPassword).then((resp) => {
      // Password reset has been confirmed and new password updated.

      // TODO: Display a link back to the app, or sign-in the user directly
      // if the page belongs to the same domain as the app:
      // auth.signInWithEmailAndPassword(accountEmail, newPassword);

      // TODO: If a continue URL is available, display a button which on
      // click redirects the user back to the app via continueUrl with
      // additional state determined from that URL's parameters.
    }).catch((error) => {
      // Error occurred during confirmation. The code might have expired or the
      // password is too weak.
    });
  }).catch((error) => {
    // Invalid or expired action code. Ask user to try to reset the password
    // again.
  });
}
```

Email change revocation: check the code, apply it, and offer a password reset.

```javascript
import { checkActionCode, applyActionCode, sendPasswordResetEmail } from "firebase/auth";

function handleRecoverEmail(auth, actionCode, lang) {
  // Localize the UI to the selected language as determined by the lang
  // parameter.
  let restoredEmail = null;
  // Confirm the action code is valid.
  checkActionCode(auth, actionCode).then((info) => {
    // Get the restored email address.
    restoredEmail = info['data']['email'];

    // Revert to the old email.
    return applyActionCode(auth, actionCode);
  }).then(() => {
    // Account email reverted to restoredEmail

    // TODO: Display a confirmation message to the user.

    // You might also want to give the user the option to reset their password
    // in case the account was compromised:
    sendPasswordResetEmail(auth, restoredEmail).then(() => {
      // Password reset confirmation sent. Ask user to check their email.
    }).catch((error) => {
      // Error encountered while sending password reset code.
    });
  }).catch((error) => {
    // Invalid code.
  });
}
```

Email verification: apply the code only after a user click, so email security scanners that prefetch links cannot redeem it.

```javascript
import { applyActionCode } from "firebase/auth";

function handleVerifyEmail(auth, actionCode, continueUrl, lang) {
  // Localize the UI to the selected language as determined by the lang
  // parameter.
  // Show the confirmation button and apply the action code only after
  // the user clicks it.
  const confirmButton = document.getElementById('confirm-verify-email');
  if (!confirmButton) {
    return;
  }
  confirmButton.hidden = false;
  confirmButton.addEventListener('click', () => {
    confirmButton.disabled = true;
    applyActionCode(auth, actionCode).then(() => {
      // Email address has been verified. Display a confirmation
      // message, and if continueUrl is available, provide a button
      // that redirects back to the app.
    }).catch((error) => {
      confirmButton.disabled = false;
      // Code is invalid, expired, or failed due to a network error.
      // Ask the user to verify their email address again if needed.
    });
  });
}
```

Host the page (for example on Firebase Hosting), then set it under **Security > Authentication > Templates**: edit any email type, click **customize action URL**. The URL applies to all templates. With a custom domain, set it even without a custom handler so links use your domain instead of `firebaseapp.com`.

## Options / Props

| Parameter | Description |
| --- | --- |
| `mode` | `resetPassword`, `recoverEmail`, or `verifyEmail` |
| `oobCode` | One-time code |
| `apiKey` | The project's API key |
| `continueUrl` | Optional state passed back to the app; needs `ActionCodeSettings` with a continue URL |
| `lang` | Optional BCP47 locale, set in the console or with `auth.languageCode`; keep it consistent with the email template |

## Notes

- Source: https://firebase.google.com/docs/auth/custom-email-handler (retrieved 2026-12-23)
- After rotating or deleting the API key used by Firebase Auth, links may fail with `auth/invalid-api-key`. With Firebase Hosting, redeploy (`firebase deploy --only hosting`) to regenerate the cached config; to change the backend key mapping, contact Support.
- `getParameterByName()` is for you to implement.

## Related

- [Email action links (Admin SDK)](./admin-email-action-links.md)
- [Custom email domain](./email-custom-domain.md)

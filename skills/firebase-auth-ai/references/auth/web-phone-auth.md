---
source: https://firebase.google.com/docs/auth/web/phone-auth
---

# Phone Number Sign-In (Web)

Sign in a user by sending an SMS message with a one-time code to the user's phone, protected by a reCAPTCHA verifier. [FirebaseUI](./web-firebaseui.md) offers a drop-in widget for the same flow.

## Signature / Usage

In the console, enable the **Phone** sign-in provider, set an **SMS region policy** (new projects allow no regions by default), and add your app's domain to **Authorized domains**.

### Set up the reCAPTCHA verifier

The language code of the Auth instance localizes both the reCAPTCHA and the SMS message.

```javascript
import { getAuth } from "firebase/auth";

const auth = getAuth();
auth.languageCode = 'it';
// To apply the default browser preference instead of explicitly setting it.
// auth.useDeviceLanguage();
```

Invisible reCAPTCHA, attached to the ID of the button that submits the sign-in form:

```javascript
import { getAuth, RecaptchaVerifier } from "firebase/auth";

const auth = getAuth();
window.recaptchaVerifier = new RecaptchaVerifier(auth, 'sign-in-button', {
  'size': 'invisible',
  'callback': (response) => {
    // reCAPTCHA solved, allow signInWithPhoneNumber.
    onSignInSubmit();
  }
});
```

Or the visible widget, with a container ID and optional callbacks:

```javascript
import { getAuth, RecaptchaVerifier } from "firebase/auth";

const auth = getAuth();
window.recaptchaVerifier = new RecaptchaVerifier(auth, 'recaptcha-container', {
  'size': 'normal',
  'callback': (response) => {
    // reCAPTCHA solved, allow signInWithPhoneNumber.
    // ...
  },
  'expired-callback': () => {
    // Response expired. Ask user to solve reCAPTCHA again.
    // ...
  }
});
```

Optionally pre-render it to get the widget ID:

```javascript
recaptchaVerifier.render().then((widgetId) => {
  window.recaptchaWidgetId = widgetId;
});
```

```javascript
const recaptchaResponse = grecaptcha.getResponse(recaptchaWidgetId);
```

### Send the verification code

```javascript
import { getAuth, signInWithPhoneNumber } from "firebase/auth";

const phoneNumber = getPhoneNumberFromUserInput();
const appVerifier = window.recaptchaVerifier;

const auth = getAuth();
signInWithPhoneNumber(auth, phoneNumber, appVerifier)
    .then((confirmationResult) => {
      // SMS sent. Prompt user to type the code from the message, then sign the
      // user in with confirmationResult.confirm(code).
      window.confirmationResult = confirmationResult;
      // ...
    }).catch((error) => {
      // Error; SMS not sent
      // ...
    });
```

If sending fails, reset the reCAPTCHA so the user can try again:

```javascript
grecaptcha.reset(window.recaptchaWidgetId);

// Or, if you haven't stored the widget ID:
window.recaptchaVerifier.render().then(function(widgetId) {
  grecaptcha.reset(widgetId);
});
```

### Sign in with the code

```javascript
const code = getCodeFromUserInput();
confirmationResult.confirm(code).then((result) => {
  // User signed in successfully.
  const user = result.user;
  // ...
}).catch((error) => {
  // User couldn't sign in (bad verification code?)
  // ...
});
```

To get an `AuthCredential` instead of calling `confirm`:

```javascript
var credential = firebase.auth.PhoneAuthProvider.credential(confirmationResult.verificationId, code);
```

```javascript
firebase.auth().signInWithCredential(credential);
```

### Integration testing with fictional numbers

Use this only in test environments, with fictional phone numbers. Never enable it in a production app.

```javascript
// Turn off phone auth app verification.
firebase.auth().settings.appVerificationDisabledForTesting = true;

var phoneNumber = "+16505554567";
var testVerificationCode = "123456";

// This will render a fake reCAPTCHA as appVerificationDisabledForTesting is true.
// This will resolve after rendering without app verification.
var appVerifier = new firebase.auth.RecaptchaVerifier('recaptcha-container');
// signInWithPhoneNumber will call appVerifier.verify() which will resolve with a fake
// reCAPTCHA response.
firebase.auth().signInWithPhoneNumber(phoneNumber, appVerifier)
    .then(function (confirmationResult) {
      // confirmationResult can resolve with the fictional testVerificationCode above.
      return confirmationResult.confirm(testVerificationCode)
    }).catch(function (error) {
      // Error; SMS not sent
      // ...
    });
```

## Options / Props

| Name | Description |
| --- | --- |
| `size` | `invisible` or `normal` |
| `callback` | Called when the user solves the reCAPTCHA |
| `expired-callback` | Called when the response expires before the form is submitted |
| `appVerificationDisabledForTesting` | Disables app verification; only fictional numbers can complete sign-in |
| Fictional phone numbers | Up to 10 per project, each with a 6-digit code, set under **Phone numbers for testing** |

## Notes

- Source: https://firebase.google.com/docs/auth/web/phone-auth (retrieved 2026-12-23)
- Phone-only authentication is less secure than other methods: possession of a number can move between users, and on multi-profile devices anyone who can receive SMS can sign in. Offer it alongside more secure methods and tell users about the tradeoff.
- Phone numbers that end users provide are sent to and stored by Google to improve spam and abuse prevention; get appropriate end-user consent first.
- Tell users that they might receive an SMS and that standard rates apply.
- `localhost` is not allowed as a hosted domain for phone auth.
- Firebase limits the SMS messages sent to one number in a period of time; see [limits](./limits.md). During development use a fictional number.
- The official page shows the `AuthCredential` and testing snippets only with the namespaced API (`firebase/compat/auth`). The modular API has `PhoneAuthProvider.credential` and `auth.settings.appVerificationDisabledForTesting`.
- Fictional numbers must not exist already (555 numbers such as `+1 650-555-3434` work), must be correctly formatted, and should be hard to guess and changed often: their ID tokens are signed like real ones. A [custom claim](./admin-custom-claims.md) can mark them as test users. Don't hardcode them in a production app.
- With verification disabled, a visible mock reCAPTCHA resolves itself after `render()`; an invisible one resolves on `verify()` or a click on the button anchor.
- Set the disabling flag before rendering the `RecaptchaVerifier`.

## Related

- [SMS multi-factor authentication](./web-multi-factor.md)
- [Authentication limits](./limits.md)

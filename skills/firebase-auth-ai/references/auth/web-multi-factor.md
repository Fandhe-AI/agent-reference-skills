---
source: https://firebase.google.com/docs/auth/web/multi-factor
---

# SMS Multi-Factor Authentication (Web)

Add SMS as a second factor, enroll users, and complete sign-in with the second factor. Requires upgrading to [Firebase Authentication with Identity Platform](https://firebase.google.com/docs/auth#identity-platform). For authenticator apps, see [TOTP MFA](./web-totp-mfa.md).

## Signature / Usage

Prerequisites:

1. Enable at least one provider that supports MFA: every provider except phone auth, anonymous auth, and Apple Game Center.
2. Enable the regions where you plan to use SMS.
3. Make sure your app verifies user emails; MFA requires it.

Then enable **SMS Multi-factor Authentication** under **Sign-in method > Advanced** and add your app's domain to **Authorized domains**.

In multi-tenant projects, also set the tenant ID on the Auth instance:

```javascript
import { getAuth } from "firebase/auth";

const auth = getAuth(app);
auth.tenantId = "myTenantId1";
```

### reCAPTCHA verifier

An invisible verifier, attached to the element that starts enrollment (the visible widget works as in [phone sign-in](./web-phone-auth.md)):

```javascript
import { RecaptchaVerifier, getAuth } from "firebase/auth";

const recaptchaVerifier = new RecaptchaVerifier(getAuth(), "sign-in-button", {
    "size": "invisible",
    "callback": function(response) {
        // reCAPTCHA solved, you can proceed with
        // phoneAuthProvider.verifyPhoneNumber(...).
        onSolvedRecaptcha();
    }
});
```

### Enroll a second factor

Re-authenticate the user, ask for the phone number, then send a code and enroll:

Adapted (not in the official docs): declare `auth`, which the official example passes to `PhoneAuthProvider` without declaring it.

```javascript
import {
    multiFactor, PhoneAuthProvider, PhoneMultiFactorGenerator,
    RecaptchaVerifier, getAuth
} from "firebase/auth";

const auth = getAuth();
const recaptchaVerifier = new RecaptchaVerifier(auth,
    'recaptcha-container-id', undefined);
multiFactor(user).getSession()
    .then(function (multiFactorSession) {
        // Specify the phone number and pass the MFA session.
        const phoneInfoOptions = {
            phoneNumber: phoneNumber,
            session: multiFactorSession
        };

        const phoneAuthProvider = new PhoneAuthProvider(auth);

        // Send SMS verification code.
        return phoneAuthProvider.verifyPhoneNumber(phoneInfoOptions, recaptchaVerifier);
    }).then(function (verificationId) {
        // Ask user for the verification code. Then:
        const cred = PhoneAuthProvider.credential(verificationId, verificationCode);
        const multiFactorAssertion = PhoneMultiFactorGenerator.assertion(cred);

        // Complete enrollment.
        return multiFactor(user).enroll(multiFactorAssertion, mfaDisplayName);
    });
```

If sending the SMS fails, clear the reCAPTCHA and let the user try again:

```javascript
recaptchaVerifier.clear();
```

### Sign in with the second factor

The first factor throws `auth/multi-factor-auth-required`; use the resolver to send a code to the enrolled phone and resolve the sign-in:

Adapted (not in the official docs): import `TotpMultiFactorGenerator`, which the official example uses without importing it.

```javascript
import {
    getAuth,
    getMultiFactorResolver,
    PhoneAuthProvider,
    PhoneMultiFactorGenerator,
    RecaptchaVerifier,
    signInWithEmailAndPassword,
    TotpMultiFactorGenerator
} from "firebase/auth";

const recaptchaVerifier = new RecaptchaVerifier(getAuth(),
    'recaptcha-container-id', undefined);

const auth = getAuth();
signInWithEmailAndPassword(auth, email, password)
    .then(function (userCredential) {
        // User is not enrolled with a second factor and is successfully
        // signed in.
        // ...
    })
    .catch(function (error) {
        if (error.code == 'auth/multi-factor-auth-required') {
            const resolver = getMultiFactorResolver(auth, error);
            // Ask user which second factor to use.
            if (resolver.hints[selectedIndex].factorId ===
                PhoneMultiFactorGenerator.FACTOR_ID) {
                const phoneInfoOptions = {
                    multiFactorHint: resolver.hints[selectedIndex],
                    session: resolver.session
                };
                const phoneAuthProvider = new PhoneAuthProvider(auth);
                // Send SMS verification code
                return phoneAuthProvider.verifyPhoneNumber(phoneInfoOptions, recaptchaVerifier)
                    .then(function (verificationId) {
                        // Ask user for the SMS verification code. Then:
                        const cred = PhoneAuthProvider.credential(
                            verificationId, verificationCode);
                        const multiFactorAssertion =
                            PhoneMultiFactorGenerator.assertion(cred);
                        // Complete sign-in.
                        return resolver.resolveSignIn(multiFactorAssertion)
                    })
                    .then(function (userCredential) {
                        // User successfully signed in with the second factor phone number.
                    });
            } else if (resolver.hints[selectedIndex].factorId ===
                       TotpMultiFactorGenerator.FACTOR_ID) {
                // Handle TOTP MFA.
                // ...
            } else {
                // Unsupported second factor.
            }
        } else if (error.code == 'auth/wrong-password') {
            // Handle other errors such as wrong password.
        }
    });
```

## Options / Props

| Name | Description |
| --- | --- |
| `multiFactor(user).getSession()` | Session needed to enroll a factor |
| `verifyPhoneNumber(phoneInfoOptions, verifier)` | Sends the SMS and resolves with a `verificationId`. Enrollment passes `phoneNumber` and `session`; sign-in passes `multiFactorHint` and `session` |
| `multiFactor(user).enroll(assertion, displayName)` | Enroll; updates tokens and triggers the ID token listener. A display name helps because phone numbers are masked (`+1******1234`) |
| `getMultiFactorResolver(auth, error)` | Resolver with `hints` (masked `phoneNumber`, `displayName`, `factorId`) and `session` |
| `resolver.resolveSignIn(assertion)` | Complete the sign-in |

## Notes

- Source: https://firebase.google.com/docs/auth/web/multi-factor (retrieved 2026-12-23)
- Enrollment patterns: at registration (required or skippable), from the account or profile page, or only when the user reaches features that need more security.
- Encourage users to register more than one second factor. A user who loses their only factor is locked out.
- Get appropriate consent before sending phone numbers, which Google stores and uses to improve spam and abuse prevention. Tell users they will receive an SMS and that standard rates apply.
- `verifyPhoneNumber()` resets the reCAPTCHA automatically when it throws, because reCAPTCHA tokens are single use.
- Registering test phone numbers is strongly recommended to avoid throttling during development.
- With a federated first factor, catch the error after `signInWithPopup()` or `signInWithRedirect()`.
- The examples branch on `auth/wrong-password`. With [email enumeration protection](./web-password-auth.md) enabled, error reporting changes, so don't depend on that specific code.
- `phoneNumber`, `verificationCode`, `selectedIndex`, and `mfaDisplayName` are placeholders from your UI.
- Adapted: the official enrollment example never declares `auth`, and the official sign-in example omits the `TotpMultiFactorGenerator` import; both would throw a `ReferenceError`.

## Related

- [TOTP multi-factor authentication](./web-totp-mfa.md)
- [Manage MFA users (Admin SDK)](./admin-manage-mfa-users.md)
- [Phone sign-in](./web-phone-auth.md)

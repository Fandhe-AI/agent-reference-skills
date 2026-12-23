---
source: https://firebase.google.com/docs/auth/web/totp-mfa
---

# TOTP Multi-Factor Authentication (Web)

Add a time-based one-time password (TOTP) second factor. Requires upgrading to [Firebase Authentication with Identity Platform](https://firebase.google.com/docs/auth#identity-platform).

## Signature / Usage

Prerequisites: enable a provider that supports MFA (all except phone, anonymous, custom token, and Apple Game Center), verify user email addresses, and use the modular Web SDK v9.19.1 or later.

### Enable TOTP on the project

With the Admin Node.js SDK (11.6.0 or later):

Adapted (not in the official docs): added `multiFactorConfig.state`.

```javascript
import { getAuth } from 'firebase-admin/auth';

getAuth().projectConfigManager().updateProjectConfig(
{
      multiFactorConfig: {
          state: "ENABLED",
          providerConfigs: [{
              state: "ENABLED",
              totpProviderConfig: {
                  adjacentIntervals: NUM_ADJ_INTERVALS
              }
          }]
      }
})
```

Or with the REST API:

```bash
curl -X PATCH "https://identitytoolkit.googleapis.com/admin/v2/projects/PROJECT_ID/config?updateMask=mfa" \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json" \
    -H "X-Goog-User-Project: PROJECT_ID" \
    -d \
    '{
        "mfa": {
          "providerConfigs": [{
            "state": "ENABLED",
            "totpProviderConfig": {
              "adjacentIntervals": NUM_ADJ_INTERVALS
            }
          }]
       }
    }'
```

### Enroll a user

```javascript
import {
  multiFactor,
  TotpMultiFactorGenerator,
  TotpSecret,
  getAuth,
} from "firebase/auth";
```

Re-authenticate the user, then generate the secret.

```javascript
// Generate a TOTP secret.
const multiFactorSession = await multiFactor(currentUser).getSession();
const totpSecret = await TotpMultiFactorGenerator.generateSecret(
  multiFactorSession
);
```

Show a QR code (and always show the secret key too).

```javascript
const totpUri = totpSecret.generateQrCodeUrl(
    currentUser.email,
    "Your App's Name"
);
await QRExampleLib.toCanvas(totpUri, qrElement);
```

```javascript
// Also display this key:
const secret = totpSecret.secretKey;
```

Finalize with a code from the authenticator app.

```javascript
// Ask the user for a verification code from the authenticator app.
const verificationCode = // Code from user input.

// Finalize the enrollment.
const multiFactorAssertion = TotpMultiFactorGenerator.assertionForEnrollment(
  totpSecret,
  verificationCode
);
await multiFactor(currentUser).enroll(multiFactorAssertion, mfaDisplayName);
```

### Sign in with the second factor

```javascript
import {
    getAuth,
    getMultiFactorResolver,
    TotpMultiFactorGenerator,
} from "firebase/auth";
```

```javascript
try {
    const userCredential = await signInWithEmailAndPassword(
        getAuth(),
        email,
        password
    );
    // If the user is not enrolled with a second factor and provided valid
    // credentials, sign-in succeeds.

    // (If your app requires MFA, this could be considered an error
    // condition, which you would resolve by forcing the user to enroll a
    // second factor.)

    // ...
} catch (error) {
    switch (error.code) {
        case "auth/multi-factor-auth-required":
            // Initiate your second factor sign-in flow. (See next step.)
            // ...
            break;
        case ...:  // Handle other errors, such as wrong passwords.
            break;
    }
}
```

```javascript
const mfaResolver = getMultiFactorResolver(getAuth(), error);
const enrolledFactors = mfaResolver.hints.map(info => info.displayName);
```

```javascript
switch (mfaResolver.hints[selectedIndex].factorId) {
    case TotpMultiFactorGenerator.FACTOR_ID:
        const otpFromAuthenticator = // OTP typed by the user.
        const multiFactorAssertion =
            TotpMultiFactorGenerator.assertionForSignIn(
                mfaResolver.hints[selectedIndex].uid,
                otpFromAuthenticator
            );
        try {
            const userCredential = await mfaResolver.resolveSignIn(
                multiFactorAssertion
            );
            // Successfully signed in!
        } catch (error) {
            // Invalid or expired OTP.
        }
        break;
    case PhoneMultiFactorGenerator.FACTOR_ID:
        // Handle SMS second factor.
        break;
    default:
        // Unsupported second factor?
        break;
}
```

### Unenroll

Unenrolling the most recently enabled factor signs the user out with `auth/user-token-expired`; re-authenticate them.

```javascript
import {
    EmailAuthProvider,
    TotpMultiFactorGenerator,
    getAuth,
    multiFactor,
    reauthenticateWithCredential,
} from "firebase/auth";

try {
    // Unenroll from TOTP MFA.
    await multiFactor(currentUser).unenroll(mfaEnrollmentId);
} catch  (error) {
    if (error.code === 'auth/user-token-expired') {
        // If the user was signed out, re-authenticate them.

        // For example, if they signed in with a password, prompt them to
        // provide it again, then call `reauthenticateWithCredential()` as shown
        // below.

        const credential = EmailAuthProvider.credential(email, password);
        await reauthenticateWithCredential(
            currentUser,
            credential
        );
    }
}
```

## Options / Props

| Name | Description |
| --- | --- |
| `adjacentIntervals` | Number of adjacent time windows (typically 30 s each) from which TOTPs are accepted, to absorb clock drift. 0 to 10, default 5. Replace `NUM_ADJ_INTERVALS` with it |
| `totpSecret.secretKey` | Secret to type into apps that cannot scan QR codes |
| `totpSecret.generateQrCodeUrl(email, appName)` | Google Authenticator-compatible key URI |

## Notes

- Source: https://firebase.google.com/docs/auth/web/totp-mfa (retrieved 2026-12-23)
- `case ...:`, `= // Code from user input.`, and `= // OTP typed by the user.` are placeholders in the official code; replace them before running.
- Enrollment patterns: at registration (required or skippable), from the account page, or only when the user needs more secure features.
- Corrected from the official docs: `MultiFactorConfig` of `firebase-admin` 14.7.0 declares `state` as required (`lib/auth/auth-config.d.ts`), so the official example, which omits it, does not type-check in TypeScript. The added line also writes the project-level MFA state: `ENABLED` means multi-factor authentication can be used for the project (`MultiFactorAuthConfig.state` in the [Identity Toolkit discovery document](https://identitytoolkit.googleapis.com/$discovery/rest?version=v2)), and it replaces the current value, including `MANDATORY`. The official REST example does not send `state`.

## Related

- [Manage MFA users (Admin SDK)](./admin-manage-mfa-users.md)

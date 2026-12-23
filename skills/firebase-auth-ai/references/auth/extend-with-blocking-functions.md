---
source: https://firebase.google.com/docs/auth/extend-with-blocking-functions
---

# Blocking Functions

Run Cloud Functions that allow, block, or modify user registration and sign-in. Requires upgrading to [Firebase Authentication with Identity Platform](https://firebase.google.com/docs/auth#identity-platform).

## Signature / Usage

Events: before user created (`beforeUserCreated`), before sign-in (`beforeUserSignedIn`, after the second factor with MFA), before email sent, and before SMS sent (the last two Node.js only). Creating a user triggers both of the first two.

```javascript
import {
  beforeUserCreated,
} from "firebase-functions/v2/identity";

export const beforecreated = beforeUserCreated((event) => {
  // TODO
  return;
});
```

```bash
firebase deploy --only functions
```

### Block

Throw an `HttpsError`:

```javascript
import { HttpsError } from "firebase-functions/v2/identity";

throw new HttpsError('invalid-argument');
```

The examples below that throw `HttpsError` need this import.

Adapted (not in the official docs): check the email domain with `endsWith` instead of `includes`, which also accepts `@acme.com.example.net`.

```javascript
export const beforecreated = beforeUserCreated((event) => {
  const user = event.data;
  // (If the user is authenticating within a tenant context, the tenant ID can be determined from
  // user.tenantId or from event.resource, e.g. 'projects/project-id/tenant/tenant-id-1')

  // Only users of a specific domain can sign up.
  if (!user?.email?.endsWith('@acme.com')) {
    throw new HttpsError('invalid-argument', "Unauthorized email");
  }
});
```

The client receives the error wrapped as an internal error.

Adapted (not in the official docs): passed email and password, read `claims` (not `claim`), and compared `error.code` with `===` so that the blocking error is the one displayed.

```javascript
import { getAuth, createUserWithEmailAndPassword } from 'firebase/auth';

// Blocking functions can also be triggered in a multi-tenant context before user creation.
// auth.tenantId = 'tenant-id-1';
const auth = getAuth();
try {
  const result = await createUserWithEmailAndPassword(auth, email, password);
  const idTokenResult = await result.user.getIdTokenResult();
  console.log(idTokenResult.claims.admin);
} catch(error) {
  if (error.code === 'auth/internal-error' && error.message.indexOf('Cloud Function') !== -1) {
      // Display error.
    } else {
      // Registration succeeds.
    }
}
```

### Modify the user

```javascript
export const beforecreated = beforeUserCreated((event) => {
  return {
    // If no display name is provided, set it to "Guest".
    displayName: event.data.displayName || 'Guest'
  };
});
```

```javascript
export const beforecreated = beforeUserCreated((event) => {
  const user = event.data;
  if (user.email && !user.emailVerified && event.eventType.includes(':facebook.com')) {
    return {
      emailVerified: true,
    };
  }
});
```

### Block by IP address

Adapted (not in the official docs): added the `beforeUserSignedIn` import, which the `beforeUserSignedIn` examples on this page need.

```javascript
import { beforeUserSignedIn } from "firebase-functions/v2/identity";

export const beforesignedin = beforeUserSignedIn((event) => {
  if (isSuspiciousIpAddress(event.ipAddress)) {
    throw new HttpsError(
      'permission-denied', 'Unauthorized access!');
  }
});
```

### Custom and session claims

```javascript
export const beforecreated = beforeUserCreated((event) => {
    if (event.credential &&
        event.credential.claims &&
        event.credential.providerId === "saml.my-provider-id") {
        return {
            // Employee ID does not change so save in persistent claims (stored in
            // Auth DB).
            customClaims: {
                eid: event.credential.claims.employeeid,
            },
        };
    }
});

export const beforesignin = beforeUserSignedIn((event) => {
    if (event.credential &&
        event.credential.claims &&
        event.credential.providerId === "saml.my-provider-id") {
        return {
            // Copy role and groups to token claims. These will not be persisted.
            sessionClaims: {
                role: event.credential.claims.role,
                groups: event.credential.claims.groups,
            },
        };
    }
});
```

### Detect IP address changes

Record the sign-in IP as a session claim:

```javascript
export const beforesignedin = beforeUserSignedIn((event) => {
  return {
    sessionClaims: {
      signInIpAddress: event.ipAddress,
    },
  };
});
```

Compare it on later requests:

Adapted (not in the official docs): removed the `!` that rejected non-suspicious requests, replaced the removed `admin.auth()` with `getAuth()`, and added the missing `)`.

```javascript
app.post('/getRestrictedData', (req, res) => {
  // Get the ID token passed.
  const idToken = req.body.idToken;
  // Verify the ID token, check if revoked and decode its payload.
  getAuth().verifyIdToken(idToken, true).then((claims) => {
    // Get request IP address
    const requestIpAddress = req.connection.remoteAddress;
    // Get sign-in IP address.
    const signInIpAddress = claims.signInIpAddress;
    // Check if the request IP address origin is suspicious relative to
    // the session IP addresses. The current request timestamp and the
    // auth_time of the ID token can provide additional signals of abuse,
    // especially if the IP address suddenly changed. If there was a sudden
    // geographical change in a short period of time, then it will give
    // stronger signals of possible abuse.
    if (isSuspiciousIpAddressChange(signInIpAddress, requestIpAddress)) {
      // Suspicious IP address change. Require re-authentication.
      // You can also revoke all user sessions by calling:
      // getAuth().revokeRefreshTokens(claims.sub).
      res.status(401).send({error: 'Unauthorized access. Please login again!'});
    } else {
      // Access is valid. Try to return data.
      getData(claims).then(data => {
        res.end(JSON.stringify(data));
      }, error => {
        res.status(500).send({ error: 'Server error!' })
      });
    }
  });
});
```

### Screen profile photos

Adapted (not in the official docs): added the missing closing brace of `if (user.photoURL)`.

```javascript
export const beforecreated = beforeUserCreated((event) => {
  const user = event.data;
  if (user.photoURL) {
    return isPhotoAppropriate(user.photoURL)
      .then((status) => {
        if (!status) {
          // Sanitize inappropriate photos by replacing them with guest photos.
          // Users could also be blocked from sign-up, disabled, etc.
          return {
            photoURL: PLACEHOLDER_GUEST_PHOTO_URL,
          };
        }
      });
  }
});
```

### OAuth credentials

Providers can pass tokens to the function after you enable them under **Security > Authentication > Settings** (Blocking functions). For example, request a Google refresh token on the client:

```javascript
import { getAuth, signInWithPopup, GoogleAuthProvider } from 'firebase/auth';

const auth = getAuth();
const provider = new GoogleAuthProvider();
provider.setCustomParameters({
  'access_type': 'offline',
  'prompt': 'consent'
});
signInWithPopup(auth, provider);
```

### Override the reCAPTCHA Enterprise verdict

```javascript
const { beforeSmsSent } = require("firebase-functions/v2/identity");
exports.beforesmssentv2 = beforeSmsSent((event) => {
 if (
   event.smsType === "SIGN_IN_OR_SIGN_UP" &&
   event.additionalUserInfo.phoneNumber.includes('+91')
 ) {
   return {
     recaptchaActionOverride: "ALLOW",
   };
 }

 // Allow users to sign in with recaptcha score greater than 0.5
 if (event.additionalUserInfo.recaptchaScore > 0.5) {
   return {
     recaptchaActionOverride: 'ALLOW',
   };
 }

 // Block all others.
 return  {
   recaptchaActionOverride: 'BLOCK',
 }
});
```

## Options / Props

| `AuthBlockingEvent` field | Description |
| --- | --- |
| `data` | The user |
| `locale`, `ipAddress`, `userAgent` | Locale, client IP address, user agent |
| `eventId`, `eventType`, `authType` | Event ID; type such as `providers/cloud.auth/eventTypes/user.beforeSignIn:password`; always `USER` |
| `resource`, `timestamp` | Project or tenant; RFC 3339 time |
| `additionalUserInfo`, `credential` | User and credential information |

| Returned field | Effect |
| --- | --- |
| `displayName`, `disabled`, `emailVerified`, `photoURL`, `customClaims` | Saved to the user database |
| `sessionClaims` (`beforeUserSignedIn` only) | Added to the session's token, not persisted; overrides `customClaims` keys in the token |

| Provider | ID token | Access token | Expiry | Token secret | Refresh token | Sign-in claims |
| --- | --- | --- | --- | --- | --- | --- |
| Google, Microsoft, Yahoo, Apple | Yes | Yes | Yes | No | Yes | No |
| Facebook, LinkedIn | No | Yes | Yes | No | No | No |
| Twitter | No | Yes | No | Yes | No | No |
| GitHub | No | Yes | No | No | No | No |
| SAML | No | No | No | No | No | Yes |
| OIDC | Yes | Yes | Yes | No | Yes | Yes |

## Notes

- Source: https://firebase.google.com/docs/auth/extend-with-blocking-functions (retrieved 2026-12-23)
- A function must respond within **7 seconds**, otherwise the client operation fails. Non-`200` HTTP responses are passed to client apps.
- Triggers apply to all users, including tenants. Linking another provider re-triggers `beforeUserSignedIn`. Anonymous and custom authentication do not trigger them.
- **If you delete a function, also unregister its trigger**, or all users are blocked from authenticating.
- Redeploy after each change. A later handler (`beforeUserSignedIn`) overwrites fields set by `beforeUserCreated`.
- Refresh tokens are not returned when signing in directly with an OAuth credential. Google needs `access_type=offline` (and `prompt=consent` after earlier consent); Microsoft and OIDC need the `offline_access` scope.
- The reCAPTCHA example allows every `+91` number regardless of score; restrict such rules to limit SMS abuse.
- In the client example, the `else` branch is still inside `catch`: any other error reaches it, so do not treat it as success.
- Omitted: the official example that calls the Google Calendar API with the user's refresh token, because it does not run as written (mismatched `oauth2client` / `oAuth2Client`, unbalanced braces, redeclared `event`). The flow is: save `event.credential.refreshToken`, set it on an OAuth2 client, and call the API as best effort.
- Related product view: the `gcp-security` skill (`identity-platform`) covers Identity Platform itself; this page covers the Firebase Functions SDK.
- Adapted: the official page shows no import for `beforeUserSignedIn`; `firebase-functions` 7.4.1 exports it from `firebase-functions/v2/identity`.
- Adapted: `includes` matches the domain anywhere in the address, so look-alike domains pass.
- Adapted: `createUserWithEmailAndPassword` takes `(auth, email, password)` and `IdTokenResult` has `claims` (`firebase` 13.5.1 types). The page states that blocking errors reach the client as internal errors, so the official `!==` check hid them.
- Adapted: the official IP example rejected requests when the change was not suspicious (the sibling comment and the Python version reject suspicious changes), used the removed `admin.auth()`, and lacked a `)`.
- Adapted: the official photo example does not close `if (user.photoURL)`.

## Related

- [Custom claims](./admin-custom-claims.md)
- [Manage sessions](./admin-manage-sessions.md)

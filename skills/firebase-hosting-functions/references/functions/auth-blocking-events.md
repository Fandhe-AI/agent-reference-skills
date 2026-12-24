---
source: https://firebase.google.com/docs/functions/auth-blocking-events
---

# Auth blocking triggers

Run custom code during sign-up, sign-in, email, or SMS flows, and allow, block, or modify the operation (`beforeUserCreated`, `beforeUserSignedIn`).

## Signature / Usage
To use blocking functions you must upgrade your Firebase project to [Firebase Authentication with Identity Platform](https://firebase.google.com/docs/auth#identity-platform). If you haven't already upgraded, do so first.
### Add a blocking function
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
### Block registration or sign-in
To block a registration or sign-in attempt, throw an `HttpsError` in your function. For example:
```javascript
import { HttpsError } from "firebase-functions/v2/identity";

throw new HttpsError('invalid-argument');
```
You can also specify a custom error message:
```javascript
throw new HttpsError('permission-denied', 'Unauthorized request origin!');
```
The following example shows how to block users who are not within a specific domain from registering for your app:

Adapted (not in the official docs): the domain check uses `endsWith`; `includes` also accepts addresses such as `user@acme.com.attacker.test`.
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
### Modify a user
To modify a user, return an object from your event handler containing the fields to modify. You can modify the following fields:

- `displayName`
- `disabled`
- `emailVerified`
- `photoURL`
- `customClaims`
- `sessionClaims` (`beforeUserSignedIn` only)

With the exception of `sessionClaims`, all modified fields are saved to Firebase Authentication's database, which means they are included on the response token and persist between user sessions.

The following example shows how to set a default display name:
```javascript
export const beforecreated = beforeUserCreated((event) => {
  return {
    // If no display name is provided, set it to "Guest".
    displayName: event.data.displayName || 'Guest'
  };
});
```
### Restrict registration to a domain
Adapted (not in the official docs): the domain check uses `endsWith`; `includes` also accepts addresses such as `user@example.com.attacker.test`.
```javascript
export const beforecreated = beforeUserCreated((event) => {
  const user = event.data;
  if (!user?.email?.endsWith('@example.com')) {
    throw new HttpsError(
      'invalid-argument', 'Unauthorized email');
  }
});
```
### Block unverified emails
```javascript
export const beforecreated = beforeUserCreated((event) => {
  const user = event.data;
  if (user.email && !user.emailVerified) {
    throw new HttpsError(
      'invalid-argument', 'Unverified email');
  }
});
```
### Block IP ranges
```javascript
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
### Track IP address changes
You can prevent token theft by tracking the IP address a user signs in from, and comparing it to the IP address on subsequent requests. If the request appears suspicious --- for example, the IPs are from from different geographical regions --- you can ask the user to sign in again.

1. Use session claims to track the IP address the user signs in with:

   ```javascript
   export const beforesignedin = beforeUserSignedIn((event) => {
     return {
       sessionClaims: {
         signInIpAddress: event.ipAddress,
       },
     };
   });
   ```
### Override a reCAPTCHA Enterprise verdict
Blocking functions can be used to allow or block flows based on custom factors, thereby overriding the result provided by reCAPTCHA Enterprise.

Return `recaptchaActionOverride: "ALLOW"` or `"BLOCK"` from a blocking function such as `beforeSmsSent`.
### Request refresh tokens from providers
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
### Constraints
- Your function must respond within 7 seconds. After 7 seconds, Firebase Authentication returns an error, and the client operation fails.

- HTTP response codes other than `200` are passed to your client apps. Ensure your client code handles any errors your function can return.

- Functions apply to all users in your project, including any contained in a [tenant](https://cloud.google.com/identity-platform/docs/multi-tenancy). Firebase Authentication provides information about users to your function, including any tenants they belong to, so you can respond accordingly.

- Linking another identity provider to an account re-triggers any registered `beforeUserSignedIn` functions.

- Anonymous and custom authentication do not trigger blocking functions.

> [!WARNING]
> **Warning:** If you delete a function, you must also unregister the triggers with Firebase Authentication. Failure to do so will prevent all users from authenticating with your app.
### Modifiable fields
If you register an event handler for both `beforeUserCreated` and `beforeUserSignedIn`, note that `beforeUserSignedIn` executes after `beforeUserCreated`. User fields updated in `beforeUserCreated` are visible in `beforeUserSignedIn`. If you set a field other than `sessionClaims` in both event handlers, the value set in `beforeUserSignedIn` overwrites the value set in `beforeUserCreated`. For `sessionClaims` only, they are propagated to the current session's token claims, but are not persisted or stored in the database.

For example, if any `sessionClaims` are set, `beforeUserSignedIn` will return them with any `beforeUserCreated` claims, and they will be merged. When they're merged, if a `sessionClaims` key matches a key in `customClaims`, the matching `customClaims` will be overwritten in the token claims by the `sessionClaims` key. However, the overwitten `customClaims` key will still be persisted in the database for future requests.
### Credentials by identity provider
You can pass OAuth credentials and data to blocking functions from various identity providers. The following table shows what credentials and data are supported for each identity provider:

| Identity Provider | ID Token | Access Token | Expiration Time | Token Secret | Refresh Token | Sign-in Claims |
|---|---|---|---|---|---|---|
| Google | Yes | Yes | Yes | No | Yes | No |
| Facebook | No | Yes | Yes | No | No | No |
| Twitter | No | Yes | No | Yes | No | No |
| GitHub | No | Yes | No | No | No | No |
| Microsoft | Yes | Yes | Yes | No | Yes | No |
| LinkedIn | No | Yes | Yes | No | No | No |
| Yahoo | Yes | Yes | Yes | No | Yes | No |
| Apple | Yes | Yes | Yes | No | Yes | No |
| SAML | No | No | No | No | No | Yes |
| OIDC | Yes | Yes | Yes | No | Yes | Yes |

To use an ID token, access token, or refresh token in a blocking function, you must first select the checkbox on the **Blocking functions** page of the Firebase console (go to the **Security** \> **Authentication** \> [**Settings** tab](https://console.firebase.google.com/project/_/authentication/settings)).

Refresh tokens will not be returned by any identity providers when signing in directly with an OAuth credential, such as an ID token or access token. In this situation, the same client-side OAuth credential will be passed to the blocking function.
#### Google
When a user signs in with Google, the following credentials will be passed:

- **ID token**
- **Access token**
- **Refresh token** : Only provided if the following custom parameters are requested:
  - `access_type=offline`
  - `prompt=consent`, if the user previously consented and no new scope was requested

## Options / Props
### Events
| Event | Description |
|---|---|
| Before the user is created | Triggers before a new user is saved to the Firebase Authentication database, and before a token is returned to your client app. |
| Before the user is signed in | Triggers after a user's credentials are verified, but before Firebase Authentication returns an ID token to your client app. If your app uses multi-factor authentication, the function triggers after the user verifies their second factor. Note that creating a new user also triggers both these events. |
| Before sending an email (Node.js only) | Triggers before an email (for example, a sign-in or password reset email) is sent to a user. |
| Before sending an SMS message (Node.js only) | Triggers before an SMS Message is sent to a user, for cases such as multifactor authentication. |
### `AuthBlockingEvent` properties
| Name | Description | Example |
|---|---|---|
| `locale` | The application locale. You can set the locale using the client SDK, or by passing the locale header in the REST API. | `fr` or `sv-SE` |
| `ipAddress` / `ip_address` | The IP address of the device the end user is registering or signing in from. | `114.14.200.1` |
| `userAgent` / `user_agent` | The user agent triggering the blocking function. | `Mozilla/5.0 (X11; Linux x86_64)` |
| `eventId` / `event_id` | The event's unique identifier. | `rWsyPtolplG2TBFoOkkgyg` |
| `eventType` / `event_type` | The event type. This provides information on the event name, such as `beforeSignIn` or `beforeCreate`, and the associated sign-in method used, like Google or email/password. | `providers/cloud.auth/eventTypes/user.beforeSignIn:password` |
| `authType` / `auth_type` | Always `USER`. | `USER` |
| `resource` | The Firebase Authentication project or tenant. In Python, this is an `AuthBlockingResource` object with `service` and `name` (`name` is the `projects/.../tenants/...` value in the example column). | `projects/project-id/tenants/tenant-id` |
| `timestamp` | The time the event was triggered, formatted as an [RFC 3339](https://www.ietf.org/rfc/rfc3339.txt) string in Node.js, or a timezone-aware UTC `datetime` in Python. | `Tue, 23 Jul 2019 21:10:57 GMT` |
| `additionalUserInfo` / `additional_user_info` | An object containing information about the user. | [`AdditionalUserInfo`](https://cloud.google.com/identity-platform/docs/reference/gcip-cloud-functions#additional-user-info) |
| `credential` | An object containing information about the user's credential. | [`AuthCredential`](https://cloud.google.com/identity-platform/docs/reference/gcip-cloud-functions#auth-credential) |

## Notes
- Blocking functions require Firebase Authentication with Identity Platform (see also the `gcp-security` skill).
- Delete the trigger registration in Firebase Authentication when you delete a blocking function; otherwise all users are blocked from authenticating.
- The official samples use `includes`-based domain checks, which are bypassable; the samples here use `endsWith`.
- `isSuspiciousIpAddress` is a placeholder that you implement.
- To act on an IP change, compare the `signInIpAddress` claim with the request IP after verifying the ID token on your server.
- Omitted: the client-side error handling sample (missing arguments and an inverted condition), the Google Calendar sample (a local `event` is read before its declaration, and `oauth2client` is undefined), the server-side IP check and photo screening samples (broken in the source), the Microsoft client sample, the reCAPTCHA override sample, and the namespaced-API OIDC sample.
- Source: https://firebase.google.com/docs/functions/auth-blocking-events (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Call functions from your app](./callable.md)
- [Cloud Firestore triggers](./firestore-events.md)
- [Firebase Alerts triggers](./alert-events.md)

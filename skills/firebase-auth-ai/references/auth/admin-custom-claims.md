---
source: https://firebase.google.com/docs/auth/admin/custom-claims
---

# Custom Claims (Admin SDK)

Attach custom attributes to user accounts for role-based access control. Claims travel in the ID token and are enforced by Security Rules or your server.

## Signature / Usage

Set claims only from a privileged server environment.

```javascript
// Set admin privilege on the user corresponding to uid.

getAuth()
  .setCustomUserClaims(uid, { admin: true })
  .then(() => {
    // The new custom claims will propagate to the user's ID token the
    // next time a new one is issued.
  });
```

Verify the ID token on the server before trusting claims:

```javascript
// Verify the ID token first.
getAuth()
  .verifyIdToken(idToken)
  .then((claims) => {
    if (claims.admin === true) {
      // Allow access to requested admin resource.
    }
  });
```

Read a user's existing claims:

```javascript
// Lookup the user associated with the specified uid.
getAuth()
  .getUser(uid)
  .then((userRecord) => {
    // The claims can be accessed on the user record.
    console.log(userRecord.customClaims['admin']);
  });
```

Realtime Database rule using a claim:

```json
{
  "rules": {
    "adminContent": {
      ".read": "auth.token.admin === true",
      ".write": "auth.token.admin === true",
    }
  }
}
```

### Read claims on the client

Claims are only available through the ID token. Use them to adjust the UI; backend access must be enforced from the verified token.

```javascript
import { getAuth } from "firebase/auth";
getAuth().currentUser?.getIdTokenResult()
  .then((idTokenResult) => {
     // Confirm the user is an Admin.
     if (!!idTokenResult.claims.admin) {
       // Show admin UI.
       showAdminUI();
     } else {
       // Show regular user UI.
       showRegularUI();
     }
  })
  .catch((error) => {
    console.log(error);
  });
```

### Set claims on sign-up (Cloud Functions)

Set claims in an `onCreate` trigger, then write a timestamp to the database so the client force-refreshes its token.

Adapted (not in the official docs): imported the 1st-gen API from `firebase-functions/v1`, because `auth.user().onCreate` is not on the root export of `firebase-functions` 7.x.

```javascript
const functions = require('firebase-functions/v1');
const { initializeApp } = require('firebase-admin/app');
const { getAuth } = require('firebase-admin/auth');
const { getDatabase } = require('firebase-admin/database');

initializeApp();

// On sign up.
exports.processSignUp = functions.auth.user().onCreate(async (user) => {
  // Check if user meets role criteria.
  if (
    user.email &&
    user.email.endsWith('@admin.example.com') &&
    user.emailVerified
  ) {
    const customClaims = {
      admin: true,
      accessLevel: 9
    };

    try {
      // Set custom user claims on this newly created user.
      await getAuth().setCustomUserClaims(user.uid, customClaims);

      // Update real-time database to notify client to force refresh.
      const metadataRef = getDatabase().ref('metadata/' + user.uid);

      // Set the refresh time to the current UTC timestamp.
      // This will be captured on the client to force a token refresh.
      await  metadataRef.set({refreshTime: new Date().getTime()});
    } catch (error) {
      console.log(error);
    }
  }
});
```

The client listens to `metadata/<uid>/refreshTime` with `onValue` and calls `user.getIdToken(true)` when it changes. Restrict that node with:

```json
{
  "rules": {
    "metadata": {
      "$user_id": {
        // Read access only granted to the authenticated user.
        ".read": "$user_id === auth.uid",
        // Write access only via Admin SDK.
        ".write": false
      }
    }
  }
}
```

### Set claims from an HTTP request

The client sends its ID token; the server verifies it and checks eligibility before granting claims, then the client refreshes the token.

```javascript
app.post('/setCustomClaims', async (req, res) => {
  // Get the ID token passed.
  const idToken = req.body.idToken;

  // Verify the ID token and decode its payload.
  const claims = await getAuth().verifyIdToken(idToken);

  // Verify user is eligible for additional privileges.
  if (
    typeof claims.email !== 'undefined' &&
    typeof claims.email_verified !== 'undefined' &&
    claims.email_verified &&
    claims.email.endsWith('@admin.example.com')
  ) {
    // Add custom claims for additional privileges.
    await getAuth().setCustomUserClaims(claims.sub, {
      admin: true
    });

    // Tell client to refresh token on user.
    res.end(JSON.stringify({
      status: 'success'
    }));
  } else {
    // Return nothing.
    res.end(JSON.stringify({ status: 'ineligible' }));
  }
});
```

The same flow upgrades a paid subscriber after payment succeeds.

### Change claims incrementally

`setCustomUserClaims` overwrites, so to add a claim read `userRecord.customClaims`, modify it, and set the whole object again.

## Options / Props

| Behavior | Detail |
| --- | --- |
| Size limit | Payload must not exceed 1000 bytes |
| Types | JSON-serializable: string, number, boolean, array, object, null. `Date`, `undefined`, functions cause errors |
| Reserved keys | No OIDC or [Firebase reserved names](./admin-create-custom-tokens.md) |
| Overwrite | `setCustomUserClaims` replaces all existing claims; `null` deletes them |
| Precedence | Claims in a custom token override the same keys set with this API |
| Propagation | Next sign-in or re-authentication, token refresh after expiry, or `getIdToken(true)` |

## Notes

- Source: https://firebase.google.com/docs/auth/admin/custom-claims (retrieved 2026-12-23)
- Use custom claims for access control only, not for profile data: they are in every authenticated request.
- Do not send claims to the backend separately from the token; they cannot be trusted outside it.
- `userRecord.customClaims` is optional. The official read and incremental examples index it directly and fail for a user without claims.
- Custom claims are not the same as custom authentication; they apply to users signed in with any supported provider.
- Adapted: in `firebase-functions` 7.4.1 the root export is the 2nd-gen API; the package exports the 1st-gen `auth` triggers at `firebase-functions/v1`.

## Related

- [Verify ID tokens](./admin-verify-id-tokens.md)
- [Manage users](./admin-manage-users.md)
- [Blocking functions](./extend-with-blocking-functions.md)

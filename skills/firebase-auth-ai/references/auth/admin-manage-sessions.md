---
source: https://firebase.google.com/docs/auth/admin/manage-sessions
---

# Manage User Sessions (Admin SDK)

Revoke refresh tokens and detect revoked ID tokens. ID tokens last an hour; refresh tokens expire only when the user is deleted or disabled, or on a major account change such as a password or email update.

## Signature / Usage

### Revoke refresh tokens

Use it for a lost or stolen device or a suspected leak (with `listUsers` for all users). Password resets revoke tokens automatically.

```javascript
// Revoke all refresh tokens for a specified user for whatever reason.
// Retrieve the timestamp of the revocation, in seconds since the epoch.
getAuth()
  .revokeRefreshTokens(uid)
  .then(() => {
    return getAuth().getUser(uid);
  })
  .then((userRecord) => {
    return new Date(userRecord.tokensValidAfterTime).getTime() / 1000;
  })
  .then((timestamp) => {
    console.log(`Tokens revoked at: ${timestamp}`);
  });
```

### Detect revocation in the SDK

Pass `checkRevoked` as `true` (an extra network round trip per verification). On `auth/id-token-revoked`, sign the user out or require reauthentication.

```javascript
// Verify the ID token while checking if the token is revoked by passing
// checkRevoked true.
let checkRevoked = true;
getAuth()
  .verifyIdToken(idToken, checkRevoked)
  .then((payload) => {
    // Token is valid.
  })
  .catch((error) => {
    if (error.code == 'auth/id-token-revoked') {
      // Token has been revoked. Inform the user to reauthenticate or signOut() the user.
    } else {
      // Token is invalid.
    }
  });
```

### Detect revocation in Security Rules

Store the revocation time per user with no client write access, then compare it with `auth_time`. This avoids the network round trip.

```javascript
const metadataRef = getDatabase().ref('metadata/' + uid);
metadataRef.set({ revokeTime: utcRevocationTimeSecs }).then(() => {
  console.log('Database updated successfully.');
});
```

```javascript
{
  "rules": {
    "metadata": {
      "$user_id": {
        // this could be false as it is only accessed from backend or rules.
        ".read": "$user_id === auth.uid",
        ".write": "false",
      }
    }
  }
}
```

```javascript
{
  "rules": {
    "users": {
      "$user_id": {
        ".read": "auth != null && $user_id === auth.uid && (
            !root.child('metadata').child(auth.uid).child('revokeTime').exists()
          || auth.token.auth_time > root.child('metadata').child(auth.uid).child('revokeTime').val()
        )",
        ".write": "auth != null && $user_id === auth.uid && (
            !root.child('metadata').child(auth.uid).child('revokeTime').exists()
          || auth.token.auth_time > root.child('metadata').child(auth.uid).child('revokeTime').val()
        )",
      }
    }
  }
}
```

### Reauthenticate on the client

Adapted (not in the official docs): converted the namespaced client calls to the modular API.

```javascript
import { getAuth, EmailAuthProvider, reauthenticateWithCredential } from "firebase/auth";

function onIdTokenRevocation() {
  // For an email/password user. Prompt the user for the password again.
  let password = prompt('Please provide your password for reauthentication');
  let credential = EmailAuthProvider.credential(
      getAuth().currentUser.email, password);
  reauthenticateWithCredential(getAuth().currentUser, credential)
    .then(result => {
      // User successfully reauthenticated. New ID tokens should be valid.
    })
    .catch(error => {
      // An error occurred.
    });
}
```

### Enforce IP address restrictions

Compare the request IP with previously trusted addresses, together with `auth_time`, and revoke tokens on a suspicious change.

Adapted (not in the official docs): replaced the removed `admin.auth()` with `getAuth()`, added the missing `)` after `JSON.stringify(data`, and kept the decoded claims in `decodedClaims` so that the second `then` can read them.

```javascript
app.post('/getRestrictedData', (req, res) => {
  // Get the ID token passed.
  const idToken = req.body.idToken;
  // Verify the ID token, check if revoked and decode its payload.
  let decodedClaims;
  getAuth().verifyIdToken(idToken, true).then((claims) => {
    decodedClaims = claims;
    // Get the user's previous IP addresses, previously saved.
    return getPreviousUserIpAddresses(claims.sub);
  }).then(previousIpAddresses => {
    // Get the request IP address.
    const requestIpAddress = req.connection.remoteAddress;
    // Check if the request IP address origin is suspicious relative to previous
    // IP addresses. The current request timestamp and the auth_time of the ID
    // token can provide additional signals of abuse especially if the IP address
    // suddenly changed. If there was a sudden location change in a
    // short period of time, then it will give stronger signals of possible abuse.
    if (!isValidIpAddress(previousIpAddresses, requestIpAddress)) {
      // Invalid IP address, take action quickly and revoke all user's refresh tokens.
      revokeUserTokens(decodedClaims.uid).then(() => {
        res.status(401).send({error: 'Unauthorized access. Please login again!'});
      }, error => {
        res.status(401).send({error: 'Unauthorized access. Please login again!'});
      });
    } else {
      // Access is valid. Try to return data.
      getData(decodedClaims).then(data => {
        res.end(JSON.stringify(data));
      }, error => {
        res.status(500).send({ error: 'Server error!' })
      });
    }
  });
});
```

## Options / Props

| API | Description |
| --- | --- |
| `revokeRefreshTokens(uid)` | Revoke all refresh tokens of a user |
| `userRecord.tokensValidAfterTime` | Time after which tokens are valid; convert to epoch seconds for comparison with `auth_time` |
| `verifyIdToken(idToken, checkRevoked)` | `checkRevoked: true` rejects revoked tokens |

## Notes

- Source: https://firebase.google.com/docs/auth/admin/manage-sessions (retrieved 2026-12-23)
- `firebase-admin` 14.0.0 removed the legacy `admin.*` namespace ([release notes](https://firebase.google.com/support/release-notes/admin/node)); use `getAuth()` from `firebase-admin/auth`.
- The official rules example writes `".write": "false"` as a string; `utcRevocationTimeSecs` is the timestamp from the revoke step.
- `getPreviousUserIpAddresses`, `isValidIpAddress`, `revokeUserTokens`, and `getData` are your own functions.
- Adapted: the official Web tab uses the namespaced `firebase.auth()` API; `firebase` 13.5.1 provides it only through the compat packages, so the modular function is used.
- Adapted: `res.end(JSON.stringify(data);` in the official IP example is a syntax error.
- Adapted: the official IP example reads `claims` in the second `then`, outside the callback that declares it, which throws a `ReferenceError`.

## Related

- [Verify ID tokens](./admin-verify-id-tokens.md)
- [Session cookies](./admin-manage-cookies.md)

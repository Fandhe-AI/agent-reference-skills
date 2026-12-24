---
source: https://firebase.google.com/docs/auth/admin/manage-cookies
---

# Session Cookies (Admin SDK)

Server-side session cookies for traditional websites: JWT based, with the same claims as the ID token, a custom lifetime of 5 minutes to 2 weeks, and revocable through refresh token revocation.

## Signature / Usage

### Sign in

On the login page, sign in with the client SDK while keeping auth state in memory only (`inMemoryPersistence`), get the ID token with `getIdToken()`, POST it with a CSRF token to a session login endpoint, then sign out on the client. The `httpOnly` cookie carries the session from then on. See [Auth state persistence](./web-auth-state-persistence.md).

### Create the session cookie

Adapted (not in the official docs): the check of the request body is added.

```javascript
const isNonEmptyString = (value) => typeof value === 'string' && value.length > 0;

app.post('/sessionLogin', (req, res) => {
  // Reject requests without the required fields.
  if (!isNonEmptyString(req.body?.idToken) || !isNonEmptyString(req.body?.csrfToken)) {
    res.status(400).send('BAD REQUEST');
    return;
  }
  // Get the ID token passed and the CSRF token.
  const idToken = req.body.idToken.toString();
  const csrfToken = req.body.csrfToken.toString();
  // Guard against CSRF attacks.
  if (csrfToken !== req.cookies.csrfToken) {
    res.status(401).send('UNAUTHORIZED REQUEST!');
    return;
  }
  // Set session expiration to 5 days.
  const expiresIn = 60 * 60 * 24 * 5 * 1000;
  // Create the session cookie. This will also verify the ID token in the process.
  // The session cookie will have the same claims as the ID token.
  // To only allow session cookie setting on recent sign-in, auth_time in ID token
  // can be checked to ensure user was recently signed in before creating a session cookie.
  getAuth()
    .createSessionCookie(idToken, { expiresIn })
    .then(
      (sessionCookie) => {
        // Set cookie policy for session cookie.
        const options = { maxAge: expiresIn, httpOnly: true, secure: true };
        res.cookie('session', sessionCookie, options);
        res.end(JSON.stringify({ status: 'success' }));
      },
      (error) => {
        res.status(401).send('UNAUTHORIZED REQUEST!');
      }
    );
});
```

For sensitive applications, require a recent sign-in:

Adapted (not in the official docs): setting the cookie, the success response, and the `catch` handler are added.

```javascript
getAuth()
  .verifyIdToken(idToken)
  .then((decodedIdToken) => {
    // Only process if the user just signed in in the last 5 minutes.
    if (new Date().getTime() / 1000 - decodedIdToken.auth_time < 5 * 60) {
      // Create session cookie and set it.
      return getAuth()
        .createSessionCookie(idToken, { expiresIn })
        .then((sessionCookie) => {
          const options = { maxAge: expiresIn, httpOnly: true, secure: true };
          res.cookie('session', sessionCookie, options);
          res.end(JSON.stringify({ status: 'success' }));
        });
    }
    // A user that was not recently signed in is trying to set a session cookie.
    // To guard against ID token theft, require re-authentication.
    res.status(401).send('Recent sign in required!');
  })
  .catch((error) => {
    // The ID token is invalid, or the session cookie could not be created.
    res.status(401).send('UNAUTHORIZED REQUEST!');
  });
```

### Verify on each request

Verification uses cached public certificates and needs no network request; `checkRevoked: true` adds one.

```javascript
// Whenever a user is accessing restricted content that requires authentication.
app.post('/profile', (req, res) => {
  const sessionCookie = req.cookies.session || '';
  // Verify the session cookie. In this case an additional check is added to detect
  // if the user's Firebase session was revoked, user deleted/disabled, etc.
  getAuth()
    .verifySessionCookie(sessionCookie, true /** checkRevoked */)
    .then((decodedClaims) => {
      serveContentForUser('/profile', req, res, decodedClaims);
    })
    .catch((error) => {
      // Session cookie is unavailable or invalid. Force user to login.
      res.redirect('/login');
    });
});
```

Check custom claims after verifying:

```javascript
getAuth()
  .verifySessionCookie(sessionCookie, true)
  .then((decodedClaims) => {
    // Check custom claims to confirm user is an admin.
    if (decodedClaims.admin === true) {
      return serveContentForAdmin('/admin', req, res, decodedClaims);
    }
    res.status(401).send('UNAUTHORIZED REQUEST!');
  })
  .catch((error) => {
    // Session cookie is unavailable or invalid. Force user to login.
    res.redirect('/login');
  });
```

### Sign out

Clearing the cookie does not invalidate it; it stays valid until it expires.

```javascript
app.post('/sessionLogout', (req, res) => {
  res.clearCookie('session');
  res.redirect('/login');
});
```

To revoke the session and all the user's other sessions:

```javascript
app.post('/sessionLogout', (req, res) => {
  const sessionCookie = req.cookies.session || '';
  res.clearCookie('session');
  getAuth()
    .verifySessionCookie(sessionCookie)
    .then((decodedClaims) => {
      return getAuth().revokeRefreshTokens(decodedClaims.sub);
    })
    .then(() => {
      res.redirect('/login');
    })
    .catch((error) => {
      res.redirect('/login');
    });
});
```

## Options / Props

| API | Description |
| --- | --- |
| `createSessionCookie(idToken, { expiresIn })` | Verifies the ID token and creates the cookie. `expiresIn` in milliseconds, 5 minutes to 2 weeks |
| `verifySessionCookie(cookie, checkRevoked?)` | Verifies the cookie |

To verify with a third-party JWT library:

| Claim | Constraint |
| --- | --- |
| `alg`, `kid` (header) | `RS256`; `kid` is one of the keys at `https://www.googleapis.com/identitytoolkit/v3/relyingparty/publicKeys` (refresh per `Cache-Control` `max-age`) |
| `exp`, `iat`, `auth_time` | `exp` in the future; `iat` and `auth_time` in the past |
| `aud` | Firebase project ID |
| `iss` | `https://session.firebase.google.com/<projectId>` |
| `sub` | Non-empty; the user's `uid` |

## Notes

- Source: https://firebase.google.com/docs/auth/admin/manage-cookies (retrieved 2026-12-23)
- Adapted: the official login example does not check the request body, so a missing `idToken` or `csrfToken` makes `toString()` throw and the server returns a 500 error; the check here returns 400. The official recent sign-in example neither sets the cookie nor responds on success, and has no `catch`, so a rejected token also leaves the request without a response. For the app setup and parsers, see the [session cookie sample](../../samples/session-cookie-login.md).
- Protect the login endpoint against CSRF and keep the cookie `httpOnly` and `secure`.
- Session cookies cannot be used with other Firebase services; enforce permissions server side after verifying them.
- Verification needs a project ID: a service account credential, the app option, or the `GCLOUD_PROJECT` environment variable.
- `serveContentForUser` and `serveContentForAdmin` are your own functions.
- If verification or revocation fails, the sign-out example that revokes sessions still redirects to `/login`. Log the error in `catch`, and retry if revocation is required.
- The official client snippet uses the namespaced API and treats the sign-in result as a `User`, so it is described in prose here instead of copied.

## Related

- [Manage sessions](./admin-manage-sessions.md)
- [Service worker sessions](./web-service-worker-sessions.md)

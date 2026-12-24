---
source: https://firebase.google.com/docs/auth/admin/manage-cookies
---

# Session cookie login

Exchange an ID token for a session cookie, check it on each request, and revoke it on sign-out (Express and the Admin SDK).

## Create the cookie

Snippet taken from <https://firebase.google.com/docs/auth/admin/manage-cookies>

Adapted (not in the official docs): the imports, the app setup, the body and cookie parsers, and the check of the request body are added. The later examples use the same `app` and `getAuth`.

```javascript
import express from "express";
import cookieParser from "cookie-parser";
import { initializeApp } from "firebase-admin/app";
import { getAuth } from "firebase-admin/auth";

initializeApp();
const app = express();
app.use(express.json());
app.use(cookieParser());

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

## Check the cookie on a protected route

Snippet taken from <https://firebase.google.com/docs/auth/admin/manage-cookies>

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

## Sign out and revoke

Snippet taken from <https://firebase.google.com/docs/auth/admin/manage-cookies>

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

## Notes

- Source: https://firebase.google.com/docs/auth/admin/manage-cookies (retrieved 2026-12-23)
- The sign-out example revokes all sessions of the user, on every device.
- If verification or revocation fails, it still redirects to `/login`. Log the error in `catch`, and retry if revocation is required.
- `serveContentForUser` is your own function. If it is not defined, the protected route redirects to `/login` even when the cookie is valid.
- Adapted: the official example calls `toString()` on the body fields without checking them, so a request without them throws and returns a 500 error.
- The examples expect a JSON request body and a CSRF token that your login page sets in both the body and the `csrfToken` cookie.
- For sensitive applications, also require a recent sign-in before creating the cookie; see the reference page.

## Related

- [Session cookies](../references/auth/admin-manage-cookies.md)
- [Manage sessions](../references/auth/admin-manage-sessions.md)
- [Auth state persistence](../references/auth/web-auth-state-persistence.md)

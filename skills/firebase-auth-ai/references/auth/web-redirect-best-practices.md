---
source: https://firebase.google.com/docs/auth/web/redirect-best-practices
---

# Redirect Sign-In Best Practices

`signInWithRedirect()` uses a cross-origin iframe on your Firebase Hosting domain, which breaks in browsers that block third-party storage access. Apply one of these options so redirect sign-in works in production on all browsers (required on Chrome M115+, Firefox 109+, and Safari 16.1+).

## Signature / Usage

Apps hosted with Firebase Hosting on a `firebaseapp.com` subdomain are not affected. With a custom domain or `web.app` subdomain use Option 1; with another host use Option 2, 3, 4, or 5.

### Option 1: custom domain as `authDomain`

```javascript
const firebaseConfig = {
  apiKey: "<api-key>",
  authDomain: "<the-domain-that-serves-your-app>",
  databaseURL: "<database-url>",
  projectId: "<project-id>",
  appId: "<app-id>"
};
```

Then add `https://<the-domain-that-serves-your-app>/__/auth/handler` to the OAuth provider's authorized redirect URIs (and to the SAML ACS URL for SAML), make sure the `continue_uri` is in the Firebase authorized domains, and redeploy Firebase Hosting if needed to refresh `/__/firebase/init.json`. Do not change other fields of the config object.

### Option 2: switch to `signInWithPopup()`

The two halves below are alternatives ("before" and "after"), not one script.

```javascript
  // Before
  // ==============
  signInWithRedirect(auth, new GoogleAuthProvider());
  // After the page redirects back
  const userCred = await getRedirectResult(auth);

  // After
  // ==============
  const userCred = await signInWithPopup(auth, new GoogleAuthProvider());
```

Popups are occasionally blocked and are less smooth on mobile.

### Option 3: proxy auth requests to `firebaseapp.com`

Forward GET/POST requests for `https://<app domain>/__/auth/` to `https://<project>.firebaseapp.com/__/auth/` transparently (not with a 302 redirect), then apply Option 1.

```nginx
# reverse proxy for signin-helpers for popup/redirect sign in.
location /__/auth {
  proxy_pass https://<project>.firebaseapp.com;
}
```

### Option 4: self-host the sign-in helper code

Use only if the reverse proxy is infeasible. It does not work for Apple sign-in or SAML. Download the files, serve them at `https://<app domain>/__/auth/<filename>` and `https://<app domain>/__/firebase/init.json`, then apply Option 1.

```bash
mkdir signin_helpers/ && cd signin_helpers
wget https://<project>.firebaseapp.com/__/auth/handler
wget https://<project>.firebaseapp.com/__/auth/handler.js
wget https://<project>.firebaseapp.com/__/auth/experiments.js
wget https://<project>.firebaseapp.com/__/auth/iframe
wget https://<project>.firebaseapp.com/__/auth/iframe.js
wget https://<project>.firebaseapp.com/__/auth/links
wget https://<project>.firebaseapp.com/__/auth/links.js
wget https://<project>.firebaseapp.com/__/firebase/init.json
```

Download and sync these files periodically to pick up bug fixes; several important fixes were pushed in Q3 2026. A [sample server implementation](https://go.dev/play/p/yvHmY9Bd50N) downloads and hosts them.

### Option 5: handle provider sign-in independently

A complex approach that needs additional SDKs. Obtain the provider credential with the provider's own SDK and exchange it with `signInWithCredential()`.

```javascript
  // `googleUser` from the onsuccess Google Sign In callback.
  //  googUser = gapi.auth2.getAuthInstance().currentUser.get();
  const credential = GoogleAuthProvider.credential(googleUser.getAuthResponse().id_token);
  const result = await signInWithCredential(auth, credential);
```

## Options / Props

| Option | When to use |
| --- | --- |
| 1. `authDomain` = custom domain | Firebase Hosting with a custom or `web.app` domain |
| 2. `signInWithPopup()` | Any host, when popups are acceptable |
| 3. Reverse proxy | Non-Firebase host |
| 4. Self-host helper code | Non-Firebase host where a proxy is not possible (no Apple or SAML) |
| 5. Independent provider sign-in | When none of the popup/redirect helpers fit |

## Notes

- Source: https://firebase.google.com/docs/auth/web/redirect-best-practices (retrieved 2026-12-23)
- `gapi.auth2` in the Option 5 comment belongs to the older Google sign-in library; the official text points to [Sign In With Google](https://developers.google.com/identity/gsi/web/guides/overview).

## Related

- [Google Sign-In](./web-google-signin.md)

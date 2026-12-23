---
source: https://firebase.google.com/docs/auth/web/cordova
---

# OAuth Sign-In in Cordova

In a Cordova environment, the Firebase JS SDK supports any OAuth provider by running the OAuth flow manually and passing the resulting credential to Firebase.

## Signature / Usage

Run the provider's native flow, then sign in with the credential. For Google:

Snippet taken from <https://firebase.google.com/docs/auth/web/google-signin>

```javascript
function handleCredentialResponse(response) {
  // Build Firebase credential with the Google ID token.
  const idToken = response.credential;
  const credential = GoogleAuthProvider.credential(idToken);

  // Sign in with credential from the Google user.
  signInWithCredential(auth, credential).catch((error) => {
    // Handle Errors here.
    const errorCode = error.code;
    const errorMessage = error.message;
    // The email of the user's account used.
    const email = error.customData?.email;
    // The credential that was used.
    const credential = GoogleAuthProvider.credentialFromError(error);
    // ...
  });
}
```

Manual flows are described on each provider's page: [Google](./web-google-signin.md), [GitHub](./web-github-auth.md), [Yahoo](./web-yahoo-oauth.md), [Facebook](./web-facebook-login.md), [Twitter](./web-twitter-login.md), [Microsoft](./web-microsoft-oauth.md), and Apple (<https://firebase.google.com/docs/auth/web/apple>). For Apple, obtain the Apple ID token with [Sign in with Apple JS](https://developer.apple.com/documentation/signinwithapplejs/configuring_your_webpage_for_sign_in_with_apple), then build a credential from it.

## Notes

- Source: https://firebase.google.com/docs/auth/web/cordova (retrieved 2026-12-23)
- Dynamic Links shut down on August 25, 2025, which affects Cordova OAuth support for web apps, email link authentication for mobile apps, and OAuth flows for Android apps using older Auth SDKs. Upgrade the SDK and follow the [deprecation FAQ](https://firebase.google.com/support/dynamic-links-faq#impacts-on-email-link-authentication).
- Yahoo access tokens cannot be used as credentials; see [Yahoo OAuth](./web-yahoo-oauth.md).

## Related

- [Google Sign-In](./web-google-signin.md)

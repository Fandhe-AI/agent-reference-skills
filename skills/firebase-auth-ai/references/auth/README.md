# auth

| Name | Description | Path |
| --- | --- | --- |
| overview | What Firebase Authentication offers, sign-in methods, Identity Platform upgrade, limits and pricing | [overview.md](./overview.md) |
| where-to-start | Choosing between custom auth, FirebaseUI, the SDK, anonymous auth, and the Admin SDK | [where-to-start.md](./where-to-start.md) |
| admin | Admin Authentication API: user management, custom tokens, ID token verification, custom claims | [admin.md](./admin.md) |
| admin-create-custom-tokens | `createCustomToken`, signing service accounts, reserved claims, security risk | [admin-create-custom-tokens.md](./admin-create-custom-tokens.md) |
| admin-custom-claims | `setCustomUserClaims`, role-based access, propagation, limits | [admin-custom-claims.md](./admin-custom-claims.md) |
| admin-email-action-links | Password reset, email verification, and sign-in links; `ActionCodeSettings` | [admin-email-action-links.md](./admin-email-action-links.md) |
| admin-errors | Admin Node.js Auth error codes (`auth/...`) | [admin-errors.md](./admin-errors.md) |
| admin-import-users | `importUsers` bulk import with password hash algorithms | [admin-import-users.md](./admin-import-users.md) |
| admin-manage-cookies | Session cookies: `createSessionCookie`, `verifySessionCookie`, sign-out | [admin-manage-cookies.md](./admin-manage-cookies.md) |
| admin-manage-mfa-users | Second factors with `createUser` / `updateUser` | [admin-manage-mfa-users.md](./admin-manage-mfa-users.md) |
| admin-manage-sessions | `revokeRefreshTokens`, `checkRevoked`, revocation in Security Rules | [admin-manage-sessions.md](./admin-manage-sessions.md) |
| admin-manage-users | Get, create, update, delete, list users; password hashes | [admin-manage-users.md](./admin-manage-users.md) |
| admin-verify-id-tokens | `verifyIdToken` and third-party JWT verification | [admin-verify-id-tokens.md](./admin-verify-id-tokens.md) |
| configure-oauth-rest-api | OAuth provider configuration with the Identity Platform REST API | [configure-oauth-rest-api.md](./configure-oauth-rest-api.md) |
| configure-providers-cli | Providers in `firebase.json` and `firebase deploy --only auth` | [configure-providers-cli.md](./configure-providers-cli.md) |
| custom-email-handler | Custom page for password reset, email recovery, and email verification | [custom-email-handler.md](./custom-email-handler.md) |
| customize-auth-emails | Email templates, action URL, SMTP, template language | [customize-auth-emails.md](./customize-auth-emails.md) |
| email-custom-domain | Custom domain for authentication emails | [email-custom-domain.md](./email-custom-domain.md) |
| extend-with-blocking-functions | `beforeUserCreated`, `beforeUserSignedIn`, session claims, `HttpsError` | [extend-with-blocking-functions.md](./extend-with-blocking-functions.md) |
| extend-with-functions | Background triggers `onUserCreated` / `onUserDeleted` (Preview) | [extend-with-functions.md](./extend-with-functions.md) |
| faq-and-troubleshooting | SMS abuse, authorized domains, OAuth client errors, `%APP_NAME%` | [faq-and-troubleshooting.md](./faq-and-troubleshooting.md) |
| import-export-users-cli | `auth:import` / `auth:export`, hash parameters, file formats | [import-export-users-cli.md](./import-export-users-cli.md) |
| limits | Account, email, SMS, and API rate limits | [limits.md](./limits.md) |
| users | User properties, tokens, verified emails, multiple accounts per email | [users.md](./users.md) |
| web-account-linking | Link and unlink providers, merge accounts | [web-account-linking.md](./web-account-linking.md) |
| web-anonymous-auth | `signInAnonymously` and upgrading to a permanent account | [web-anonymous-auth.md](./web-anonymous-auth.md) |
| web-auth-state-persistence | `setPersistence`: local, session, in-memory | [web-auth-state-persistence.md](./web-auth-state-persistence.md) |
| web-chrome-extension | `firebase/auth/web-extension` and offscreen documents | [web-chrome-extension.md](./web-chrome-extension.md) |
| web-cordova | OAuth sign-in in Cordova with manual flows | [web-cordova.md](./web-cordova.md) |
| web-custom-auth | `signInWithCustomToken` with your own auth server | [web-custom-auth.md](./web-custom-auth.md) |
| web-custom-dependencies | `initializeAuth` dependencies to reduce bundle size | [web-custom-dependencies.md](./web-custom-dependencies.md) |
| web-email-link-auth | Passwordless sign-in with `sendSignInLinkToEmail` / `signInWithEmailLink` | [web-email-link-auth.md](./web-email-link-auth.md) |
| web-facebook-login | Facebook sign-in: popup, redirect, manual flow | [web-facebook-login.md](./web-facebook-login.md) |
| web-firebaseui | FirebaseUI for React, Shadcn, and Angular | [web-firebaseui.md](./web-firebaseui.md) |
| web-get-started-react | React app with `onAuthStateChanged`, sign-up, sign-in, sign-out | [web-get-started-react.md](./web-get-started-react.md) |
| web-github-auth | GitHub sign-in: popup, redirect, access token credential | [web-github-auth.md](./web-github-auth.md) |
| web-google-signin | Google sign-in, account linking errors, manual flow, custom redirect domain | [web-google-signin.md](./web-google-signin.md) |
| web-manage-users | Profile, email, password, verification, deletion, re-authentication | [web-manage-users.md](./web-manage-users.md) |
| web-microsoft-oauth | Microsoft sign-in with `OAuthProvider` | [web-microsoft-oauth.md](./web-microsoft-oauth.md) |
| web-multi-factor | SMS multi-factor enrollment and sign-in | [web-multi-factor.md](./web-multi-factor.md) |
| web-openid-connect | OIDC providers with `OAuthProvider` | [web-openid-connect.md](./web-openid-connect.md) |
| web-passing-state-in-email-actions | Continue URL and `ActionCodeSettings` | [web-passing-state-in-email-actions.md](./web-passing-state-in-email-actions.md) |
| web-password-auth | Email and password accounts, password policy, enumeration protection | [web-password-auth.md](./web-password-auth.md) |
| web-phone-auth | SMS sign-in, `RecaptchaVerifier`, fictional numbers | [web-phone-auth.md](./web-phone-auth.md) |
| web-redirect-best-practices | `signInWithRedirect` on browsers that block third-party storage | [web-redirect-best-practices.md](./web-redirect-best-practices.md) |
| web-saml | SAML providers with `SAMLAuthProvider` | [web-saml.md](./web-saml.md) |
| web-service-worker-sessions | Passing ID tokens to the server with a service worker | [web-service-worker-sessions.md](./web-service-worker-sessions.md) |
| web-start | First steps: initialize, sign up, sign in, observe state | [web-start.md](./web-start.md) |
| web-totp-mfa | TOTP multi-factor enrollment, sign-in, unenrollment | [web-totp-mfa.md](./web-totp-mfa.md) |
| web-twitter-login | Twitter sign-in: popup, redirect, manual flow | [web-twitter-login.md](./web-twitter-login.md) |
| web-yahoo-oauth | Yahoo sign-in with `OAuthProvider` | [web-yahoo-oauth.md](./web-yahoo-oauth.md) |

---
source: https://firebase.google.com/docs/auth/faq-and-troubleshooting
---

# FAQ and Troubleshooting (Web and Common)

Answers to common questions about phone authentication, authorized domains, OAuth clients, and email templates.

## Signature / Usage

Errors with a fix below:

```text
AuthErrorCode.INVALID_OAUTH_CLIENT_ID
```

For `AuthErrorCode.INVALID_OAUTH_CLIENT_ID`: disable and re-enable the **Google** sign-in method (saving after each step), and check that the OAuth client ID and secret in that provider's configuration match the web client under **Credentials > OAuth 2.0 Client IDs** in the Google Cloud console.

```text
This domain YOUR_REDIRECT_DOMAIN is not authorized to run this operation.
```

The redirect domain isn't authorized, or the API key used by Authentication is invalid. The hostname of the page showing the error is your current `authDomain`. First add the domain to **Authorized domains**. Then check the `Browser key`: it must not be deleted, the Firebase Authentication API must be among its allowed APIs, and with self-hosted sign-in code the key and `projectId` in `__/firebase/init.json` must match your `firebaseConfig`. If it was deleted, click your web app under **Project settings > Your apps** to create a new key, then redeploy (or update `init.json` first when self-hosting).

## Options / Props

| Question | Answer |
| --- | --- |
| Which regions support phone auth? | Verification works globally, but not all networks deliver reliably; see the [official region list](https://firebase.google.com/docs/auth/faq-and-troubleshooting) |
| No-cost SMS on the Spark plan? | Since September 2024, projects must be linked to a Cloud Billing account to use SMS |
| Are numbers ported between carriers supported? | No. All SMS to them are undeliverable, and there is no workaround |
| Authorized domains | Needed for Phone, Google, OAuth, or SAML providers, continue URLs, and passkeys. The default Hosting domains are authorized automatically; add others, including `chrome-extension://EXTENSION_ID`. Authorizing a domain allows any path and port |

## Notes

- Source: https://firebase.google.com/docs/auth/faq-and-troubleshooting (retrieved 2026-12-23)
- Prevent SMS abuse: set an [SMS region policy](https://console.firebase.google.com/project/_/authentication/settings) (success rates of 70-85% are healthy; below 50% often indicates abuse), limit authorized domains, and [enforce App Check](../app-check/overview.md) for Authentication in the console, after monitoring. Check that the reCAPTCHA Enterprise approved sites include only production sites. App Check does not stop users from misusing your app, such as starting sign-ins to trigger SMS.
- Projects created after April 28, 2025 don't authorize `localhost` by default. Don't authorize it in production projects.
- To construct a web client manually (rarely needed; re-enabling Google sign-in is usually easier): in **Credentials**, create a **Web application** OAuth client with JavaScript origins `http://localhost`, `http://localhost:5000`, `https://PROJECT_ID.firebaseapp.com`, `https://PROJECT_ID.web.app` and redirect URIs `https://PROJECT_ID.firebaseapp.com/__/auth/handler`, `https://PROJECT_ID.web.app/__/auth/handler`. Then paste its ID and secret into the Google provider. Drop the `localhost` origins in production.
- `%APP_NAME%` in the email templates is the OAuth brand name if available. Otherwise it is the default Hosting site name for web apps, or the store app name for mobile apps with a package name or bundle ID, falling back to the Hosting site name and then the project ID. SMS messages don't use the OAuth brand name.

## Related

- [Authentication limits](./limits.md)
- [Redirect best practices](./web-redirect-best-practices.md)
- [App Check overview](../app-check/overview.md)

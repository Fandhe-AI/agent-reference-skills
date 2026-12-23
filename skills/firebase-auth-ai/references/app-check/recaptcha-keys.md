---
source: https://firebase.google.com/docs/app-check/recaptcha-keys
---

# reCAPTCHA Enterprise keys for App Check (Web)

The reCAPTCHA Enterprise provider needs a score-based key, which is invisible to users.

## Signature / Usage

You need the IAM role reCAPTCHA Enterprise Admin (`roles/recaptchaenterprise.admin`).

To create a web key in the Google Cloud console:

1. Open the [Fraud Defense page](https://console.cloud.google.com/security/recaptcha) and check that the correct project is selected.
2. Click **Create key** and enter a **Display name**.
3. Select the **Web** application type.
4. Keep **Disable domain verification** turned off.
5. In **Domain list**, click **Add a domain** for each domain.
6. Optionally, for a test key of a non-production app: in **Additional settings**, leave **Will you use challenges?** off, turn on **Are you creating this key for testing purposes only?**, and set a score from 0 to 1.0 with **Set score**.
7. Click **Create key**.

Alternatively, use the [gcloud CLI](https://docs.cloud.google.com/recaptcha/docs/create-key-website#create-recaptcha-key-gcloud) or the [REST API](https://docs.cloud.google.com/recaptcha/docs/create-key-website#create-recaptcha-key-REST).

Then register the key in the Firebase console and pass it to the provider in your app:

Snippet excerpted from <https://firebase.google.com/docs/app-check/web/recaptcha-enterprise-provider>.

```javascript
// Create a ReCaptchaEnterpriseProvider instance
// using your reCAPTCHA Enterprise key and pass it to `initializeAppCheck()`.
const appCheck = initializeAppCheck(app, {
  provider: new ReCaptchaEnterpriseProvider(RECAPTCHA_KEY),
  isTokenAutoRefreshEnabled: true // Set to true to allow auto-refresh.
});
```

## Options / Props

| Name | Description |
| --- | --- |
| Domain list | Domains served by the app. A listed domain covers its subdomains |
| Disable domain verification | Leave off. Turning it on lets anyone use the key |
| Test key score | Fixed score returned for assessments of a testing key |

### Recommendations

- There is no limit on the number of keys. Create one key per registered Firebase App, including apps of the same platform that share a project.
- Use separate keys for development, staging, and production (each in its own Firebase project), so that non-production data does not pollute the risk analysis.

## Notes

- Source: https://firebase.google.com/docs/app-check/recaptcha-keys (retrieved 2026-12-23)
- Never add `localhost` as a domain to a key that is used, or will be used, for production. Use a separate test key or the [debug provider](./web-debug-provider.md).
- Do not commit a test key to a public repository or ship it in builds. Use test keys only with non-production versions; for local testing of a production build that uses a production key, use the debug provider.
- App Check does not support web apps that serve on more than 250 domains.

## Related

- [Web reCAPTCHA Enterprise provider](./web-recaptcha-enterprise-provider.md)

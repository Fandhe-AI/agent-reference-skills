---
source: https://docs.cloud.google.com/recaptcha/docs/overview
---

# Google Cloud Fraud Defense overview

reCAPTCHA is part of Google Cloud Fraud Defense, a fraud and abuse prevention platform for bot, account, and transaction protection. It protects websites and mobile applications against spam and abuse and detects credential stuffing, account takeover (ATO), and automated account creation. It offers granular scores, reason codes for risky events, mobile app SDKs, Password defense, multi-factor authentication (MFA), and site-specific model tuning.

## Signature / Usage

### Fraud Defense tiers

Fraud Defense offers three usage-based tiers: Enterprise, Premium, and Essentials. See compare-tiers.md for the feature comparison.

### Request flow between client, backend and Fraud Defense

1. The client loads the web page from the backend or launches the mobile application.
2. The web page or mobile application initializes the reCAPTCHA JavaScript API or mobile SDK, which begins collecting signals.
3. When the end user triggers an action protected by Fraud Defense such as login, the JavaScript API or mobile SDK requests a verdict from Fraud Defense.
4. Fraud Defense returns an encrypted reCAPTCHA token to the client for later use.
5. The client sends the encrypted token to the backend for assessment.
6. The backend sends the create assessment (`assessments.create`) request and the encrypted token to Fraud Defense.
7. Fraud Defense returns a verdict based on the evaluated risk. The verdict includes a risk score from 0.0 to 1.0 and reason codes.
8. Depending on the verdict, the backend decides the next steps for that user request or action.

As the comment in the snippet below says, the token must be validated by creating an assessment (steps 5 to 7); the client-side call alone is not protection.

Client-side step 3 (JavaScript API, score-based key):

```html
<script>
function onClick(e) {
  e.preventDefault();
  grecaptcha.enterprise.ready(async () => {
    const token = await grecaptcha.enterprise.execute('KEY_ID', {action: 'LOGIN'});
    // IMPORTANT: The 'token' that results from execute is an encrypted response sent by
    // reCAPTCHA to the end user's browser.
    // This token must be validated by creating an assessment.
    // See https://cloud.google.com/recaptcha/docs/create-assessment
  });
}
</script>
```

## Notes

- Google Cloud Fraud Defense was formerly reCAPTCHA Enterprise. The API stays `recaptchaenterprise.googleapis.com`, the gcloud group stays `recaptcha`, and IAM roles stay `roles/recaptchaenterprise.*`.
- Snippet taken from https://docs.cloud.google.com/recaptcha/docs/instrument-web-pages (the overview twin has no code).
- Source: https://docs.cloud.google.com/recaptcha/docs/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The twin also links to a demo website quickstart and to finding the legacy reCAPTCHA secret key for plugins (see create-key-website.md).

## Related

- [compare-tiers.md](./compare-tiers.md)
- [implementation-workflow.md](./implementation-workflow.md)
- [keys.md](./keys.md)
- [instrument-web-pages.md](./instrument-web-pages.md)

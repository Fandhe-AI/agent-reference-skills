---
source: https://docs.cloud.google.com/recaptcha/docs/implementation-workflow
---

# Fraud Defense implementation workflow

Implementation paths of Google Cloud Fraud Defense to protect websites, mobile applications, APIs, or content served by a web application firewall (WAF).

## Signature / Usage

### Websites

1. Create reCAPTCHA keys: choose the reCAPTCHA key type that is best for your use case and create the keys.
2. Integrate Fraud Defense with your website: install the keys on your web pages with the reCAPTCHA JavaScript API to collect information about the user actions and send it to Fraud Defense.
3. Integrate Fraud Defense with your backend: from your backend server, create assessments to verify the token sent by Fraud Defense and assess the risk. Interpret the assessment scores and the associated risk, and define how to handle users (for example, allow the user to sign in only when the score is high, which indicates low risk).

Setup guide: https://docs.cloud.google.com/recaptcha/docs/setup-overview-web

Step 2 on a web page (JavaScript API, score-based key; the token is then sent to the backend for step 3):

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

### Mobile applications

1. Create reCAPTCHA keys: create score-based keys for your mobile applications.
2. Integrate with your mobile application: install the keys in your mobile application with the Fraud Defense SDK.
3. Integrate with your backend: from your backend server, create assessments to verify the token sent by Fraud Defense, assess the risk, interpret the scores and define how to handle users.

Setup guide: https://docs.cloud.google.com/recaptcha/docs/setup-overview-mobile

### WAF

1. Select WAF features: understand the WAF features and choose one or more that suit your use case.
2. Integrate with your website or mobile application: create reCAPTCHA keys for WAF and install them on your web pages with the reCAPTCHA JavaScript API or in mobile applications with the Fraud Defense SDK.
3. Integrate with your WAF service provider: to let your WAF service provider manage the incoming user requests, configure policies based on the scores returned by Fraud Defense.

Setup guide: https://docs.cloud.google.com/recaptcha/docs/setup-overview-ca

### Application servers (reCAPTCHA express)

1. Create express keys for your application server.
2. Integrate with your backend: from your backend server, create assessments to assess the risk, interpret the scores and define how to handle users.

Setup guide: https://docs.cloud.google.com/recaptcha/docs/express-standalone

## Notes

- After you set up Fraud Defense, the source recommends that you annotate the assessments whenever you have more information about the user interactions; this helps Fraud Defense tune your site-specific model and improve the risk detection. You can also set up additional security to protect user accounts and payment workflows (websites) or user accounts (mobile applications).
- Snippet taken from https://docs.cloud.google.com/recaptcha/docs/instrument-web-pages (the workflow twin has no code; see instrument-web-pages.md).
- Cloud Armor / WAF policy configuration belongs to the `gcp-security` skill; this page only names the WAF path.
- Source: https://docs.cloud.google.com/recaptcha/docs/implementation-workflow (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [overview.md](./overview.md)
- [prepare-environment.md](./prepare-environment.md)
- [choose-key-type.md](./choose-key-type.md)
- [create-key-website.md](./create-key-website.md)
- [create-key-mobile.md](./create-key-mobile.md)
- [instrument-web-pages.md](./instrument-web-pages.md)

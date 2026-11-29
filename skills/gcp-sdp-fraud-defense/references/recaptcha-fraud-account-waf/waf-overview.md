---
source: https://docs.cloud.google.com/recaptcha/docs/waf-overview
---

# reCAPTCHA for WAF overview

reCAPTCHA (part of Google Cloud Fraud Defense, formerly reCAPTCHA Enterprise) provides a plugin deployed as a service at the WAF layer to detect, stop, or manage automated activity accessing your websites or services. It uses advanced risk analysis to distinguish legitimate from fraudulent requests, and lets the WAF allow, block or redirect requests based on token attributes and configured security rules.

## Signature / Usage

The request flow of reCAPTCHA for WAF:

1. The end user triggers an application action protected by reCAPTCHA for WAF.
2. The reCAPTCHA JavaScript client issues an encrypted token that contains the reCAPTCHA's assessment and the associated attributes.
3. The reCAPTCHA token is attached to the follow-up requests.
4. The WAF service provider deciphers this token. Based on the token attributes and configured security rules, it allows, blocks, or redirects the incoming requests to an interstitial challenge page.

Snippet taken from https://docs.cloud.google.com/recaptcha/docs/implement-waf-ca (creating a WAF-enabled key for Cloud Armor; the source overview page has no code block). Replace the upper-case placeholders; `WAF_SERVICE` is `CA` for Cloud Armor.

```bash
gcloud recaptcha keys create \
--web \
--display-name=DISPLAY_NAME  \
--integration-type=INTEGRATION_TYPE \
--domains=DOMAIN_NAME \
--waf-feature=WAF_FEATURE \
--waf-service=WAF_SERVICE
```

## Notes

- Source: https://docs.cloud.google.com/recaptcha/docs/waf-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/recaptcha/docs/implement-waf-ca
- Supported WAF service providers: Google Cloud's built-in WAF, Google Cloud Armor (it uses security policies); third-party WAF service providers Fastly Edge Compute and Cloudflare Workers.
- Benefits: the backend server code does not need to be modified because the integration occurs at the WAF layer; frontend JavaScript does not need to be modified because the integrations can dynamically inject a JavaScript client integration (for session-token and challenge-page keys) or no client at all is needed (for express keys); bot traffic is mitigated at the edge of your network, reducing load on your protected backend; Google Cloud Armor security policies streamline access rules to your protected application.
- Use this integration when your application is already behind a WAF and you want to decouple reCAPTCHA policy changes from frontend and backend code.
- WAF service providers filter traffic with policies (rules) based on conditions such as IP address, IP range, region code, or request headers of an incoming request; Cloud Armor uses security policies.
- Product name: the source says "reCAPTCHA for WAF"; the product is part of Google Cloud Fraud Defense (formerly reCAPTCHA Enterprise). The API stays `recaptchaenterprise.googleapis.com`.
- Distance: Cloud Armor security policies and bot management rules are covered by `gcp-security`; this page covers only the reCAPTCHA side.

## Related

- [features-ca.md](./features-ca.md)
- [implement-waf-ca.md](./implement-waf-ca.md)

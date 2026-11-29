---
source: https://docs.cloud.google.com/recaptcha/docs/keys
---

# reCAPTCHA keys

A reCAPTCHA key is a unique, case-sensitive string of 40 characters installed on web pages, in mobile applications, or at the WAF layer. It returns a score for each request based on user interactions, which you interpret to allow or block users. In some API reference parts keys are called site keys.

## Signature / Usage

Example key format: `6Lcm3XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX5mfX`. On a web page the key is installed with the JavaScript API, where `KEY_ID` stands for the key:

```html
<head>
<script src="https://www.google.com/recaptcha/enterprise.js?render=KEY_ID"></script>
....
</head>
```

### Integration types

- `SCORE` (legacy `v3`): Returns risk scores. It doesn't display the **I'm not a robot** checkbox and never shows CAPTCHA challenges.
- `CHECKBOX` (legacy `v2 Checkbox`): Displays the **I'm not a robot** checkbox and might show CAPTCHA challenges after the checkbox is selected.
- `POLICY_BASED_CHALLENGE`: Triggers CAPTCHA challenges based on a score threshold and challenge difficulty.
- `INVISIBLE` (legacy `v2 Invisible`): Doesn't display the **I'm not a robot** checkbox, but might show CAPTCHA challenges after risk analysis.
- Universal (Preview): Uses Policy Engine to configure automatic token attachment (AutoExecute) and custom rules for triggering CAPTCHA challenges (https://docs.cloud.google.com/recaptcha/docs/install-universal-keys-web-pages).

## Options / Props

### Keys per platform

| Platform | Description | Supported keys | Challenge type |
|----------|-------------|----------------|----------------|
| web | For integration on web pages. | Score-based keys | `SCORE` |
| web | For integration on web pages. | Checkbox keys | `CHECKBOX` |
| web | For integration on web pages. | Policy-based challenge keys | `POLICY_BASED_CHALLENGE` |
| mobile | For integration with Android and iOS apps. | reCAPTCHA keys for Android | `SCORE` |
| mobile | For integration with Android and iOS apps. | reCAPTCHA keys for iOS | `SCORE` |
| WAF | For web pages and APIs served through WAF or Edge compute servers. | action-token keys | `SCORE` and `CHECKBOX` |
| WAF | For web pages and APIs served through WAF or Edge compute servers. | session-token keys | `SCORE` |
| WAF | For web pages and APIs served through WAF or Edge compute servers. | challenge-page keys | `INVISIBLE` |
| API | For integration with APIs or clients like IoT devices that do not support the reCAPTCHA JavaScript or mobile SDKs. | express keys | `SCORE` |

## Notes

- To check the version a key uses in the console or to find the site key and secret key for third-party CMS plugins (WordPress, Shopify), see reconcile-legacy-terminology.md.
- Snippet taken from https://docs.cloud.google.com/recaptcha/docs/instrument-web-pages (the keys twin has no code; the `....` line is part of the source block).
- Source: https://docs.cloud.google.com/recaptcha/docs/keys (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [choose-key-type.md](./choose-key-type.md)
- [create-key-website.md](./create-key-website.md)
- [create-key-mobile.md](./create-key-mobile.md)
- [manage-keys.md](./manage-keys.md)
- [reconcile-legacy-terminology.md](./reconcile-legacy-terminology.md)

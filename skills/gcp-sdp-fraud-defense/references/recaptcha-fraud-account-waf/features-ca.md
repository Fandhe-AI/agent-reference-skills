---
source: https://docs.cloud.google.com/recaptcha/docs/features-ca
---

# reCAPTCHA features for Google Cloud Armor

reCAPTCHA (part of Google Cloud Fraud Defense, formerly reCAPTCHA Enterprise) offers three features for integrating with Google Cloud Armor: action-tokens, session-tokens and the challenge page. You can use one or more in a single application, for example a session-token on all pages with suspicious requests redirected to the challenge page based on the session-token's score, plus an action-token for high-profile actions such as checkout.

## Signature / Usage

### Action-tokens workflow

1. When an end user triggers an action protected by reCAPTCHA, the web page or mobile application sends signals collected in the browser to reCAPTCHA for analysis.
2. reCAPTCHA sends an action-token to the web page or the mobile application.
3. You attach this action-token to the header of the request that you want to protect.
4. When the end user requests access with the action-token, Google Cloud Armor decodes and validates the action-token attributes instead of your backend application.
5. Google Cloud Armor applies actions based on your configured security policy rules.

Snippet taken from https://docs.cloud.google.com/recaptcha/docs/implement-waf-ca (the source features page has no code block):

```text
 X-Recaptcha-Token: value-of-your-action-token
```

### Session-tokens workflow

1. The browser loads the reCAPTCHA JavaScript from reCAPTCHA.
2. The reCAPTCHA JavaScript sets a session-token as a cookie on the end-user's browser after calling `execute()`.
3. The end-user's browser stores the cookie and the reCAPTCHA JavaScript refreshes the cookie every 30 minutes as long as the JavaScript remains active.
4. When the user requests access with the cookie, Google Cloud Armor validates this cookie and applies actions based on the security policy rules.

Snippet taken from https://docs.cloud.google.com/recaptcha/docs/implement-waf-ca (sample session-token cookie):

```text
   recaptcha-ca-t=value-of-your-session-token;domain=domain;expires=expiration_time
```

### Challenge page workflow

1. At the Google Cloud Armor layer, the user's first request is redirected to the reCAPTCHA challenge page.
2. reCAPTCHA responds with an HTML page embedded with the reCAPTCHA JavaScript.
3. When the challenge page is rendered, reCAPTCHA assesses the user interaction and, if necessary, serves a CAPTCHA challenge.
4. If the interaction passes the assessment, reCAPTCHA issues an exemption cookie that the browser attaches to subsequent requests to the same site until it expires (by default three hours). If it does not pass, no exemption cookie is issued.
5. reCAPTCHA reloads the web page with the exemption cookie if the user accesses it with a GET/HEAD call. For a POST/PUT call, the user needs to click the reload link on the page.
6. Google Cloud Armor exempts requests that have a valid exemption cookie from being redirected again and grants access.

## Options / Props

### Feature comparison

| Comparison category | reCAPTCHA action-tokens | reCAPTCHA session-tokens | reCAPTCHA challenge page |
|---|---|---|---|
| Use case | Protect user actions, such as login or comment posts. | Protect the whole user session on the site's domain. | Use when you suspect spam activity directed to your site and need to screen out bots. This method interrupts a user's activity because the user has to verify a CAPTCHA challenge. |
| Supported platforms | Websites and mobile applications | Websites | Websites |
| Client integration effort | Medium. Manual client-side integration. | Medium. Install reCAPTCHA JavaScript manually or through injection on the WAF. | Low. Interstitial triggered by security policies. |
| Detection accuracy | Highest. Client, server, and action specific signals are available. | High. Client and server specific signals are available. | Medium. Client and server specific signals are available; client signals are only available in an interstitial page. |
| Supported reCAPTCHA version | reCAPTCHA score-based and checkbox keys | reCAPTCHA score-based keys | reCAPTCHA challenge-based keys embedded in an interstitial page |

## Notes

- Source: https://docs.cloud.google.com/recaptcha/docs/features-ca (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippets taken from https://docs.cloud.google.com/recaptcha/docs/implement-waf-ca
- Only reCAPTCHA action-tokens are supported for integrating reCAPTCHA with Google Cloud Armor on mobile applications.
- A session-token lets you reuse a valid token across requests for a specified period, so you do not need to call `execute()` for every user action. To let reCAPTCHA learn the browsing pattern of end users, the source recommends a session-token on all the web pages of your site.
- The sequence diagrams of the source are omitted. The redirect and possible CAPTCHA challenge of the challenge page interrupt a user's activity; the source recommends it to screen out bots when you suspect spam activity directed to your site.
- Distance: Cloud Armor security policies themselves are covered by `gcp-security`.

## Related

- [waf-overview.md](./waf-overview.md)
- [implement-waf-ca.md](./implement-waf-ca.md)
- Token attributes for Cloud Armor: https://docs.cloud.google.com/recaptcha/docs/token-attr-ca
- Mobile applications: https://docs.cloud.google.com/recaptcha/docs/implement-waf-ca-mobile
- Examples: https://docs.cloud.google.com/recaptcha/docs/examples-ca

---
source: https://docs.cloud.google.com/recaptcha/docs/choose-key-type
---

# Choose a reCAPTCHA key type

Compares the key types supported for web, mobile, WAF (Google Cloud Armor) and API (express) integrations so you can pick the right one.

## Signature / Usage

Borrowed example of creating a website key with a chosen integration type:

Adapted (not in the official docs): removed the trailing `\` after `--domains=DOMAIN_NAME` so the command does not continue into the next line.

```bash
gcloud recaptcha keys create \
        --web \
        --display-name=DISPLAY_NAME  \
        --integration-type=INTEGRATION_TYPE \
        --domains=DOMAIN_NAME
```

## Options / Props

### Key types per platform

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

### Web: score-based vs checkbox vs policy-based challenge

| Comparison category | Score-based key (Recommended) | Checkbox key | Policy-based challenge key |
|---|---|---|---|
| Description | Score-based keys let you verify whether an interaction is legitimate without any user interaction. | Checkbox keys use a checkbox challenge that requires user interaction to verify that the user is not a robot. Also, you can use checkbox keys to protect specific actions with CAPTCHA challenges. Note: We don't recommend using checkbox keys because they increase user friction and don't significantly improve accuracy. | Policy-based challenge keys trigger CAPTCHA challenges based on the configured score threshold. You can use policy-based challenge keys to protect specific actions using CAPTCHA challenges. |
| How it works | With score-based keys, the reCAPTCHA Enterprise API returns a score, which you can use to take action in the context of your site. Examples of actions you might take include requiring additional factors of authentication, sending a post to moderation, or throttling bots that might be scraping content. | A checkbox key renders an **I'm not a robot** checkbox that a user must click to verify that they're not a robot. This checkbox key might or might not challenge them with CAPTCHA challenges. In both cases, the reCAPTCHA Enterprise API returns a score. CAPTCHA challenges require a user to select certain kinds of objects, such as street signs, from a collection of images. Before using CAPTCHA challenges, you must understand the CAPTCHA challenges caveats. | With policy-based challenge keys, CAPTCHA challenges are triggered if the initial score that is computed by reCAPTCHA is below the configured score threshold. Policy-based challenge keys differ from checkbox keys because they can deterministically trigger CAPTCHA challenges. CAPTCHA challenges require a user to select certain kinds of objects, such as street signs, from a collection of images. Before using CAPTCHA challenges, you must understand the CAPTCHA challenges caveats. |
| Supported platforms | Websites and mobile platforms. | Websites only. | Websites only. |
| Use cases | Score-based keys are appropriate for the following use cases: - Websites that have accessibility requirements. - For payment-related transactions that prefer less friction for better conversion rates. - Situations where you want to use additional features such as password check (Password defense) or Multi-factor authentication (MFA). - Sites accessed through mobile applications. Note: We recommend that you don't use reCAPTCHA for websites in embedded WebViews, and instead use the built-in reCAPTCHA iOS and Android SDKs. | Checkbox keys are appropriate for forms, logins, and signups on web pages. Though it might cause extra friction for users, an extra step such as CAPTCHA challenge helps to deter unsophisticated attackers. | Policy-based challenge keys are appropriate for forms, logins, and signups on web pages. Though it might cause extra friction for users, an extra step such as CAPTCHA challenge helps to deter unsophisticated attackers. |

### WAF (reCAPTCHA for Google Cloud Armor)

| Comparison category | reCAPTCHA action-tokens | reCAPTCHA session-tokens | reCAPTCHA challenge page |
|---|---|---|---|
| Use case | Use to protect user actions, such as **login** or **comment posts**. | Use to protect the whole user session on the site's domain. | Use when you suspect spam activity directed to your site and you need to screen out bots. **This method interrupts a user's activity because the user has to verify a CAPTCHA challenge.** |
| Supported platforms | Websites and mobile applications | Websites | Websites |
| Client integration effort | **Medium** Manual client-side integration. | **Medium** Install reCAPTCHA JavaScript manually or through injection on the WAF. | **Low** Interstitial triggered by security policies. |
| Detection accuracy | **Highest** Client, server, and action specific signals are available. | **High** Client and server speicific signals are available. | **Medium** Client and server speicific signals are available. Client signals are only available in an interstitial page. |
| Supported reCAPTCHA version | reCAPTCHA score-based and checkbox keys | reCAPTCHA score-based keys | reCAPTCHA challenge-based keys embedded in an interstitial page |

## Notes

- Caveats with CAPTCHA challenges: they require user interaction (more friction, possibly lower conversion); computer vision advances make them less useful to tell humans from bots; paid attackers can solve all challenge types; they are not accessible for all users.
- Only action-tokens are supported for integrating mobile applications with Google Cloud Armor. Several WAF features can be combined in one application (for example a session-token on all pages and redirect suspicious requests to the challenge page; an action-token for checkout).
- reCAPTCHA express is for environments that cannot run the JavaScript API or mobile SDKs (APIs, websites, mobile apps, IoT devices such as TVs and gaming consoles). It is server-side only and lacks client-side signal collection, which typically gives lower detection accuracy.
- Legacy key types are mapped in reconcile-legacy-terminology.md.
- Cloud Armor policies themselves belong to the `gcp-security` skill.
- The comparison tables are the source tables with their links and images removed and the inline note markers written as `Note:`; `speicific` is the source's spelling.
- Snippet taken from https://docs.cloud.google.com/recaptcha/docs/create-key-website (the choose-key-type twin has no code).
- Adapted from the official docs: the source line `--domains=DOMAIN_NAME \` ends with a trailing `\`, which continues the command into the next line; it is removed here.
- Source: https://docs.cloud.google.com/recaptcha/docs/choose-key-type (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [keys.md](./keys.md)
- [create-key-website.md](./create-key-website.md)
- [create-key-mobile.md](./create-key-mobile.md)
- [reconcile-legacy-terminology.md](./reconcile-legacy-terminology.md)
- [compare-tiers.md](./compare-tiers.md)

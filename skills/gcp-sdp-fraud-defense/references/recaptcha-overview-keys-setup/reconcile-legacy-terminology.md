---
source: https://docs.cloud.google.com/recaptcha/docs/reconcile-legacy-terminology
---

# Reconcile legacy reCAPTCHA terminology

Identify a key's version (`v2` or `v3`), map reCAPTCHA Admin console terminology to the Google Cloud console, and retrieve the site key and secret key required by CMS platforms and third-party plugins such as WordPress or Shopify.

## Signature / Usage

Keys managed only in the reCAPTCHA Admin console (https://www.google.com/recaptcha/admin) are reCAPTCHA Classic; keys on the **Google Cloud Fraud Defense** page of the Google Cloud console are Fraud Defense. Both support `v2` and `v3` website keys.

### Create a key that matches a plugin

If you need a new key, create a website key that matches the version required by the plugin (see the table: `Website • score` for `v3`, `Website • checkbox` for `v2 Checkbox`) and add your website domain (for example `example.com`) to the key's **Domain list**. Example website key creation (borrowed from the website key page; `INTEGRATION_TYPE` is one of the `--integration-type` choices, for example `score` or `checkbox`):

Adapted (not in the official docs): removed the trailing `\` after `--domains=DOMAIN_NAME` so the command does not continue into the next line.

```bash
gcloud recaptcha keys create \
        --web \
        --display-name=DISPLAY_NAME  \
        --integration-type=INTEGRATION_TYPE \
        --domains=DOMAIN_NAME
```

### Find the site key and secret key

1. Google Cloud console, **Fraud Defense** page, **Keys** tab.
2. Open the key. The **Key ID** at the top is the **site key**.
3. **Integration** tab, then **Use legacy key** (key configured for legacy use) or **Integrate with a third-party service or plugin**. A dialog shows the **secret key**; alternatively **Edit key** then **Reveal** next to **Secret key**.

## Options / Props

### Terminology map

| CMS or Admin Console terminology | Google Cloud console (**Platform details**) | **Edit key** (**Type** field) | Verification mechanism and CMS compatibility |
|---|---|---|---|
| Score based (v3) | `Website • score` | `Website • Score` | Frictionless, score-based verification. Use for CMS plugins that require **reCAPTCHA v3**. |
| Challenge (v2) | `Website • checkbox` | `Website • Checkbox challenge` | Requires the user to select an "I'm not a robot" checkbox. Use for CMS plugins that require **reCAPTCHA v2 Checkbox**. |
| Invisible (v2) | `Website • invisible` | `Website • Invisible integration` | Analyzes risk in the background and might show a challenge. Use for CMS plugins that require **reCAPTCHA v2 Invisible**. |
| N/A | `Website • policy-based challenge` | `Website • Policy-based challenge` | Triggers challenges based on a configured score threshold. Requires a custom `CreateAssessment` integration. |
| N/A | `iOS` | `iOS app` | iOS mobile key without challenge. |
| N/A | `Android` | `Android app` | Android mobile key without challenge. |

## Notes

- You cannot create new Invisible (v2) keys in the Google Cloud console; create a score-based (`v3`) or checkbox (`v2`) web key instead.
- To view a key's version: **Keys** tab in **Table** view, **Platform details** column (`Website • score` is `v3`, `Website • checkbox` is `v2 Checkbox`); in **Cards** view, **Key details** then **Edit key** and read the **Type** field.
- The secret key is not shown by default because Google Cloud authentication typically uses API keys or IAM roles. Treat the secret as sensitive data; some libraries call it the **private key**.
- Plugin setup: check the key type the CMS or plugin supports, select or create a matching key with your domain (for example `example.com`) in its **Domain list**, then paste the **Key ID** into **Site key** and the secret into **Secret key** (or **Private key**). A `v3` key in a plugin configured for `v2 Checkbox` (or the reverse) causes an `Invalid key type` error. Some plugins offer a **reCAPTCHA Enterprise** mode that asks for a Project ID, Key ID and a restricted Google Cloud API key instead of a legacy secret key.
- For custom integrations that don't use third-party plugins, use the `CreateAssessment` method (client libraries or REST API) instead of the legacy `SiteVerify` method. Some existing systems or third-party plugins still rely on `SiteVerify`, which requires a secret key associated with your reCAPTCHA key (https://docs.cloud.google.com/recaptcha/docs/verify).
- The terminology table is the source table as written.
- Snippet taken from https://docs.cloud.google.com/recaptcha/docs/create-key-website (the reconcile-legacy-terminology twin has no code).
- Adapted from the official docs: the source line `--domains=DOMAIN_NAME \` ends with a trailing `\`, which continues the command into the next line; it is removed here.
- Source: https://docs.cloud.google.com/recaptcha/docs/reconcile-legacy-terminology (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [keys.md](./keys.md)
- [create-key-website.md](./create-key-website.md)
- [manage-keys.md](./manage-keys.md)
- [migration-overview.md](./migration-overview.md)

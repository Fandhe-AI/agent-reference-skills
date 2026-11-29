---
source: https://docs.cloud.google.com/recaptcha/docs/create-key-website
---

# Create reCAPTCHA keys for websites

Create score-based, checkbox or policy-based challenge keys that verify user interactions on web pages. A key represents how reCAPTCHA is configured for a website, including whether to show CAPTCHA challenges.

## Signature / Usage

Prerequisites: prepare the environment, hold `roles/recaptchaenterprise.admin`, and choose the key type. There is no limit on the number of keys per project; create one key per website, and separate keys for staging and production (otherwise test data pollutes the risk analysis).

### gcloud

Use `gcloud recaptcha keys create`. Replace the placeholders:

- `INTEGRATION_TYPE`: type of integration: `score` for score-based keys, `checkbox` for checkbox keys, `policy-based-challenge` for policy-based challenge keys (in the REST body: `SCORE`, `CHECKBOX`, `POLICY_BASED_CHALLENGE`). Checkbox is not recommended because it increases user friction and doesn't significantly improve accuracy.
- `DISPLAY_NAME`: name for the key, typically a site name.
- `DOMAIN_NAME`: domains or subdomains of websites allowed to use the key, as a comma-separated list. A key is unique to the domains and subdomains you specify; if you specify a domain (for example `examplepetstore.com`), you do not need to specify its subdomains. Changes to the domain list can take up to 30 minutes to take effect. To use a key on more than 250 domains, specify `--allow-all-domains` to disable domain verification; Fraud Defense then ignores the domain list and you must check the `tokenProperties.hostname` field in the assessments you create.
- `DEFAULT_SCORE_THRESHOLD`: for policy-based challenge keys, the universal challenge threshold for the key when a custom score threshold is not defined (marked preview in the REST section of the source).
- `ACTION_SCORE_THRESHOLDS`: for policy-based challenge keys, the action and the corresponding threshold score between 0.0 and 1.0, for example `login='{"scoreThreshold": "0.3"}',signup='{"scoreThreshold": "0.1"}'` (marked preview in the REST section). Only the final scores that are computed after any challenges are returned in assessments; the initial score is compared with the threshold.

Adapted (not in the official docs): removed the trailing `\` after `--domains=DOMAIN_NAME` so the command does not continue into the next line.

```bash
gcloud recaptcha keys create \
        --web \
        --display-name=DISPLAY_NAME  \
        --integration-type=INTEGRATION_TYPE \
        --domains=DOMAIN_NAME
```

### REST

`POST https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/keys` with `INTEGRATION_TYPE` set to `SCORE`, `CHECKBOX` or `POLICY_BASED_CHALLENGE`. The source writes the domain placeholder of the REST body as `DOMAINS` (one string per domain).

Adapted (not in the official docs): `allowedDomains` is an array of strings in the v1 API, so the string `"DOMAINS"` is wrapped in an array (`["DOMAINS"]`).

```json
{
  "displayName": "DISPLAY_NAME",
  "webSettings": {
    "allowedDomains": ["DOMAINS"],
    "integrationType": "INTEGRATION_TYPE"
  }
}
```

Save the body as `request.json` and run:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/keys"
```

Response (shape; `DOMAINS` is a placeholder):

```text
{
  "name": "projects/project-id/keys/6Ldqgs0UAAAAAIn4k7YxEB-LwEh5S9-Gv6IIWB8m",
  "displayName": "DISPLAY_NAME",
  "webSettings": {
    "allowAllDomains": false,
    "allowedDomains": [
      DOMAINS
    ],
    "allowAmpTraffic": false,
    "integrationType": "SCORE",
    "challengeSecurityPreference": "CHALLENGE_SECURITY_PREFERENCE_UNSPECIFIED"
  }
}
```

### Console options by key type

In the console (**Google Cloud Fraud Defense** page, **Keys** tab, **Create key**, **Application type** **Web**), keep the **Disable domain verification** toggle turned off and add up to 250 domains in the **Domain list** section. Then, per key type:

- Score-based (the default option in the console): optionally turn on **Allow this key to work with AMP pages** (`amp-recaptcha-input` component). For a non-production environment, **Next Step (optional)**, **Are you creating this key for testing purposes only?**, and the **Set score** slider (0 to 1.0).
- Checkbox: **Next Step (optional)**, turn on **Will you use challenges?**, and select **Challenge security** (**Hard** for the best anti-fraud protection; with **Easy** users are less likely to be prompted with the visual challenge). Testing keys also set the **Set score** slider and **Challenge type**: **Auto** pops up the challenge sometimes, **No CAPTCHA** does not show a challenge, **Unsolvable challenge** shows the images but the challenge is not passed.
- Policy-based challenge: **Next Step (optional)**, turn on **Will you use challenges?**, select **Challenge security** (**Hard** or **Easy**), optionally set a testing score, and select the score threshold for triggering CAPTCHA challenges, which is applicable to all actions.

## Notes

- Disabling domain verification (the console **Disable domain verification** toggle, or `--allow-all-domains`) is a security risk: there are no restrictions on the site, so your key can be accessed and used by anyone.
- After creation keys can be edited or deleted. Deleted keys cannot be recovered, and keys cannot be migrated between Google Cloud projects.
- Legacy secret key: for third-party plugins or CMS (WordPress, Shopify) that do not use the reCAPTCHA Enterprise API, every site key has a legacy secret key. Find it in the console: Fraud Defense, **Keys** tab, click the key, **Integration** tab, **Use legacy key** or **Integrate with a third-party service or plugin**. Do not use the legacy secret key on your frontend; it would be visible to users and attackers. A Classic key must first be migrated to reCAPTCHA on Google Cloud.
- The Admin console flow (https://www.google.com/recaptcha/admin/create) creates **Score based (v3)** or **Challenge (v2)** keys with up to 250 domains and creates a Google Cloud project if you have none.
- Corrected from the official docs: the gcloud example ended with `--domains=DOMAIN_NAME \` (a trailing `\` that continues the command into the next line); it is removed.
- Corrected from the official docs: the REST body had `"allowedDomains": "DOMAINS",` (a string), but `allowedDomains` is `array` of `string` in the Discovery document (`recaptchaenterprise` v1, `GoogleCloudRecaptchaenterpriseV1WebKeySettings`).
- The REST response example is shown as `text` because `DOMAINS` is an unquoted placeholder. The source also shows Windows PowerShell / cmd.exe gcloud variants and a PowerShell `Invoke-WebRequest` request, omitted here.
- Related: key edits live in manage-keys.md; assessments in the backend belong to the Fraud Defense assessment pages.
- Source: https://docs.cloud.google.com/recaptcha/docs/create-key-website (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [choose-key-type.md](./choose-key-type.md)
- [instrument-web-pages.md](./instrument-web-pages.md)
- [manage-keys.md](./manage-keys.md)
- [reconcile-legacy-terminology.md](./reconcile-legacy-terminology.md)

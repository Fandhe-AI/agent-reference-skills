---
source: https://docs.cloud.google.com/recaptcha/docs/implement-waf-ca
---

# Integrate reCAPTCHA with Cloud Armor on websites

How to integrate Google Cloud Fraud Defense (reCAPTCHA) for Cloud Armor on websites: create a WAF-enabled key for each feature you use (action-token, session-token, challenge page), integrate the reCAPTCHA JavaScript or attach the token to a request header, then configure Cloud Armor security policies. If you use more than one feature, you must create a reCAPTCHA key for each of those features (for example an action-token key and a challenge-page key).

## Signature / Usage

### Before you begin

Enable the reCAPTCHA Enterprise API (`recaptchaenterprise.googleapis.com`). Enabling APIs needs the `serviceusage.services.enable` permission (Owner `roles/owner` or Service Usage Admin `roles/serviceusage.serviceUsageAdmin`). Choose one or more WAF features and identify the pages to protect.

### Create an action-token key or a session-token key (gcloud)

Replace `DISPLAY_NAME` (name for the key, typically a site name), `DOMAIN_NAME` (domains or subdomains of websites allowed to use the key; specify multiple domains as a comma-separated list), `INTEGRATION_TYPE` (`score` or `checkbox` for an action-token key, `score` for a session-token key), `WAF_FEATURE` (`action-token` or `session-token`) and `WAF_SERVICE` (`CA` for Cloud Armor).

```bash
gcloud recaptcha keys create \
--web \
--display-name=DISPLAY_NAME  \
--integration-type=INTEGRATION_TYPE \
--domains=DOMAIN_NAME \
--waf-feature=WAF_FEATURE \
--waf-service=WAF_SERVICE
```

### Create a challenge-page key (gcloud)

For a challenge-page key, `INTEGRATION_TYPE` is `invisible`, `WAF_FEATURE` is `challenge-page`, `WAF_SERVICE` is `CA`, and for `DOMAIN_NAME` the source says to specify `--allow-all-domains`.

Adapted (not in the official docs): `--domains=DOMAIN_NAME` is replaced by `--allow-all-domains`, because the source says to specify `--allow-all-domains` for challenge-page keys and the gcloud 593.0.0 help requires exactly one of `--allow-all-domains` and `--domains`.

```bash
gcloud recaptcha keys create \
--web \
--display-name=DISPLAY_NAME  \
--integration-type=INTEGRATION_TYPE \
--allow-all-domains \
--waf-feature=WAF_FEATURE \
--waf-service=WAF_SERVICE
```

### Create a key (REST)

```text
POST https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/keys
```

Adapted (not in the official docs): the official body is not valid JSON (the key is written `'wafSettings': "  {` and there is no comma after the closing brace of `wafSettings`); the key is quoted, the comma is added and the `wafSettings` lines are re-indented. `allowedDomains` is an array in the Discovery document, so `"DOMAINS"` is wrapped in an array.

```json
{
  "displayName": "DISPLAY_NAME",
  "wafSettings": {
    "wafService": "WAF_SERVICE",
    "wafFeature": "WAF_FEATURE"
  },
  "webSettings": {
    "allowedDomains": ["DOMAINS"],
    "integrationType": "INTEGRATION_TYPE"
  }
}
```

In the REST body, use the upper-case enum values of the Discovery document (`recaptchaenterprise.v1.json`), not the gcloud values: `WAF_SERVICE` is `CA`; `WAF_FEATURE` is `ACTION_TOKEN`, `SESSION_TOKEN` or `CHALLENGE_PAGE`; `INTEGRATION_TYPE` is `SCORE`, `CHECKBOX` or `INVISIBLE`. `DOMAINS` is the list of allowed domains.

Save the body as `request.json` and run:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/keys"
```

### Attach an action-token to a request header

Integrate the reCAPTCHA JavaScript with the action-token key (score-based or checkbox integration). After you receive the token from reCAPTCHA, attach it to the predefined request header (`X-Recaptcha-Token`); you can use XHR, Ajax, or the Fetch API:

```text
 X-Recaptcha-Token: value-of-your-action-token
```

Adapted (not in the official docs): the official script opens `<script>` and puts `src="https://www.google.com/recaptcha/enterprise.js?render=ACTION_TOKEN_KEY"></script>` on the next line, so the `src` is script text (a JavaScript syntax error), not an attribute; it is joined into one `<script>` tag with a `src` attribute. The official code also closes `function onError(reason) {` only after the `grecaptcha.enterprise.ready(function () {` block, so the click handler would be set only inside the error callback of the `execute()` call that it triggers; the closing brace is moved to after the `alert` line. Indentation is normalized; the code is otherwise unchanged.

```html
<script src="https://www.google.com/recaptcha/enterprise.js?render=ACTION_TOKEN_KEY"></script>

<script>
  function onSuccess(action_token) {
    const xhr = new XMLHttpRequest();
    xhr.open('GET','YOUR_URL', false);
    // Attach the action-token to the predefined request header
    xhr.setRequestHeader("X-Recaptcha-Token", action_token);
    xhr.send(null);
  }
  function onError(reason) {
    alert('Response promise rejected: ' + reason);
  }
  grecaptcha.enterprise.ready(function () {
    document.getElementById("execute-button").onclick = () => {
      grecaptcha.enterprise.execute('ACTION_TOKEN_KEY', {
      }).then(onSuccess, onError);
    };
  });
</script>
```

### Implement a session-token

Add the session-token key and `waf=session` to the reCAPTCHA JavaScript. The reCAPTCHA JavaScript sets the session-token as a cookie on the end user's browser after calling `execute()`.

```html
<!DOCTYPE html>
<html lang="en">
<head>
 <meta charset="UTF-8">
 <title>reCAPTCHA WAF Session Token</title>
 <script src="https://www.google.com/recaptcha/enterprise.js?render=SESSION_TOKEN_KEY&waf=session"></script>
</head>
<body></body>
</html>
```

Sample session-token cookie:

```text
   recaptcha-ca-t=value-of-your-session-token;domain=domain;expires=expiration_time
```

### Get reCAPTCHA scores

For action-tokens and session-tokens, scores are in the `X-Recaptcha-Wafdata` header; they are also visible in the Google Cloud Armor logs.

```text
X-Recaptcha-Wafdata: waf_service="Google Cloud Armor", action_token;score=0.9, session_token;score=0.8\r\n
```

## Notes

- Source: https://docs.cloud.google.com/recaptcha/docs/implement-waf-ca (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the REST request body writes `'wafSettings': "  {` and has no comma after the closing brace of `wafSettings`, and writes `"allowedDomains": "DOMAINS",` as a string although `allowedDomains` is an array in the Discovery document.
- Corrected from the official docs: the action-token script has `<script>` followed on the next line by `src="https://www.google.com/recaptcha/enterprise.js?render=ACTION_TOKEN_KEY"></script>`, and closes `function onError(reason) {` only after the `grecaptcha.enterprise.ready(function () {` block.
- Adapted from the official docs: the challenge-page command writes `--domains=DOMAIN_NAME \` although the source says to specify `--allow-all-domains` for `DOMAIN_NAME`.
- Source inconsistency: the source's REST placeholder descriptions use the gcloud values (`action-token`, `session-token`, `challenge-page`, `score`, `checkbox`, `invisible`), while its sample responses show `ACTION_TOKEN`, `SESSION_TOKEN`, `CHALLENGE_PAGE`, `SCORE`, `INVISIBLE` and `"wafService": "CA"`; the Discovery document's enum values are the upper-case forms. The request body also uses `DOMAINS` while the placeholder list names `DOMAIN_NAME`.
- Action-tokens are valid for 30 minutes by default, but this can vary depending on the traffic; attach the action-token to the predefined request header before it expires so that Cloud Armor can evaluate the token attributes.
- Session-tokens are valid for 30 minutes by default; if the end user stays on the page where you implemented the session-token, reCAPTCHA refreshes it periodically. The browser attaches and refreshes the cookie as long as the reCAPTCHA JavaScript remains active.
- In the Cloud console, the key's **Feature** option is **Action**, **Session** or **Challenge**. You can add up to a maximum of 250 domains; changes to the domain list can take up to 30 minutes to take effect.
- `DEFAULT_SCORE_THRESHOLD` (for policy-based challenge keys, the universal challenge threshold when a custom score threshold is not defined) and `ACTION_SCORE_THRESHOLDS` (the action and threshold score between 0.0 and 1.0, for example `login='{"scoreThreshold": "0.3"}',signup='{"scoreThreshold": "0.1"}'`) are listed as REST replacements and are in preview. Only the final scores that are computed after any challenges are returned in assessments.
- Domain verification: disabling domain verification (`--allow-all-domains`) is a security risk because there are no restrictions on the site, so the reCAPTCHA key can be accessed and used by anyone. For action-token keys the source says to ensure the **Disable domain verification** toggle is turned off; when you disable domain verification for challenge-page keys, Cloud Armor verifies the domain.
- Install session-tokens on each page that needs to be protected; the source recommends protecting every page with reCAPTCHA and using Cloud Armor rules to enforce access on all pages except the first page that end users browse. To protect a checkout page, install a session-token key on an earlier page such as the home page or product page.
- With a challenge page, reCAPTCHA redirects to an interstitial page where it determines whether to show a CAPTCHA challenge, so challenges might not be visible to all users.
- Do not delete a challenge-page key while it is used in a security policy: if the key is not available when the challenge page is rendered, the page shows an error and users cannot pass the assessment. Disassociate the key from the security policy before deleting it (try deletions in a disposable project first).
- After implementing the features, configure Cloud Armor security policies: for a challenge page, associate the challenge-page key with the security policy and add a rule that redirects a request for reCAPTCHA assessment; for action-tokens or session-tokens, add a rule that evaluates reCAPTCHA tokens. See https://docs.cloud.google.com/recaptcha/docs/token-attr-ca and https://docs.cloud.google.com/armor/docs/configure-bot-management.
- Omitted: Cloud console click-paths, the Windows PowerShell and cmd.exe variants of the gcloud commands, PowerShell requests, the sample REST responses (they contain invalid JSON), and the per-feature repeats of the same gcloud and REST blocks. Distance: Cloud Armor security policies themselves are covered by `gcp-security`.

## Related

- [features-ca.md](./features-ca.md)
- [waf-overview.md](./waf-overview.md)
- gcloud: https://docs.cloud.google.com/sdk/gcloud/reference/recaptcha/keys/create
- REST key resource: https://docs.cloud.google.com/recaptcha/docs/reference/rest/v1/projects.keys#resource:-key
- Token attributes: https://docs.cloud.google.com/recaptcha/docs/token-attr-ca
- Examples: https://docs.cloud.google.com/recaptcha/docs/examples-ca

---
source: https://docs.cloud.google.com/recaptcha/docs/verify
---

# Verify Tokens with Legacy SiteVerify

How to verify a user's reCAPTCHA response token from your backend with the legacy `SiteVerify` endpoint (`https://www.google.com/recaptcha/api/siteverify`). Use it only for a legacy integration or third-party plugin that cannot use `CreateAssessment`; for all new and custom integrations use `CreateAssessment`, which provides granular risk analysis, reason codes and access to advanced Google Cloud Fraud Defense (formerly reCAPTCHA Enterprise) features.

## Signature / Usage

### API response

The endpoint returns a JSON object. For web integrations (score-based v3, checkbox v2, or invisible v2 keys) the shape is the following. It contains `//` comments and `|` alternatives, so it is a schematic and not valid JSON.

```text
{
  "success": true|false,      // whether this request was a valid reCAPTCHA token for your site
  "score": number,            // the score for this request (0.0 - 1.0) for score-based (v3) keys
  "action": string,           // the action name for this request (important to verify)
  "challenge_ts": timestamp,  // timestamp of the challenge load (ISO format yyyy-MM-dd'T'HH:mm:ssZZ)
  "hostname": string,         // the hostname of the site where the reCAPTCHA was solved
  "error-codes": [...]        // optional
}
```

## Options / Props

### API request POST parameters

| POST parameter | Description |
|---|---|
| `secret` | Required. The shared secret key between your site and reCAPTCHA. |
| `response` | Required. The user response token provided by the reCAPTCHA client-side integration on your site. |
| `remoteip` | Optional. The user's IP address. |

### Error codes

| Error code | Description |
|---|---|
| `missing-input-secret` | The `secret` parameter is missing. |
| `invalid-input-secret` | The `secret` parameter is invalid or malformed. |
| `missing-input-response` | The `response` parameter is missing. |
| `invalid-input-response` | The `response` parameter is invalid or malformed. |
| `bad-request` | The request is invalid or malformed. |
| `timeout-or-duplicate` | The response is no longer valid because it expired or was already used. |

## Notes

- Request: `POST` to `https://www.google.com/recaptcha/api/siteverify` (or `https://www.recaptcha.net/recaptcha/api/siteverify` if `www.google.com` isn't accessible).
- Retrieve the user's response token on the frontend from the `g-recaptcha-response` POST parameter when the user submits a form; by calling `grecaptcha.getResponse(opt_widget_id)` after the user completes a reCAPTCHA v2 challenge (it returns the token, or an empty string if the challenge isn't completed; `opt_widget_id` defaults to the first widget created); as a string argument to the callback function named in the `data-callback` attribute or the `callback` parameter of `grecaptcha.render(container, parameters)`; or from the resolved value of the `Promise` returned by `grecaptcha.execute(site_key, {action: action_name})` for score-based (v3) keys.
- Keep the legacy secret key on your backend server and never expose it in client-side code; find it by following https://docs.cloud.google.com/recaptcha/docs/reconcile-legacy-terminology#retrieve-secret-key-in-console.
- Each token is valid for two minutes and can be verified only once to prevent replay attacks; run the verification again for a new token.
- If you specify an `action` on the client, verify that the `action` field in the response matches the expected action on your server. If you disable domain or package name verification in the key settings, you must check the `hostname` or `apk_package_name` field on your server and reject tokens from unexpected sources.
- When a project without an active billing account exceeds the monthly free quota of 10,000 assessments, `SiteVerify` fails open: HTTP `200 OK` with `success: true`, a static `score` of `0.9` and the error message `"Over free quota."` (https://docs.cloud.google.com/recaptcha/quotas#quota_exceeded_behavior).
- Legacy web integrations load `https://www.google.com/recaptcha/api.js` (the `grecaptcha` object instead of `grecaptcha.enterprise`); the legacy methods (`render`, `getResponse`, `execute`, `ready`, `reset`) use the same parameters as the `grecaptcha.enterprise` equivalents. To migrate, see https://docs.cloud.google.com/recaptcha/docs/using-features.
- The source has no code that sends the request; the fence is the response shape from the source (tagged `json` in the source, shown as `text` because it is not valid JSON).
- Source: https://docs.cloud.google.com/recaptcha/docs/verify (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-assessment-website.md](./create-assessment-website.md)
- [interpret-assessment-website.md](./interpret-assessment-website.md)

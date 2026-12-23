---
source: https://docs.cloud.google.com/recaptcha/docs/account-defender
---

# Account defense

Account defense, a feature of Google Cloud Fraud Defense (formerly reCAPTCHA Enterprise), builds a site-specific model of account activity to detect suspicious activity, accounts with similar behaviors, and requests from devices marked as trusted for specific users. It needs a score-based site key, horizontal telemetry on all web pages of your user workflow, reported critical user actions, assessments that carry a stable `accountId`, and annotations that tune the model. An Account Takeover (ATO) risk score with explainability reasons is available with an Enterprise subscription.

## Signature / Usage

### Enable collection of horizontal telemetry data

Load the reCAPTCHA JavaScript with the score-based site key in the background of all web pages that are part of your user workflow.

```text
    <head>
    <script src="https://www.google.com/recaptcha/enterprise.js?render=KEY_ID"></script>
    ....
    </head>
```

### Report critical user actions

Call `grecaptcha.enterprise.execute()` on each critical user action and set the `action` parameter to an action name (see Options / Props).

```html
    <script>
    function onClick(e) {
      e.preventDefault();
      grecaptcha.enterprise.ready(async () => {
        const token = await grecaptcha.enterprise.execute('KEY_ID', {action: 'PHONE_NUMBER_UPDATE'});
      });
    }
    </script>
```

### Assess critical user events

Send the token to `projects.assessments.create` with a stable `accountId` and, optionally, additional `userIds`. Replace `PROJECT_ID`, `TOKEN` (from `grecaptcha.enterprise.execute()`), `KEY_ID`, `ACCOUNT_ID`, `EMAIL_ADDRESS`, `PHONE_NUMBER` and `USERNAME` (the last three are optional).

```text
POST https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/assessments
```

```json
{
  "event": {
    "token": "TOKEN",
    "siteKey": "KEY_ID",
    "userInfo": {
      "accountId": "ACCOUNT_ID",
      "userIds": [
        {
          "email": "EMAIL_ADDRESS"
        },
        {
          "phoneNumber": "PHONE_NUMBER"
        },
        {
          "username": "USERNAME"
        }
      ]
    }
  }
}
```

Save the body as `request.json` and run:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/assessments"
```

### Annotate events to tune the site-specific model

Annotate with `projects.assessments.annotate`. `ASSESSMENT_ID` is the value of the `name` field returned by `projects.assessments.create`. A successful call returns a 2xx status and an empty response.

```text
POST https://recaptchaenterprise.googleapis.com/v1/ASSESSMENT_ID:annotate
```

Adapted (not in the official docs): the official body has unquoted placeholders (`"annotation": ANNOTATION,`, `"reasons": REASONS,`, `"accountId": ACCOUNT_ID`), which is not valid JSON; the placeholders are quoted, and `REASONS` is put in an array because `reasons` is an array in the Discovery document.

```json
{
  "annotation": "ANNOTATION",
  "reasons": ["REASONS"],
  "accountId": "ACCOUNT_ID"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://recaptchaenterprise.googleapis.com/v1/ASSESSMENT_ID:annotate"
```

### Read the ATO risk score

Requires an Enterprise subscription. Send a `CreateAssessment` request that includes `event.userInfo.accountId`; the score and reasons are in `accountDefenderAssessment.accountTakeoverVerdict`. The source shows this fragment of an assessment response (not a complete JSON document, so it is shown as `text`):

```text
  "accountDefenderAssessment": {
    "labels": ["PROFILE_MATCH"],
    "accountTakeoverVerdict": {
      "risk": 0.249,
      "riskReasons": [{"reason": "CLIENT_ACCESSED_MANY_ACCOUNTS"}],
      "trustReasons": [{"reason": "PROFILE_MATCH"}, {"reason": "ACCOUNT_HISTORY_REPUTABLE"}]
    }
  }
```

Act on the score in your backend:

```text
if (assessment.accountDefenderAssessment.accountTakeoverVerdict.risk > YOUR_CHOSEN_THRESHOLD) {
  // Treat as suspicious
  // Implement protective actions
}
```

Estimate the FPR for an intermediate threshold, and the threshold for a target FPR, by linear interpolation:

```text
FPR(T: 0.85) = (FPR(T: 0.8) + FPR(T: 0.9)) / 2 = (0.5% + 0.25%) / 2 = 0.375%
```

```text
Threshold = 0.4 + (0.5 − 0.4) × (8% − 5%) / (8% − 4%)
Threshold = 0.4 + 0.1 × (3 / 4)
Threshold = 0.4 + 0.075 = 0.475
```

## Options / Props

### Action names for `grecaptcha.enterprise.execute()`

Action names need not be confined to this list; add names that describe the user action.

| Action name | User initiated event or user action |
|---|---|
| `LOGIN` | Login to the website. |
| `REGISTRATION` | Registration on the website. |
| `SECURITY_QUESTION_CHANGE` | Request to change the security question. |
| `PASSWORD_RESET` | Request to reset the password. |
| `PHONE_NUMBER_UPDATE` | Request to update the phone number. |
| `EMAIL_UPDATE` | Request to update the email address. |
| `ACCOUNT_UPDATE` | Request to update account related information, such as contact details. |
| `TRIGGER_MFA` | An action that triggers an MFA challenge. |
| `REDEEM_CODE` | Request to redeem code. |
| `LIST_PAYMENT_METHODS` | Fetch the list of payment methods. |

### `accountDefenderAssessment` values

| Value | Description |
|---|---|
| `SUSPICIOUS_LOGIN_ACTIVITY` | The request represents a high risk of credential stuffing or account takeover. |
| `SUSPICIOUS_ACCOUNT_CREATION` | The request represents a high risk of abusive account creation. |
| `PROFILE_MATCH` | The attributes of the user match those seen earlier for this user (a trusted device used before). Returned only when you use MFA or 2FA (Account defense marks profiles trusted after the user passes the challenge) or when you annotate assessments as `LEGITIMATE` or `PASSED_TWO_FACTOR`. |
| `RELATED_ACCOUNTS_NUMBER_HIGH` | The request has a high number of related accounts. It does not necessarily imply that the account is bad but might require further investigation. |

If `accountDefenderAssessment` is empty, Account defense did not have anything to add to the score.

### Annotation labels

| Label | Description | Request example |
|---|---|---|
| `reasons` | Required. Supports your assessments. Provide real-time event details in a few seconds or minutes after the event because they influence real-time detection. Example: `CORRECT_PASSWORD` or `INCORRECT_PASSWORD`; with your own MFA, `INITIATED_TWO_FACTOR`, and `PASSED_TWO_FACTOR` or `FAILED_TWO_FACTOR`. | `{ "reasons": ["INCORRECT_PASSWORD"] }` |
| `annotation` | Optional. Legitimacy of the assessment: `LEGITIMATE` or `FRAUDULENT`. Can be sent at any time or in a batch job; sending it within seconds or minutes of the event is recommended because it influences real-time detection. | `{ "annotation": "LEGITIMATE" }` |
| `accountId` | Optional. Associates an account ID with an event when the assessment was created without one. | `{ "accountId": "ACCOUNT_ID" }` |

### Standard ATO risk score thresholds

| Risk tolerance | Recommended threshold | Maximum false positive rate |
|:---|:---|:---|
| Low | 0.5 | 4% |
| Medium | 0.7 | 1% |
| High | 0.9 | 0.25% |

### ATO explainability reasons

Both risk and trust reasons can appear for any given risk score.

| Reason | Console label | Type | Interpretation |
|:---|:---|:---|:---|
| `PROFILE_MATCH` | Profile match | Trust | The request matches a trusted profile associated with this account. Equivalent to the `AccountDefenderLabel.PROFILE_MATCH` label. |
| `ACCOUNT_HISTORY_REPUTABLE` | Trusted account | Trust | The account's historical activity is reputable; unlikely to have been compromised in the past. |
| `IDENTITY_GLOBAL_ACTIVITY_REPUTABLE` | Global trust | Trust | The identity shows a global pattern of reputable activity based on `userInfo` and associated identifiers. |
| `IDENTITY_HISTORY_REPUTABLE` | Trusted identity | Trust | The identity shows a long-standing history of reputable activity based on `userInfo` and associated identifiers. |
| `CLIENT_HISTORICAL_BOT_ACTIVITY` | Past bot traffic | Risk | The client has been observed sending bot-like traffic to this site in the past; indicates a client known to use bots, even if the current request is made by a human. |
| `ACCOUNT_IN_LARGE_RELATED_GROUP` | Related group | Risk | The account is part of a large group of related accounts (similar traffic patterns and request characteristics), possibly a fraudulent network. |
| `CLIENT_ACCESSED_MANY_ACCOUNTS` | Many accounts | Risk | The client has been observed accessing many accounts on this site. |
| `DISPOSABLE_EMAIL_DOMAIN` | Disposable email | Risk | The email address belongs to a known or suspected provider of temporary, disposable email domains. |

### ATO analytics in the console

Generally available for projects with an Enterprise subscription and Account defense enabled: **Key details** > **Accounts** tab > **Account takeover (ATO) analytics**, for the selected time range.

| Chart | Content |
|---|---|
| Risk distribution | Pie chart of all assessments with an ATO risk score (including those not categorized as Risky or Safe in the Account defense summary): high risk 0.9 to 1.0 (inclusive), medium risk 0.5 up to 0.9 (exclusive), low risk 0.0 up to 0.5 (exclusive) |
| Top reasons | Up to 10 of the most frequent risk and trust explainability reasons, shown by console label; point to a bar to see the API enum name and assessment count |

The data can take up to 24 hours to appear.

## Notes

- Source: https://docs.cloud.google.com/recaptcha/docs/account-defender (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/recaptcha/docs/account-defender (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; the identity trust reasons)
- Source: https://docs.cloud.google.com/recaptcha/docs/key-details-dashboards (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; the ATO analytics section)
- Source: https://docs.cloud.google.com/recaptcha/docs/release-notes (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; ATO analytics GA on December 16, 2026)
- Prerequisites: prepare your environment for Google Cloud Fraud Defense and create a score-based site key. The API stays `recaptchaenterprise.googleapis.com`, gcloud `recaptcha`, IAM `roles/recaptchaenterprise.*`.
- For critical user events, create an assessment to assess the results of the `grecaptcha.enterprise.execute()` call; the assessment provides the risk verdict (`accountDefenderAssessment`) and the assessment ID (`name`) that you use when annotating. Act on the ATO risk score with a check in your backend.
- Use the ATO risk score as an alternative to the `SUSPICIOUS_LOGIN_ACTIVITY` label; do not use both to trigger enforcement on the same assessment. Evaluate the score with a threshold on your own traffic before enforcement; performance can vary.
- If you already send the legacy `hashedAccountId` parameter you can keep doing so; new integrations should use `accountId` because `hashedAccountId` is deprecated.
- Corrected from the official docs: the annotate request body writes `"annotation": ANNOTATION,`, `"reasons": REASONS,` and `"accountId": ACCOUNT_ID` with unquoted placeholders; `reasons` is an array in the Discovery document (`projects.assessments.annotate`).
- Source inconsistency: the annotation labels table marks `reasons` as Required, while the placeholder list of the annotate request marks `REASONS` (and `ANNOTATION`, `ACCOUNT_ID`) as Optional. Both are copied as written.
- Account identifier: use a stable username, email address or phone number as `accountId` when every account can be uniquely associated with one (cross-site identifiers let Fraud Defense use cross-site models and abuse patterns), or an internal user ID uniquely associated with each account. Otherwise make any stable identifier opaque: encryption (recommended) with a deterministic method that produces a stable ciphertext (no mapping table needed; decrypt the opaque identifiers that Fraud Defense returns), or hashing with SHA256-HMAC and a custom salt of your choice (hashes are one-way, so keep a mapping between the hashes and your user identifiers).
- Additional, potentially non-stable identifiers go in `userIds`: for example the login handle of a login request, the email address or phone number verified for an MFA request, or those provided during an account update or registration request.
- Source inconsistency: the interpolation example uses `FPR(T: 0.8)` = 0.5%, `0.4` and `8%`, which do not appear in the standard thresholds table (0.5 / 0.7 / 0.9). Both are copied as written.
- The `PowerShell` variants, the sample JSON responses (the source shows trailing commas and an unquoted `labels:`), and the Java code samples (`AccountDefenderAssessment`, `AnnotateAccountDefenderAssessment`) are omitted. The ATO risk score response fragment is tagged `json` in the source but is not a complete JSON document, so it is shown in a `text` fence.

## Related

- [check-passwords.md](./check-passwords.md)
- [waf-overview.md](./waf-overview.md)
- Related accounts query APIs: https://docs.cloud.google.com/recaptcha/docs/account-query-apis
- REST: https://docs.cloud.google.com/recaptcha/docs/reference/rest/v1/projects.assessments/create

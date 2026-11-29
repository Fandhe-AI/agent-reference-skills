---
source: https://docs.cloud.google.com/recaptcha/docs/migration-v1
---

# Migrate from v1beta1 to v1 of the reCAPTCHA Enterprise API

Steps to move assessment and annotation calls from the `v1beta1` endpoint to `v1`, including the changed assessment response shape.

## Signature / Usage

### 1. Replace the create-assessment URL

Replace `https://recaptchaenterprise.googleapis.com/v1beta1/projects/PROJECT_ID/assessments?key=API_KEY` with `https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/assessments?key=API_KEY`. You can use the same API key.

### 2. Assessment response: `v1`

In `v1`, `reasons` and `score` are encapsulated in `riskAnalysis`:

```text
{
"event":{
  "expectedAction":"EXPECTED_ACTION",
  "hashedAccountId":"ACCOUNT_ID",
  "siteKey":"KEY_ID",
  "token":"TOKEN",
  "userAgent":"(USER-PROVIDED STRING)",
  "userIpAddress":"USER_PROVIDED_IP_ADDRESS"
},
"name":"ASSESSMENT_ID",
 "riskAnalysis":{
  "reasons":[],
  "score":"SCORE
},
"tokenProperties":{
  "action":"USER_INTERACTION",
  "createTime":"TIMESTAMP",
  "hostname":"HOSTNAME",
  "invalidReason":"(ENUM)",
  "valid":(BOOLEAN)
}
}
```

### Assessment response: `v1beta1`

```text
{
"event":{
  "expectedAction":"EXPECTED_ACTION",
  "hashedAccountId":"ACCOUNT_ID",
  "siteKey":"KEY_ID",
  "token":"TOKEN",
  "userAgent":"(USER-PROVIDED STRING)",
  "userIpAddress":"USER_PROVIDED_IP_ADDRESS"
},
"name":"ASSESSMENT_ID",
"reasons":[],
"score":"SCORE",

"tokenProperties":{
  "action":"USER_INTERACTION",
  "createTime":"TIMESTAMP",
  "hostname":"HOSTNAME",
  "invalidReason":"(ENUM)",
  "valid":(BOOLEAN)
}
}
```

### 3. Read `reasons` and `score` (Python, `v1`)

```text
.....
.....
# Get the risk score and the reason(s)
for reason in response.risk_analysis.reasons:
    print(reason)
print(
    "The reCAPTCHA score for this token is: "
    + str(response.risk_analysis.score)
)
....
....
```

With `v1beta1` the same fields were read as `response.reasons` and `response.score`:

```text
.....
.....
# Get the risk score and the reason(s)
for reason in response.reasons:
    print(reason)
print(
    "The reCAPTCHA score for this token is: "
    + str(response.score)
)
....
....
```

### 4. Replace the annotate URL

Change the API version of the annotate URL from `v1beta1` to `v1`. The `v1` URL is `https://recaptchaenterprise.googleapis.com/v1/ASSESSMENT_ID:annotate`, where `ASSESSMENT_ID` is the value of the `name` field returned by `create` (`projects/PROJECT_ID/assessments/...`), as in the response samples above.

## Notes

- Deprecated: "The `v1beta1` endpoint was deprecated on August 31, 2025." (a caution in the source). The source then asks you to "migrate to the `v1` version of the reCAPTCHA Enterprise API as soon as possible" to avoid service disruption (https://docs.cloud.google.com/recaptcha/docs/migration-v1, retrieved 2026-11-28).
- Deprecated: "Starting June 2026, the `v1beta1` endpoint will be progressively shut down." and "During this phased shutdown, requests made to the `v1beta1` endpoint from unmigrated services will begin to return errors." (https://docs.cloud.google.com/recaptcha/docs/migration-v1, retrieved 2026-11-28)
- Corrected from the official docs: the source writes the annotate URLs as `https://recaptchaenterprise.googleapis.com/v1beta1/projects/PROJECT_ID/assessments}:annotate` and `https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/assessments}:annotate`, with a stray `}` and no assessment ID; the `v1` URL above uses the `v1/ASSESSMENT_ID:annotate` form of https://docs.cloud.google.com/recaptcha/docs/annotate-assessment (retrieved 2026-11-28), where `ASSESSMENT_ID` is the value of the `name` field. In the Discovery document (`recaptchaenterprise` v1) `projects.assessments.annotate` is `POST v1/{+name}:annotate` with `name` in the format `projects/{project}/assessments/{assessment}` (flat path `v1/projects/{projectsId}/assessments/{assessmentsId}:annotate`). The `v1` response sample in the source has an unterminated `"score":"SCORE` string and unquoted `(BOOLEAN)`, so the samples are shown as `text`; the Python snippets contain `.....` elisions and are also `text`.
- The create-assessment URLs pass an API key in the `key` query parameter, as the source writes them; API keys should be restricted.
- Step 5 of the source: if you are logging your `create` and `annotate` API calls with audit logging, platform logging is recommended (https://docs.cloud.google.com/recaptcha/docs/platform-logging, available for `v1` only).
- Source: https://docs.cloud.google.com/recaptcha/docs/migration-v1 (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [migration-overview.md](./migration-overview.md)
- [overview.md](./overview.md)

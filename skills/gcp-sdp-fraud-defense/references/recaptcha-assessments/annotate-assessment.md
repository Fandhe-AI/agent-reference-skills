---
source: https://docs.cloud.google.com/recaptcha/docs/annotate-assessment
---

# Annotate Assessments

Send assessment IDs back to Google, labeled `LEGITIMATE` or `FRAUDULENT`, to confirm or correct Google Cloud Fraud Defense (formerly reCAPTCHA Enterprise) assessments. This lets Fraud Defense tune your site-specific model and improve performance for your site over time. Annotate true positives and true negatives as well as potential assessment errors.

## Signature / Usage

### Retrieve the assessment ID

For web and mobile integrations, take it from the `name` field of the create-assessment response:

```json
{
"tokenProperties": {
  "valid": true,
  "hostname": "www.google.com",
  "action": "homepage",
  "createTime": "2019-03-28T12:24:17.894Z"
},
"riskAnalysis": {
  "score": 0.1,
  "reasons": ["AUTOMATION"]
},
"event": {
  "token": "RESPONSE_TOKEN",
  "siteKey": "KEY_ID"
},
"name": "ASSESSMENT_ID"
}
```

For WAF integrations, the assessment ID is the 16-character alphanumeric string at the end of the reCAPTCHA token after `:U=`. For example, for the token `.................U=6ZZZZe73fZZZZZZ0` the assessment ID is `6ZZZZe73fZZZZZZ0`.

### Annotate with the gcloud CLI (REST)

Use `projects.assessments.annotate` on the `v1` endpoint. Replace `ASSESSMENT_ID` (value of the `name` field returned from the `projects.assessments.create` call), `ANNOTATION_LABEL` (`LEGITIMATE` or `FRAUDULENT`) and `ANNOTATION_REASON` (the context for the annotation; see the `reasons` values in the `projects.assessments.annotate` REST reference).

```text
POST https://recaptchaenterprise.googleapis.com/v1/ASSESSMENT_ID:annotate
```

Adapted (not in the official docs): added the missing comma after `"annotation": "ANNOTATION_LABEL"` and put `"ANNOTATION_REASON"` in an array, because the Discovery document defines `reasons` as an array. The source shows the same body for the gcloud CLI and the API key requests; it is shown once.

```json
{
  "annotation": "ANNOTATION_LABEL",
  "reasons": ["ANNOTATION_REASON"]
}
```

Save the request body in `request.json` and run:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://recaptchaenterprise.googleapis.com/v1/ASSESSMENT_ID:annotate"
```

A successful call returns a 2xx status code and an empty response.

### Annotate with an API key

Use the same `request.json` body and the same `ASSESSMENT_ID` (value of the `name` field returned from the `projects.assessments.create` call). Create an API key to authenticate with the API, and restrict the key.

Adapted (not in the official docs): the URL starts with `v1/ASSESSMENT_ID`, because `ASSESSMENT_ID` is the whole `name` value (`projects/PROJECT_ID/assessments/...`).

```text
POST https://recaptchaenterprise.googleapis.com/v1/ASSESSMENT_ID:annotate?key=API_KEY
```

Adapted (not in the official docs): the URL starts with `v1/ASSESSMENT_ID`, because `ASSESSMENT_ID` is the whole `name` value (`projects/PROJECT_ID/assessments/...`).

```bash
curl -X POST \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://recaptchaenterprise.googleapis.com/v1/ASSESSMENT_ID:annotate?key=API_KEY"
```

## Options / Props

### Annotation labels

| Label | Description | Request example |
|---|---|---|
| `reasons` | Optional. Real-time event details; send within a few seconds or minutes of the event because they influence real-time detection. Example: `CORRECT_PASSWORD` or `INCORRECT_PASSWORD` for account takeover detection; with your own MFA, `INITIATED_TWO_FACTOR`, and `PASSED_TWO_FACTOR` or `FAILED_TWO_FACTOR`. | `{ "reasons": ["INCORRECT_PASSWORD"] }` |
| `annotation` | Optional. Legitimacy of the assessment: `LEGITIMATE` or `FRAUDULENT`. Can be sent at any time or in a batch job, but sending within a few seconds or minutes of the event is recommended because it influences real-time detection. | `{ "annotation": "LEGITIMATE" }` |

## Notes

- Required IAM role: reCAPTCHA Enterprise Agent (`roles/recaptchaenterprise.agent`). Complete assessment creation first: website, mobile application, or WAF integration setup.
- Corrected from the official docs: both request bodies write `"annotation": "ANNOTATION_LABEL"` without a trailing comma, followed by `"reasons": "ANNOTATION_REASON"` as a string. See https://docs.cloud.google.com/recaptcha/docs/reference/rest/v1/projects.assessments/annotate for the `reasons` values.
- Annotate true positives and true negatives in addition to potential assessment errors. Example signals from the source: credit card chargebacks or other concrete evidence of fraud indicate that an earlier financial transaction was fraudulent; a new account that sends messages flagged as spam by other users might indicate that the account creation was fraudulent; a support case filed if a user has difficulty logging in might indicate that the login attempt is legitimate; a purchase or booking on a site that uses Fraud Defense to defend against scraping might indicate that the user is legitimate.
- Corrected from the official docs: the API-key request writes the URL as `https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/assessments/ASSESSMENT_ID:annotate?key=API_KEY`, while the source defines `ASSESSMENT_ID` for that request as the "Value of the `name` field returned from the `projects.assessments.create` call". In the Discovery document `recaptchaenterprise.v1.json`, `Assessment.name` is "The resource name for the Assessment in the format `projects/{project}/assessments/{assessment}`" and `projects.assessments.annotate` is `POST v1/{+name}:annotate`, so substituting that value after `assessments/` repeats the project path. The API-key URL above uses `v1/ASSESSMENT_ID:annotate?key=API_KEY`, the same form as the gcloud CLI URL.
- If you are using the `v1beta1` API, the source recommends `v1`, because new features like Account defense are available only on `v1`.
- The source also shows PowerShell variants.
- Source: https://docs.cloud.google.com/recaptcha/docs/annotate-assessment (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-assessment-website.md](./create-assessment-website.md)
- [interpret-assessment-website.md](./interpret-assessment-website.md)
- [additional-signals.md](./additional-signals.md)

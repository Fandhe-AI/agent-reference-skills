---
source: https://docs.cloud.google.com/recaptcha/docs/interpret-assessment-website
---

# Interpret an Assessment for a Website

How to read the assessment JSON returned after your backend submits a response token: validity, action match, score (0.0 to 1.0, higher means lower risk), reason codes and challenge result. reCAPTCHA (part of Google Cloud Fraud Defense, formerly reCAPTCHA Enterprise) returns a score for each request regardless of key type.

## Signature / Usage

### Assessment response shape

Placeholders such as `SCORE`, `(ENUM)` and `(BOOLEAN)` are not valid JSON; this is a schematic copied from the source.

```text
{
 "event":{
   "expectedAction":"EXPECTED_ACTION",
    "userInfo":{
      "accountId":"ACCOUNT_ID"
    },
    "siteKey":"KEY_ID",
    "token":"TOKEN",
    "userAgent":"(USER-PROVIDED STRING)",
    "userIpAddress":"USER_PROVIDED_IP_ADDRESS"
 },
 "name":"ASSESSMENT_ID",
 "riskAnalysis":{
   "reasons":[],
   "extendedVerdictReasons":[],
   "score":"SCORE",
   "challenge":"PASSED"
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

### Verify actions

`action` (set in `execute()`) must match `expectedAction` (set when creating the assessment). For example, a `login` action should be returned on your login page. A mismatch indicates an attacker is attempting to falsify actions; add verification or block the interaction.

## Options / Props

### Reason codes

| Reason code | Description |
|---|---|
| AUTOMATION | The interaction matches the behavior of an automated agent. |
| UNEXPECTED_ENVIRONMENT | The event originated from an illegitimate environment. |
| TOO_MUCH_TRAFFIC | Traffic volume from the event source is higher than normal. |
| UNEXPECTED_USAGE_PATTERNS | The interaction with your site was significantly different from expected patterns. |
| LOW_CONFIDENCE_SCORE | Too little traffic was received from this site to generate quality risk analysis. |

### Detected bots (`riskAnalysis.detectedBots`)

`riskAnalysis.detectedBots[]` lists the bots detected in the event, ordered from highest to lowest trust and confidence in the bot's identity. It is empty when no bots are detected and typically contains at most one entry unless multiple bot signatures match. Each entry can have `name` (kebab-case identifier), `botType` (`AI_AGENT`, `CONTENT_SCRAPER`, `SEARCH_INDEXER`) and `verificationInfo.verificationLevel`:

| Verification level | Description |
|---|---|
| `VERIFIED` | Bot identity has been verified by reCAPTCHA. |
| `SELF_IDENTIFIED` | Bot has self-identified, but its identity has not been verified by reCAPTCHA. |
| `UNDECLARED` | Bot has not declared its identity, but reCAPTCHA identified it with high confidence based on technical signatures. |
| `SUSPECTED` | Bot identity is suspected based on heuristic signals, but not verified by reCAPTCHA. |

`riskAnalysis.verifiedBots[]` lists only bots with verified identities.

### Example actions by use case

| Use case | Action |
|---|---|
| homepage | See a cohesive view of your traffic on the admin console while filtering scrapers. |
| login | With low scores, require MFA or email verification to prevent credential stuffing attacks. |
| social | Limit unanswered friend requests from abusive users and send risky comments to moderation. |
| e-commerce | Put your real sales ahead of bots and identify risky transactions. |

## Notes

- The assessment response shape above is copied from this page's source, which doesn't show `detectedBots`. `UNDECLARED` and `SUSPECTED` detections might evolve as bot signatures change. Handle bot names, bot types and verification levels that aren't listed here.
- Parameters to interpret: `valid` (whether the user response token is valid; when `valid = false` the reason is in `invalidReason`, and `valid = false` can also indicate that a user failed to solve a challenge or a `siteKey` mismatch), `invalidReason`, `action` (the user interaction that triggered verification), `expectedAction` (the action you specified when creating the assessment), `score` (the level of risk; a higher score indicates lower risk), `reasons` (additional information about how reCAPTCHA interpreted the interaction), `challenge` (the response to the challenge for policy-based challenge keys: `PASSED`, `FAILED`, or `NOCAPTCHA`), and `extendedVerdictReasons` (advanced reasons contributing to the risk analysis verdict).
- Score levels: reCAPTCHA has 11 levels for scores from 0.0 to 1.0 (1.0 = low risk, very likely legitimate; 0.0 = high risk, might be fraudulent). Only 0.1, 0.3, 0.7, and 0.9 are available before triggering an automatic security review by adding a billing account to your project. The SMS defense risk score works inversely: 0.0 shows low confidence of SMS toll fraud occurring, 1.0 shows high confidence.
- Reason codes and `extendedVerdictReasons` are available after triggering an automatic security review by adding a billing account to the project. Assessments from projects with an Enterprise subscription also receive Advanced reason codes (contact your account representative or Google Cloud sales for the full list).
- Scores in a staging environment and within 7 days of implementation might differ from long-term production scores; with score-based keys you can first run without taking action and decide thresholds from the traffic.
- Take actions in the background instead of blocking traffic.
- Use a non-strict JSON parsing mode; the reCAPTCHA client libraries handle additional fields.
- Source inconsistency: the create-assessment page's note (https://docs.cloud.google.com/recaptcha/docs/create-assessment-website) writes the reason as `LOW_CONFIDENCE`, while this page's table writes `LOW_CONFIDENCE_SCORE`; both are copied as the sources write them.
- For the legacy `siteverify` response see https://docs.cloud.google.com/recaptcha/docs/verify.
- Source: https://docs.cloud.google.com/recaptcha/docs/interpret-assessment-website (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/recaptcha/docs/reference/rest/v1/projects.assessments (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; `detectedBots`, `verifiedBots`, `Bot` and `VerificationLevel`)
- Source: https://docs.cloud.google.com/release-notes#December_16_2026 (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; the December 16, 2026 `detectedBots` entry)

## Related

- [create-assessment-website.md](./create-assessment-website.md)
- [annotate-assessment.md](./annotate-assessment.md)
- [verify.md](./verify.md)

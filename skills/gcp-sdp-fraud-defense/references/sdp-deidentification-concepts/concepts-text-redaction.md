---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-text-redaction
---

# Text classification and automatic text redaction

Sensitive Data Protection can classify free-form text, returning a list of findings (infoType, likelihood, offset), or automatically redact it, returning the text with sensitive matches removed.

## Signature / Usage

### Text classification input

```text
Please update my records with the following information:
Email address: foo@example.com

National Provider Identifier: 1245319599

Driver's license: AC333991
```

### Automatic redaction input

```text
Please update my records with the following information:
Email address: foo@example.com

National Provider Identifier: 1245319599

Driver's license: AC333991
```

### Automatic redaction output with the placeholder "\*\*\*"

```text
Please update my records with the following information:
Email address: ***

National Provider Identifier: ***

Driver's license: ***
```

## Options / Props

### Example classification output

| `InfoType` | `Likelihood` | `Offset` |
|---|---|---|
| `US_HEALTHCARE_NPI` | `VERY_LIKELY` | `122` |
| `EMAIL_ADDRESS` | `LIKELY` | `72` |
| `US_DRIVERS_LICENSE_NUMBER` | `LIKELY` | `155` |
| `CANADA_BC_PHN` | `VERY_UNLIKELY` | `122` |
| `UK_TAXPAYER_REFERENCE` | `VERY_UNLIKELY` | `122` |
| `CANADA_PASSPORT` | `VERY_UNLIKELY` | `155` |

## Notes

- Classification output: a list of findings organized into `InfoType`, `Likelihood` and `Offset` (where in the string the potential `InfoType` was found).
- Common use cases listed in the source: sanitize user input before database persistence (redact PII such as Social Security numbers, credit card numbers or driver's licenses from free-form text before writing records); sanitize customer service transcripts and logs (strip identifying personal information from chat histories, support tickets and email threads); identify sensitive entities for downstream tagging (classify text to extract infoTypes and likelihood ratings to route or flag high-risk messages); mask confidential data in generative AI prompts (redact proprietary or regulated information from user prompts before sending content to public or third-party LLMs).
- The blocks show text input and output only; the source has no request code on this page. See Redacting Sensitive Data From Text Content (https://docs.cloud.google.com/sensitive-data-protection/docs/redacting-sensitive-data) and De-identifying sensitive data in text content (https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-sensitive-data) for requests; the latter also covers masking, token replacement and encrypting with a random or pre-determined key.
- The sample personal data (email, NPI, driver's license) is example data exactly as in the source.
- Source inconsistency: the offsets in the table are copied from the source and don't all match the input as shown. Counting zero-based characters in the input above, `foo@example.com` starts at 72 (as in the table), but `1245319599` starts at 119 (the table has 122) and `AC333991` at 149 (the table has 155). In API responses the position is `location.byteRange` (zero-based byte offsets) and `location.codepointRange` (Unicode character offsets), each with an inclusive `start` and an exclusive `end` (`GooglePrivacyDlpV2Range` in the DLP v2 Discovery document `dlp.v2.json`).
- Name: Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-text-redaction (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [concepts-de-identification.md](./concepts-de-identification.md)
- [concepts-image-redaction.md](./concepts-image-redaction.md)
- [pseudonymization.md](./pseudonymization.md)

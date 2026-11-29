---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-de-identification
---

# InfoTypes and infoType detectors

Sensitive Data Protection (formerly Cloud Data Loss Prevention / Cloud DLP) uses information types (infoTypes) to define what it scans for. Each infoType has a corresponding detector that is used in scan configurations to decide what to inspect for and how to transform findings. This page covers when to use de-identification, how to specify infoType detectors, and the built-in and custom detector kinds.

## Signature / Usage

### Specify an infoType detector in a scan request

The `PHONE_NUMBER` detector is specified in `inspectConfig`, which instructs Sensitive Data Protection to scan the given string for a phone number.

```text
POST https://dlp.googleapis.com/v2/projects/[PROJECT_ID]/content:inspect?key={YOUR_API_KEY}
```

Adapted (not in the official docs): `infoTypes` is a repeated field, so the single object `{"name":"PHONE_NUMBER"}` is written as a one-element array.

```json
{
  "item":{
    "value":"My phone number is (415) 555-0890"
  },
  "inspectConfig":{
    "includeQuote":true,
    "minLikelihood":"POSSIBLE",
    "infoTypes":[
      {
        "name":"PHONE_NUMBER"
      }
    ]
  }
}
```

The preceding request returns the following:

```json
{
  "result":{
    "findings":[
      {
        "quote":"(415) 555-0890",
        "infoType":{
          "name":"PHONE_NUMBER"
        },
        "likelihood":"VERY_LIKELY",
        "location":{
          "byteRange":{
            "start":"19",
            "end":"33"
          },
          "codepointRange":{
            "start":"19",
            "end":"33"
          }
        },
        "createTime":"2018-10-29T23:46:34.535Z"
      }
    ]
  }
}
```

### Regular expression custom detector

A regex custom infoType detector for medical record numbers in the form `###-#-#####` could use this pattern:

```text
[1-9]{3}-[1-9]{1}-[1-9]{5}
```

It would match items like this:

```text
123-4-56789
```

## Notes

- Kinds of infoType detectors: built-in infoType detectors cover country- or region-specific sensitive data types (for example `FRANCE_NIR`, `UK_DRIVERS_LICENSE_NUMBER`, `US_SOCIAL_SECURITY_NUMBER`) and globally applicable data types (`PERSON_NAME`, `PHONE_NUMBER`, `EMAIL_ADDRESS`, `CREDIT_CARD_NUMBER`), detected with pattern matching, checksums, machine learning, context analysis and other techniques; the list is always being updated. Custom infoType detectors come in three kinds: regular custom dictionary detectors (simple word lists of up to several tens of thousands of words or phrases, preferred if the list won't change significantly; a regular custom dictionary can act as its own unique detector); stored custom dictionary detectors (generated from large lists, up to tens of millions of words or phrases, stored as a text file in Cloud Storage or a column in a BigQuery table, for lists that change frequently; the generated dictionary files are stored in Cloud Storage, are a copy of the source phrase data plus bloom filters, and can't be edited directly); and regular expression (regex) detectors, which match a regex pattern and can assign a likelihood to each match.
- Common use cases for de-identification listed in the source: share data with external analytics partners (tokenize or pseudonymize direct identifiers such as names, national IDs and account numbers); stage production datasets into non-production environments (mask or generalize sensitive customer attributes before replicating into development, testing or training environments); comply with regulatory privacy mandates (obfuscate PII and PHI across BigQuery and Cloud Storage to meet standards like GDPR and HIPAA); sanitize sensitive fields in streaming event pipelines (transform records in real time as events flow through Pub/Sub); maintain referential integrity across relational datasets (deterministic cryptographic transformations for secure joins and cross-table analytics).
- Always specify infoTypes in your scan configuration. If you don't specify any infoTypes, Sensitive Data Protection uses a default infoTypes list; scanning for default infoTypes can be prohibitively time-consuming or expensive depending on the amount of content.
- Built-in infoType detectors are not a perfectly accurate detection method and can't guarantee compliance with regulatory requirements. You must decide what data is sensitive and how to best protect it; test your settings to make sure that your configuration meets your requirements.
- A complete list of built-in detectors is in the InfoType detector reference (https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference) and from the `infoTypes.list` method (https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/infoTypes/list).
- A regex custom detector can be given a likelihood: if a custom regex is common enough to match random sequences, you would not want every match labeled `VERY_LIKELY`, which would erode confidence and could cause the wrong information to be de-identified.
- In the response, `byteRange` ("Zero-based byte offsets") and `codepointRange` ("Unicode character offsets") are half-open ranges: `start` is inclusive and `end` is exclusive (`GooglePrivacyDlpV2Range`, "Generic half-open interval [start, end)", in the DLP v2 Discovery document `dlp.v2.json`), so 19 to 33 covers the 14 characters of `(415) 555-0890`. `byteRange` is omitted if the content is an image (`GooglePrivacyDlpV2Location`).
- The source's pattern uses `[1-9]`, which does not include `0`: it matches `123-4-56789` but not a number with a zero such as `120-4-56789`. A character class of all digits is `[0-9]`.
- Inspection rules can refine scan results (https://docs.cloud.google.com/sensitive-data-protection/docs/creating-custom-infotypes-rules).
- The example request puts an API key in the URL query as the source writes it; restrict the key to the DLP API.
- Corrected from the official docs: the request body in the source writes `"infoTypes":{` followed by `"name":"PHONE_NUMBER"` and `}` (a single object); `infoTypes` is `"type": "array"` in the DLP v2 Discovery document (`GooglePrivacyDlpV2InspectConfig`), so the object is wrapped in `[` and `]`. The source shows the POST line and the body in one indented block; here the POST line is in a `text` fence and the body in a `json` fence.
- The official page at this URL (HTML title "De-identification", re-fetched 2026-11-28) has a "When to use de-identification" section and otherwise covers infoTypes and infoType detectors (kinds of detectors, built-in and custom detectors), topics that the infoTypes concept page also covers: [concepts-infotypes.md](../sdp-overview-infotypes/concepts-infotypes.md).
- Name: Sensitive Data Protection was formerly Cloud Data Loss Prevention; the API stays `dlp.googleapis.com` and IAM roles stay `roles/dlp.*`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-de-identification (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [pseudonymization.md](./pseudonymization.md)
- [concepts-text-redaction.md](./concepts-text-redaction.md)
- [concepts-image-redaction.md](./concepts-image-redaction.md)

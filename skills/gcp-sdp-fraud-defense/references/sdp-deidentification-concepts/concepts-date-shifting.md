---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-date-shifting
---

# Date shifting

Date shifting randomly shifts a set of dates while preserving the sequence and duration of a period of time. Shifting is usually done in the context of an individual or entity, so each individual's dates are shifted by an amount unique to that individual. It addresses the loss of utility that generalization (bucketing) of dates can cause.

## Signature / Usage

Configuration for the `content.deidentify` method (https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.content/deidentify). The source calls this a JSON object, but the block is protobuf text format.

Adapted (not in the official docs): `entity_field_id` is replaced with `context`, because `DateShiftConfig` in the DLP v2 Discovery document has no `entity_field_id` field and sets the entity field with `context`.

```text
deidentify_config {
  record_transformations {
    field_transformations {
      fields {
        name: "date"
      }
      primitive_transformation {
        date_shift_config {
          upper_bound_days: 100
          lower_bound_days: -100
          context {
            name: "user_id"
          }
          crypto_key {
            unwrapped {
              key: "123456789012345678901234567890ab"
            }
          }
        }
      }
    }
  }
}
```

## Options / Props

### Example data

| user_id | date | action |
|---|---|---|
| 1 | 2009-06-09 | run |
| 1 | 2009-06-03 | walk |
| 1 | 2009-05-23 | crawl |
| 2 | 2010-11-03 | crawl |
| 2 | 2010-11-22 | walk |
| ... | ... | ... |

### Generalized by year

| user_id | date_year | action |
|---|---|---|
| 1 | 2009 | run |
| 1 | 2009 | walk |
| 1 | 2009 | crawl |
| 2 | 2010 | crawl |
| 2 | 2010 | walk |
| ... | ... | ... |

### Date shifted

| user_id | date | action |
|---|---|---|
| 1 | 2009-07-17 | run |
| 1 | 2009-07-11 | walk |
| 1 | 2009-06-30 | crawl |
| 2 | 2011-01-26 | crawl |
| 2 | 2011-02-14 | walk |
| ... | ... | ... |

## Notes

- Generalizing the dates by year loses the chronological sequence of events for each user; with date shifting the dates are different but the sequence and duration are preserved, and the magnitude of the shift differs between `user_id`s 1 and 2.
- Fields: `upper_bound_days` and `lower_bound_days` set the upper and lower bounds of the shift; the context or scope that the shift applies to is the `"user_id"` field; the `crypto_key` is used as in pseudonymization and keeps integrity of the date shifts across multiple requests or data runs.
- Corrected from the official docs: the source block writes `entity_field_id {` inside `date_shift_config`; `GooglePrivacyDlpV2DateShiftConfig` in the DLP v2 Discovery document has only `context`, `cryptoKey`, `lowerBoundDays` and `upperBoundDays`; there `context` is the field that holds the context (an entity ID, for example) and must be set together with `cryptoKey`.
- Bounds in `GooglePrivacyDlpV2DateShiftConfig` (DLP v2 Discovery document `dlp.v2.json`): `upperBoundDays` and `lowerBoundDays` are both required; the actual shift is selected at random within the range, with inclusive ends; a negative value shifts to earlier in time; and a bound must not be more than 365250 days (1000 years) in either direction. With `context` and `cryptoKey` set, the shift is the same for the same context and key, and `cryptoKey` "Can only be applied to table items."
- Source inconsistency: the prose refers to the `entity_id_field` value, while the code uses `entity_field_id`; neither name is a `DateShiftConfig` field in the Discovery document.
- The example uses an unwrapped `crypto_key` (`key: "123456789012345678901234567890ab"`) as the source writes it. Source warning: for better security in production environments, use a `KmsWrappedCryptoKey` instead of an unwrapped key.
- Date shifting is a primitive transformation (`PrimitiveTransformations`, configured with `DateShiftConfig`); by specifying `DateShiftConfig` you can shift dates by a random number of days.
- Reference objects: `DeidentifyConfig`, `PrimitiveTransformations`, `DateShiftConfig` at https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/organizations.deidentifyTemplates.
- Common use cases listed in the source: preserve patient privacy in healthcare research (obfuscate admission and discharge dates to meet HIPAA Safe Harbor de-identification requirements while preserving temporal intervals); sanitize audit and transaction logs (mask absolute transaction dates in test databases while keeping relative event order); analyze user retention cohorts (anonymize activity timestamps while retaining chronological trends); maintain event sequences in longitudinal studies (shift timestamps uniformly per participant).
- Name: Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-date-shifting (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [pseudonymization.md](./pseudonymization.md)
- [concepts-bucketing.md](./concepts-bucketing.md)
- [create-wrapped-key.md](./create-wrapped-key.md)
